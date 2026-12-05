"""Stages 5 and 6: create the job and drive it to the end (specification section 4).

Built on the earlier build's job driver, with what spike 1 showed:
- AWS asks its setup questions in chat one at a time and stops a job whose question waits too long, so the
  job is polled every minute from creation;
- the business function catalog is a chat message with a SELECT interaction; it is answered with a
  structured reply (SendMessage with interactionResults), never through the console;
- the job's own status stays EXECUTING while a non-blocking form is open, so the job is done when every plan
  step has SUCCEEDED and the plan includes "Generate requirements".

A question that waits for the person (interactive mode, or one Reframe cannot answer) is written to
question.json; the driver keeps polling, and sends the answer once reframe answer writes it. Every answer
goes through Changes.apply, so it is sent once, and every autonomous one is recorded in decisions.json.
"""

from __future__ import annotations

import json
import re
import time
import uuid
from typing import Any, Callable

from reframe.core.errors import NotSent, Outcome, Rejected, Stop
from reframe.core.runfolder import Changes, RunFolder, iso
from reframe.transform import answers
from reframe.transform import fallback as fallback_module
from reframe.transform.answers import Answer, Question

ORCHESTRATOR_AGENT = "mainframe-modernization-agent-v2"
"""The orchestratorAgent AWS accepted for an Assess and reimagine job (every create_job receipt so far)."""
POLL_SECONDS = 60
FALLBACK_RETRY_SECONDS = 5 * 60  # a message Claude could not read yet (its usage limit) is asked about again this often
JOB_LIMIT_SECONDS = 10 * 3600
# The limit counts AWS's working time only (3 December 2026: a CardDemo run stopped after 10 hours of which most were spent
# waiting overnight for the person's answer and sign-in). Time while a question waits for the person does not count, and
# a gap between polls counts for at most this long, so hours with no worker running (a stopped run resumed later) do not.
ACTIVE_GAP_SECONDS = 15 * 60
FAILED_JOB = frozenset({"FAILED", "STOPPED"})
OPEN_TASK = frozenset({"AWAITING_HUMAN_INPUT", "AWAITING_APPROVAL"})
FINAL_STEP = "Generate requirements"
SNAPSHOT_EVERY = 10
FORM_POLLS = 2  # quiet polls after the selection is confirmed before the catalog's review form is submitted
STALL_POLLS = 5  # quiet polls (about 5 minutes) before AWS is asked for its status, and as long again before the person is

# P1-35 step 3: the job's phase, read from its plan, and the replies each phase allows. Before the catalog nothing is
# selected; while the selection is made, it is sent, confirmed or completed; once AWS's reimagine steps are in the plan,
# the run only notes what AWS says or asks its status, so a "continue to Build?" is never answered yes by the run itself.
REIMAGINE_STEPS = {"Reimagine", "Extract business logic", "Generate requirements"}
ALLOWED = {"setup": ("objective", "proceed", "english", "option", "status", "notice"),
           "selection": ("selection", "all", "proceed", "option", "status", "notice"),
           "requirements": ("status", "notice")}
# what a recorded shape's answer amounts to, in the same terms
SHAPE_INTENT = {"plan": "objective", "confirm": "proceed", "choice": "option", "catalog": "selection", "select": "selection",
                "reselect": "selection", "unassigned": "all", "clash": "selection"}


def job_status(snapshot: dict[str, Any]) -> str:
    job = snapshot.get("job") or {}
    job = job.get("job", job) if isinstance(job, dict) else {}
    details = job.get("statusDetails") if isinstance(job, dict) else None
    status = (details or {}).get("status") if isinstance(details, dict) else details
    return str(status or job.get("status") or "UNKNOWN").upper()


def plan_steps(snapshot: dict[str, Any]) -> list[dict[str, str]]:
    return [{"name": str(s.get("stepName")), "status": str(s.get("status"))}
            for s in ((snapshot.get("plan") or {}).get("steps") or []) if isinstance(s, dict)]


def job_phase(steps: list[dict[str, str]], catalog_seen: bool) -> str:
    if any(s["name"] in REIMAGINE_STEPS for s in steps):
        return "requirements"
    if catalog_seen or any(s["name"] == "Discover business functions" and s["status"] == "PENDING_HUMAN_INPUT" for s in steps):
        return "selection"
    return "setup"


def is_done(steps: list[dict[str, str]]) -> bool:
    return bool(steps) and any(s["name"] == FINAL_STEP for s in steps) and all(s["status"] == "SUCCEEDED" for s in steps)


def open_tasks(snapshot: dict[str, Any]) -> list[dict[str, Any]]:
    container = snapshot.get("tasks") or {}
    tasks = container.get("hitlTasks", []) if isinstance(container, dict) else container
    return [t for t in tasks or [] if isinstance(t, dict) and t.get("status") in OPEN_TASK and t.get("taskId")]


def latest_unanswered(messages: list[dict[str, Any]]) -> dict[str, Any] | None:
    """AWS's latest finished chat turn, when nothing has been said after it."""
    final = [m for m in messages if m.get("messageOrigin") == "SYSTEM"
             and (m.get("processingInfo") or {}).get("messageType") in ("FINAL_RESPONSE", None)
             and (m.get("text") or m.get("interactions"))]
    if not final:
        return None
    latest = max(final, key=lambda m: str(m.get("createdAt", "")))
    later = [m for m in messages if m.get("messageOrigin") != "SYSTEM" and str(m.get("createdAt", "")) > str(latest.get("createdAt", ""))]
    return None if later or not latest.get("messageId") else latest


STUCK = ("AWS Transform says a reimagine workflow is already in progress and refuses the selection as a second request, but its plan "
         "shows no reimagine steps, and it keeps reopening \"Review business functions discovery results\". Sending the selection or the "
         "form again only repeats this, so Reframe has stopped. Open the job in the AWS Transform console and complete the review there, "
         "or answer AWS yourself with reframe answer --text \"...\"; if it stays stuck, run reframe teardown and start a new run. "
         "Reframe already asked AWS once what is running and to start again.")


RECOVERY = ("Which reimagine workflow is in progress, and since when? The plan shows no reimagine steps and nothing has run since it was "
            "reported as initiated. If that workflow is stuck, please cancel it and start the reimagine again for the confirmed selection.")
STUCK_ASK = ("AWS Transform refuses the selection because a reimagine workflow is already in progress, but its plan shows no reimagine "
             "steps. Reframe can ask AWS what is running and to start again; on a live run that brought back its readiness menu, and Proceed "
             "started the plan.")


# AWS refusing the same selection as a second request, worded two ways so far: "I cannot initiate a new reimagine request. A
# reimagine workflow is already in progress" (26 November 2026), and as a question, "you've just submitted this same reimagine
# request moments ago, and the workflow is already in progress. Are you asking to: Check the status / Cancel and restart /
# Something else?" (the CardDemo run of 1 December 2026, P1-28). Its notice that the workflow goes on ("No further action is
# needed") is neither. A third, minutes later: "You've submitted this same reimagine request three times now. The workflow
# was already initiated and is currently in progress."
REFUSAL = re.compile(r"\bcan(?:not|'t|\u2019t)\b|\bsame reimagine request\b|\b(?:just|already) submitted\b|\bsubmitted this same\b")
RUNNING = re.compile(r"\b(?:already|currently) in progress\b|\balready initiated\b")


def fallback_texts() -> dict[str, str]:
    from reframe.transform.fallback import FIXED
    return dict(FIXED)


def refused_as_running(messages: list[dict[str, Any]]) -> bool:
    """AWS's chat refusing a selection because a reimagine run is already in progress."""
    for m in messages:
        text = str(m.get("text") or "").casefold().replace("\u2019", "'")
        if m.get("messageOrigin") == "SYSTEM" and RUNNING.search(text) and "reimagine" in text and REFUSAL.search(text):
            return True
    return False


class Driver:
    def __init__(self, client, api, folder: RunFolder, changes: Changes, *, workspace_id: str, job_name: str, source_uri: str,
                 mode: str, clock: Callable[[], float] = time.time, sleep: Callable[[float], None] = time.sleep,
                 fallback: Callable[..., tuple[Answer | None, str, str]] | None = None) -> None:
        self.client, self.api, self.folder, self.changes = client, api, folder, changes
        self.workspace_id, self.job_name, self.source_uri, self.mode = workspace_id, job_name, source_uri, mode
        self.clock, self.sleep = clock, sleep
        self.fallback = fallback  # P1-29: a checked Claude step for a chat question no recorded shape covers
        self.state: dict[str, Any] = folder.load("job.json") or {}

    # ---- the run -------------------------------------------------------------------------------

    def run(self) -> dict[str, Any]:
        self._ensure_job()
        while True:
            self._count_active_time()
            if self.state.get("active_seconds", 0) > JOB_LIMIT_SECONDS:
                raise Stop(Outcome.FAILED, "AWS has worked on the job for 10 hours (time waiting for you does not count); Reframe stops "
                                           "polling and leaves the job as it is")
            wait = self.state.get("last_poll", 0) + POLL_SECONDS - self.clock()
            if wait > 0:
                self.sleep(wait)
            summary = self.poll_once()
            self.state["was_waiting"] = bool(summary.get("waiting"))
            if summary["done"]:
                self.folder.remove("question.json")
                self.folder.event("job_done", steps=len(summary["steps"]))
                return summary
            if summary["status"] in FAILED_JOB:
                raise Stop(Outcome.FAILED, f"AWS ended the job as {summary['status']}")
            failed = [s["name"] for s in summary["steps"] if s["status"] == "FAILED"]
            if failed:
                raise Stop(Outcome.FAILED, "AWS reports failed steps: " + ", ".join(failed))

    def _ensure_job(self) -> None:
        if self.state.get("job_id"):
            recorded = self.folder.state.get("transform") or {}
            if recorded.get("job_id") != self.state["job_id"]:
                self.folder.update(transform={**recorded, "job_id": self.state["job_id"]})
            return

        def find():
            listing = self.client.call("list_resources", {"resource": "jobs", "workspaceId": self.workspace_id})
            match = [j for j in (listing.get("items", []) if isinstance(listing, dict) else [])
                     if (j.get("jobName") or j.get("name")) == self.job_name]
            return match[0] if match else None

        arguments = {"workspaceId": self.workspace_id, "jobName": self.job_name,
                     "objective": (f"{answers.PLAN} for the uploaded source archive, and generate requirements with traceability "
                                   "for every business function found in it."),
                     "intent": "Generate business requirements for the whole source.",
                     "orchestratorAgent": ORCHESTRATOR_AGENT}
        receipt = self.changes.apply("job", "create_job", {"workspaceId": self.workspace_id, "jobName": self.job_name},
                                     lambda: self.client.change("create_job", arguments), find)
        job_id = _find_job_id(receipt)
        if not job_id:
            raise Stop(Outcome.UNCERTAIN, "create_job returned no job id; check the workspace's jobs")
        self.state.update(job_id=job_id, created_at=self.clock(), polls=0)
        self._save()
        self.folder.update(transform={**(self.folder.state.get("transform") or {}), "job_id": job_id})
        self.folder.event("job_created")

    # ---- one poll ------------------------------------------------------------------------------

    def poll_once(self) -> dict[str, Any]:
        identity = self._identity()
        self.state["last_poll"] = self.clock()
        snapshot = self._read(lambda: self.client.call("get_job_status", {**identity, "detailed": True}), "get_job_status")
        number = self.state.get("polls", 0) + 1
        self.state["polls"] = number
        if number % SNAPSHOT_EVERY == 1:
            self.folder.save(f"snapshots/{number:04d}.json", snapshot)
        self.folder.save("snapshots/latest.json", snapshot)
        status, steps = job_status(snapshot), plan_steps(snapshot)
        summary: dict[str, Any] = {"poll": number, "at": iso(self.clock()), "status": status, "steps": steps,
                                   "done": is_done(steps), "answered": [], "waiting": None}
        if summary["done"]:
            self._finish_poll(summary)
            return summary
        self.steps = steps
        for task in open_tasks(snapshot):
            self._task(task, summary)
        running = any(s["status"] == "IN_PROGRESS" for s in steps)
        if status == "AWAITING_HUMAN_INPUT" or not running or self.folder.exists("question.json") or not self._setup_sent():
            self._chat(summary, awaiting=status == "AWAITING_HUMAN_INPUT")
        self._stall(snapshot, status, summary)
        self._finish_poll(summary)
        return summary

    # ---- the catalog's review form -------------------------------------------------------------

    def _task_detail(self, task_id: str) -> dict[str, Any]:
        detail = self.folder.load(f"tasks/{task_id}.json")
        if detail is None:
            detail = self._read(lambda: self.client.call("get_resource", {**self._identity(), "resource": "task", "taskId": task_id}),
                                "get_resource task")
            self.folder.save(f"tasks/{task_id}.json", detail)
        return detail.get("task", detail) if isinstance(detail, dict) else {}

    def _same_selection(self) -> Answer | None:
        """The catalog selection already sent (by Reframe or by the person), from the run's own record of that structured
        reply, to send again against the same catalog message."""
        sent = []
        for intent in sorted(self.folder.path("changes").glob("reply-*.intent.json")):
            record = self.folder.load(f"changes/{intent.name}") or {}
            arguments = record.get("arguments") or {}
            if arguments.get("structured") and self.changes.receipt(intent.name.removesuffix(".intent.json")) is not None:
                sent.append((str(record.get("at", "")), arguments))
        if not sent:
            return None
        arguments = max(sent, key=lambda item: item[0])[1]
        return Answer(str(arguments["text"]), "AWS asked for the catalog selection again; the same selection was sent",
                      str(arguments["in_reply_to"]))

    def _catalog_answered(self) -> bool:
        return bool(self.state.get("catalog_answered")) or any(
            str(d.get("reason", "")).startswith("the business function catalog") for d in self.folder.load("decisions.json", []))

    def _stall(self, snapshot: dict[str, Any], status: str, summary: dict[str, Any]) -> None:
        """P1-35 step 5: one rule for a job that waits while nothing moves. While AWS says it awaits input, nothing was
        answered and nothing waits for the person, each poll is quiet; then, in order:
        - the selection is confirmed and the catalog's review form is still open: after FORM_POLLS the form gets AWS's own
          response template (in every run of 5 December 2026 AWS left it open and asked for the selection again once it
          was submitted, so waiting longer only cost minutes);
        - otherwise, after STALL_POLLS, AWS is asked once for its status in reply to its latest message, which has drawn
          an answerable question each time (5 December 2026: "Check what input is needed, or Resume the next phase?");
        - quiet as long again after that, the latest message goes to the person, saying so.
        A new message from AWS, an answer or a submitted form starts the count again."""
        if self._catalog_form(snapshot, status, summary):
            return
        if self.state.get("quiet_polls", 0) < STALL_POLLS or summary["waiting"] is not None or self.mode != "autonomous":
            return
        latest = latest_unanswered(getattr(self, "messages", []))
        if latest is None:
            return
        message_id = str(latest["messageId"])
        nudged = self.state.setdefault("nudged", [])
        if message_id not in nudged:
            identity = self._identity()
            text = fallback_texts()["status"]
            token = str(uuid.uuid5(uuid.NAMESPACE_URL, f"reframe/{self.folder.root.name}/nudge/{message_id}"))
            self.changes.apply(f"nudge-{message_id}", "send message", {"in_reply_to": message_id, "text": text, "structured": False},
                               lambda: self.api.send(identity["workspaceId"], identity["jobId"], text, None, token))
            nudged.append(message_id)
            reason = f"AWS waited for input {STALL_POLLS} polls with nothing new said; Reframe asked it for its status, once"
            self.folder.decide("a job that waits while nothing moves", text, reason, message=message_id)
            self.folder.event("stall_nudge", message=message_id)
            summary["answered"].append({"message": message_id, "kind": "nudge", "how": reason})
            self.state["quiet_polls"] = 0
            return
        question = Question(message_id, "chat", f"{latest.get('text') or ''}\n\n(Reframe sent nothing more: AWS still says it waits for "
                            f"input although Reframe asked for its status and nothing has moved since)")
        self._waiting(question, summary)

    def _catalog_form(self, snapshot: dict[str, Any], status: str, summary: dict[str, Any]) -> bool:
        """The selection is sent in chat; AWS's review form for it stays open (live round 2, and every run of 5 December
        2026), so the job would wait for ever. Once quiet for FORM_POLLS after the selection, the form gets AWS's own
        response template. True when it was submitted (or waits for the person to submit it)."""
        pending = summary["waiting"]
        # A waiting chat message counts as quiet only when it is a notice no rule recognised. One that offers choices or
        # asks for a reply is a question: submitting the form over it makes AWS ask for the selection again (23 November 2026).
        saved = self.folder.load("question.json") or {}
        question_waits = pending is not None and pending.get("kind") == "chat" and answers.offers_choices(str(saved.get("text") or ""))
        quiet = status == "AWAITING_HUMAN_INPUT" and not summary["answered"] and (pending is None or pending.get("kind") == "chat") \
            and not question_waits
        self.state["quiet_polls"] = self.state.get("quiet_polls", 0) + 1 if quiet else 0
        if self.state["quiet_polls"] < FORM_POLLS or not self._catalog_answered() or self.state.get("reimagine_refused"):
            return False  # once AWS has refused the selection as already running, submitting the form again only restarts the loop
        for task in open_tasks(snapshot):
            task_id, step = str(task["taskId"]), f"task-{task['taskId']}"
            body = self._task_detail(task_id)
            if (body.get("uxComponentId") or task.get("uxComponentId")) != answers.CATALOG_COMPONENT or self.changes.receipt(step):
                continue
            content = answers.catalog_form_content(body, self.source_uri)
            reason = "the catalog's review form stayed open after the selection was confirmed; AWS's own response template"
            if content is None or self.mode == "interactive":
                text = (f"{body.get('title') or 'Review business functions discovery results'}\n\nThe job has waited on this form since the "
                        f"selection was confirmed in chat. AWS's response template: {json.dumps(body.get('_responseTemplate'))}")
                options = (("Submit AWS's template",), (json.dumps(content),)) if content is not None else ((), ())
                answer = self._waiting(Question(step, "form", text, *options), summary)
                if answer is None:
                    return True
                try:
                    content = json.loads(answer.text)
                except ValueError:
                    self.folder.remove("answer.json")
                    return True
                reason = answer.reason
            else:
                self.folder.decide(body.get("title") or "catalog review form", content, reason, task=task_id)
            self.changes.apply(step, "complete_task", {"taskId": task_id, "content": content},
                               # apply() calls this at once, inside this iteration, so the loop variables are the current ones
                               lambda: self.client.change("complete_task", {**self._identity(), "taskId": task_id,  # noqa: B023
                                                                            "content": json.dumps(content), "action": "APPROVE"}))  # noqa: B023
            self.folder.event("catalog_form_submitted", task=task_id, reason=reason)
            self._answered(step)
            pending_now = self.folder.load("question.json")
            if pending_now and pending_now.get("kind") == "chat":
                self.folder.remove("question.json")
            summary["answered"].append({"task": task_id, "kind": "form", "how": reason})
            summary["waiting"] = None
            self.state["quiet_polls"] = 0
            return True
        return False

    def _finish_poll(self, summary: dict[str, Any]) -> None:
        self.state["status"] = summary["status"]
        self._save()
        self.folder.save("latest.json", summary)
        self.folder.update(job={"status": summary["status"], "steps": summary["steps"], "poll": summary["poll"], "at": summary["at"]})
        self.folder.event("poll", number=summary["poll"], status=summary["status"], answered=len(summary["answered"]),
                          waiting=bool(summary["waiting"]))

    # ---- forms ---------------------------------------------------------------------------------

    def _task(self, task: dict[str, Any], summary: dict[str, Any]) -> None:
        task_id = str(task["taskId"])
        step = f"task-{task_id}"
        if self.changes.receipt(step) is not None or task_id in self.state.setdefault("ignored_tasks", []):
            return
        body = self._task_detail(task_id)
        component = body.get("uxComponentId") or task.get("uxComponentId")
        schema = body.get("_outputSchema") or {}
        title = str(body.get("title") or task.get("title") or "")
        decision = answers.form_decision(component, schema, task.get("blockingType"), self.source_uri)
        self.folder.event("task_seen", task=task_id, title=title, component=component, action=decision.action, reason=decision.reason)
        if decision.action == "ignore":
            self.state["ignored_tasks"].append(task_id)
            return
        if decision.action == "approve" and self.mode == "interactive":
            decision = answers.FormDecision("ask", "an approval; interactive mode asks the person")
        if decision.action == "ask":
            answer = self._waiting(Question(f"task-{task_id}", "form", f"{title}\n\nAWS's form expects: {json.dumps(schema)[:1500]}",
                                            ("Approve",) if not (schema.get("required")) else (), ("{}",) if not schema.get("required") else (),
                                            schema=schema), summary)
            if answer is None:
                return
            try:
                content = json.loads(answer.text)
            except ValueError:
                content = None
            if not answers.fits_schema(schema, content):
                self.folder.remove("answer.json")
                summary["waiting"] = {"id": f"task-{task_id}", "problem": "the answer does not fit the form's schema; answer again"}
                return
            decision = answers.FormDecision("answer", answer.reason, content)
        content = decision.content if decision.content is not None else {}
        self.changes.apply(step, "complete_task", {"taskId": task_id, "content": content},
                           lambda: self.client.change("complete_task", {**self._identity(), "taskId": task_id,
                                                                        "content": json.dumps(content), "action": "APPROVE"}))
        if self.mode == "autonomous" or decision.action == "answer" and decision.reason.startswith("the source location"):
            self.folder.decide(title or component or "form", content, decision.reason, task=task_id)
        self._answered(f"task-{task_id}")
        summary["answered"].append({"task": task_id, "title": title, "how": decision.reason})

    # ---- chat ----------------------------------------------------------------------------------

    def _chat(self, summary: dict[str, Any], awaiting: bool) -> None:
        identity = self._identity()
        messages = self._read(lambda: self.api.messages(identity["workspaceId"], identity["jobId"]), "list messages")
        self.messages = messages
        if refused_as_running(messages):
            self.state["reimagine_refused"] = True
        message = latest_unanswered(messages)
        if message is None:
            if self.folder.exists("question.json") and not str(self.folder.load("question.json").get("id", "")).startswith("task-"):
                self.folder.remove("question.json")
            return
        message_id = str(message["messageId"])
        step = f"reply-{message_id}"
        pending = self.folder.load("question.json")
        if pending and not str(pending.get("id", "")).startswith("task-") and pending.get("id") != message_id:
            # AWS has said something since; a question saved for an older message is no longer pending.
            self.folder.remove("question.json")
            self.folder.remove("answer.json")
        if self.changes.receipt(step) is not None:
            return
        if refused_as_running([message]):
            self._recover(message, step, summary)
            return
        objective = answers.objective_reply(str(message.get("text") or "")) if self.mode == "autonomous" else None
        question: Question | None
        if objective is not None and self._phase(messages) == "setup" and not self._setup_sent():
            # P1-35: the first message that names the plan gets the run's objective and setup answers, whatever its closing
            # (reworded check, 5 December 2026: a menu closing "What would you like to do next?" read as a notice)
            question = Question(message_id, "plan", str(message.get("text") or ""), (answers.PLAN,), (objective,))
        else:
            question = answers.chat_question(message, awaiting=awaiting)
        if question is None:
            self._answered(message_id)  # a question saved for it by an earlier version is no longer pending
            # Looked at again on every poll, so a message read as a notice is answered once AWS says it waits.
            if message_id not in self.state.setdefault("noted", []):
                self.state["noted"].append(message_id)
                self.folder.event("chat_noted", message=message_id, reason="a notice, not a question")
            return
        phase = self._phase(messages)
        first_setup = phase == "setup" and not self._setup_sent()
        if question.kind == "chat" and not awaiting and not first_setup:
            # AWS also posts open offers ("Is there anything you'd like to know while the plan executes?"); the job
            # does not wait on them, so they are left unanswered unless AWS says the job awaits input (spike 1).
            self._answered(question.id)
            return
        answer = None
        if question.kind == "reselect":
            same = self._same_selection()
            if same is not None and self.mode == "autonomous":
                answer = same
            elif same is not None:
                question = Question(question.id, "reselect", question.text, (f"Send the same selection again: {same.text}",),
                                    (same.text,), same.interaction_origin_id)
        else:
            answer = answers.autonomous(question) if self.mode == "autonomous" else None
        shape = SHAPE_INTENT.get(question.kind)
        if answer is not None and shape is not None and shape not in ALLOWED[phase]:
            # a recorded shape that this phase never answers by itself, such as "continue to Build?" once requirements run
            question = Question(question.id, question.kind, f"{question.text}\n\n(Reframe sent nothing: AWS asked this while the job is in "
                                f"its {phase} phase, where the run never answers {shape!r} by itself)", question.options, question.replies,
                                question.interaction_origin_id)
            answer = None
            self.folder.event("phase_held", message=message_id, phase=phase, kind=question.kind)
        elif answer is None and self.mode == "autonomous" and self.fallback is not None and question.kind not in ("form",):
            # P1-35: a recorded shape is a fast path, not the gate; when it cannot answer, Claude reads the message
            answer, why, suggested = self._fall_back(question, messages, phase)
            if isinstance(why, fallback_module.Noted):  # nothing sent, no one asked; the stall rule acts if AWS then waits on
                self._answered(question.id)
                return
            if answer is None and why:  # the person sees why the fallback sent nothing, and accepts its suggestion with one step
                question = Question(question.id, question.kind, f"{question.text}\n\n(Reframe's fallback sent nothing: {why})",
                                    (f"Send Claude's suggestion: {suggested}",) + tuple(question.options) if suggested else question.options,
                                    (suggested,) + tuple(question.replies) if suggested else question.replies, question.interaction_origin_id)
        if answer is None:
            answer = self._waiting(question, summary)
            if answer is None:
                return
        elif self.mode == "autonomous":
            self.folder.decide(answers.closing_line(question.text) or question.kind, answer.text, answer.reason, message=message_id)

        def settle():
            again = self._read(lambda: self.api.messages(identity["workspaceId"], identity["jobId"]), "list messages")
            sent = [m for m in again if m.get("messageOrigin") != "SYSTEM" and m.get("text") == answer.text
                    and str(m.get("createdAt", "")) > str(message.get("createdAt", ""))]
            return {"message": sent[-1], "settled_from": "the job's chat"} if sent else None

        token = str(uuid.uuid5(uuid.NAMESPACE_URL, f"reframe/{self.folder.root.name}/{message_id}"))
        self.changes.apply(step, "send message", {"in_reply_to": message_id, "text": answer.text, "structured": bool(answer.interaction_origin_id)},
                           lambda: self.api.send(identity["workspaceId"], identity["jobId"], answer.text, answer.interaction_origin_id, token),
                           settle)
        self._answered(question.id)
        if answer.text.endswith(answers.SETUP_END):
            self.state["setup_sent"] = True  # the run's objective and setup answers are given once
        if question.kind == "catalog":
            self.state["catalog_answered"] = True
        summary["answered"].append({"message": message_id, "kind": question.kind, "how": answer.reason})

    def _setup_sent(self) -> bool:
        """The run's objective and setup answers went out (P1-35); a run made before the flag shows it in its own changes."""
        if self.state.get("setup_sent"):
            return True
        for intent in self.folder.path("changes").glob("reply-*.intent.json"):
            if str(((self.folder.load(f"changes/{intent.name}") or {}).get("arguments") or {}).get("text", "")).endswith(answers.SETUP_END):
                self.state["setup_sent"] = True
                return True
        return False

    def _phase(self, messages: list[dict[str, Any]]) -> str:
        catalog_seen = self._catalog_answered() or any(answers.select_interaction(m) is not None for m in messages
                                                        if m.get("messageOrigin") == "SYSTEM")
        return job_phase(getattr(self, "steps", []), catalog_seen)

    def _fall_back(self, question: Question, messages: list[dict[str, Any]], phase: str = "selection") -> tuple[Answer | None, str, str]:
        """P1-29: the checked Claude step's reply, or None and why (the question then waits for the person)."""
        retry_at = (self.state.get("fallback_retry") or {}).get(question.id)
        if question.id in self.state.setdefault("fallback_tried", []) or (retry_at is not None and self.clock() < retry_at):
            # asked once per message; a later poll shows the same reading, so its suggestion stays on offer (3 December 2026:
            # the option was written on the first poll and dropped on the next)
            seen = (self.state.get("fallback_seen") or {}).get(question.id) or {}
            why = fallback_module.Noted(seen.get("why", "")) if seen.get("notice") else seen.get("why", "")
            return None, why, seen.get("suggested", "")
        same = self._same_selection()
        texts = {**fallback_texts(), "selection": same.text if same is not None else "", "objective": answers.objective_reply(question.text) or ""}
        plan = (self.folder.load("snapshots/latest.json") or {}).get("plan")
        if self.fallback is None:
            return None, "", ""
        found = self.fallback(question, messages, plan, texts, (phase, ALLOWED[phase]))
        answer, why, suggested = found[0], found[1], (found[2] if len(found) > 2 else "")
        if isinstance(why, fallback_module.NotRead):  # P1-35 step 6: Claude's usage limit, not a reading; asked again later
            retry = self.clock() + FALLBACK_RETRY_SECONDS
            self.state.setdefault("fallback_retry", {})[question.id] = retry
            why = f"{why}; Reframe asks Claude again at {iso(retry)[11:16]} UTC, or answer it yourself"
        else:
            self.state["fallback_tried"].append(question.id)
            (self.state.get("fallback_retry") or {}).pop(question.id, None)
        reason = answer.reason if answer else why
        noted = isinstance(why, fallback_module.Noted)
        record = {"at": iso(self.clock()), "asked": answers.closing_line(question.text) or question.text[:200], "message": question.id,
                  "replied": answer.text if answer else None, "why": reason, **({"suggested": suggested} if suggested else {}),
                  **({"noted": True} if noted else {})}
        if not answer:
            self.state.setdefault("fallback_seen", {})[question.id] = {"why": str(why), "suggested": suggested, **({"notice": True} if noted else {})}
        self.folder.update(aws_fallback=record)
        self.folder.event("fallback_answered" if answer else "fallback_noted" if noted else "fallback_waited", message=question.id, why=reason[:300])
        self._save()
        return answer, "" if answer else why, suggested

    # ---- waiting for the person ----------------------------------------------------------------

    def _recover(self, message: dict[str, Any], step: str, summary: dict[str, Any]) -> None:
        """AWS refused the selection because "a reimagine workflow is already in progress", while its plan has no reimagine
        steps (the second test codebase, 26 November 2026). Resending the selection or the review form only loops. Asked once in plain words what
        is running, AWS showed its readiness menu again, and its Proceed started the plan; a second refusal waits for the person."""
        message_id = str(message["messageId"])
        identity = self._identity()
        if self.state.get("recovery_sent"):
            self._waiting(Question(message_id, "chat", STUCK + "\n\nAWS said: " + str(message.get("text") or "")[:400], (), ()), summary)
            return
        if self.mode != "autonomous":
            answer = self._waiting(Question(message_id, "recover", STUCK_ASK + "\n\nAWS said: " + str(message.get("text") or "")[:400],
                                            ("Ask AWS what is running, and to start again",), (RECOVERY,)), summary)
            if answer is None:
                return
        else:
            answer = Answer(RECOVERY, "AWS refused the selection as already running while its plan has no reimagine steps; Reframe asked "
                                      "what is running and to start again, once", None)
            self.folder.decide("reimagine already in progress", answer.text, answer.reason, message=message_id)
        token = str(uuid.uuid5(uuid.NAMESPACE_URL, f"reframe/{self.folder.root.name}/{message_id}"))
        self.changes.apply(step, "send message", {"in_reply_to": message_id, "text": answer.text, "structured": False},
                           lambda: self.api.send(identity["workspaceId"], identity["jobId"], answer.text, None, token))
        self.state["recovery_sent"] = True
        self._answered(message_id)
        self.folder.event("reimagine_recovery", message=message_id)
        summary["answered"].append({"message": message_id, "kind": "recover", "how": answer.reason})

    def _waiting(self, question: Question, summary: dict[str, Any]) -> Answer | None:
        """The person's answer when reframe answer has written one for this question; otherwise publish it and wait."""
        pending = self.folder.load("question.json")
        if not pending or pending.get("id") != question.id:
            self.folder.save("question.json", {**question.as_json(), "asked_at": iso(self.clock())})
            self.folder.remove("answer.json")
            self.folder.event("question_waiting", id=question.id, kind=question.kind)
        elif (pending.get("kind"), pending.get("options")) != (question.kind, list(question.options)):
            # The same message, read differently by a newer Reframe: show the new options; an answer already given stays.
            self.folder.save("question.json", {**question.as_json(), "asked_at": pending.get("asked_at") or iso(self.clock())})
        reply = self.folder.load("answer.json")
        if reply and reply.get("id") == question.id:
            return Answer(reply["text"], reply.get("reason", "answered by the person"), question.interaction_origin_id)
        summary["waiting"] = {"id": question.id, "kind": question.kind}
        return None

    def _answered(self, question_id: str) -> None:
        pending = self.folder.load("question.json")
        if pending and pending.get("id") == question_id:
            self.folder.remove("question.json")
            self.folder.remove("answer.json")

    # ---- calls ---------------------------------------------------------------------------------

    def _identity(self) -> dict[str, str]:
        return {"workspaceId": self.workspace_id, "jobId": self.state["job_id"]}

    def _read(self, call: Callable[[], Any], what: str) -> Any:
        try:
            return call()
        except (NotSent, Rejected) as error:
            from reframe.transform.api import NOT_CONFIGURED
            if NOT_CONFIGURED.search(str(error)):  # the server's start, after its retries; reframe resume checks the sign-in (P1-28)
                raise Stop(Outcome.WAITING_SIGNIN, f"the read {what} failed: AWS Transform's connection could not be set up "
                                                   f"({str(error)[:200]}), after trying again for a minute. Run reframe resume; it "
                                                   "checks the AWS sign-in first") from None
            raise Stop(Outcome.WAITING_SIGNIN, f"the read {what} failed ({str(error)[:300]}). If the AWS sign-in expired, "
                                               "sign in and run reframe resume") from None

    def _count_active_time(self) -> None:
        """Add the time since the last look to the job's working time, unless a question was waiting for the person then."""
        now = self.clock()
        seen = self.state.get("last_seen")
        if seen is not None and not self.state.get("was_waiting"):
            self.state["active_seconds"] = self.state.get("active_seconds", 0) + max(0.0, min(now - seen, ACTIVE_GAP_SECONDS))
        self.state["last_seen"] = now

    def _save(self) -> None:
        self.folder.save("job.json", self.state)


def _find_job_id(value: Any) -> str | None:
    for _ in range(6):
        if not isinstance(value, dict):
            return None
        if isinstance(value.get("jobId"), str):
            return value["jobId"]
        value = value.get("job") or value.get("data")
    return None
