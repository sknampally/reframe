"""P1-29: a checked Claude step for AWS Transform's chat questions that no recorded shape covers (docs/specification.md,
section 5).

AWS Transform's chat is an AI agent that words its questions differently on every run, so an autonomous run answered only
from recorded shapes (reframe.transform.answers) stops for a person each time it meets a new wording. The owner's decision
(1 December 2026): in autonomous mode such a question goes to a Claude step, on by default, and the reply it chose is shown
in reframe status and kept in the run's decisions.

The step reads AWS's message, the recent chat, the job's plan and the run's fixed intent (assess the whole source, English
only, proceed, never cancel or delete). It has no tools, and it answers in a fixed form: one intent from a small allowed
set, each a reply Reframe already sends in a recorded case, or one of the options AWS itself listed, or "wait". Reframe
checks the answer before anything is sent:
- when any part of the question speaks of cancelling, stopping, dropping or narrowing something, only the "status" reply
  (continue what is running) or "english" is sent; a yes, a selection or an option waits for the person;
- an option must be one AWS listed: a whole item of its list (or the item's bold label, or its words before a dash), and
  must not cancel, restart with a different selection or drop part of the source;
- an option is judged by what sending it agrees to: the item chosen and the message around AWS's list, not the other items
  of the list it was chosen from, so "Proceed" is sent although a sibling item offers to "Exclude unassigned programs"
  (run 57260d, 5 December 2026), while "Proceed" after "I will leave out 14 programs" still waits;
- "notice": the message asks nothing and offers no choice, so nothing is sent and the person is not asked. It is safe
  because nothing is sent; if AWS still says it waits for input 30 minutes later with nothing new said, the message goes to
  the person after all (the driver), so a misread question never sits unseen;
- "wait", an answer the step is not sure of, or one that fails a check, goes to the person, with the step's suggestion.
Asking AWS to cancel and start the reimagine again is not the step's to choose: the driver's own recovery sends it once,
on the shape it recognises, and a second time waits for the person (release review, 3 December 2026).
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any, Callable

from reframe.transform.answers import Answer, Question, offers_choices, plain

INTENT = ("This run assesses a legacy codebase with AWS Transform's plan \"Assess and reimagine\" in autonomous mode. Its intent is "
          "fixed: assess the whole source (every business domain, the business functions in no domain, and the programs in no "
          "business function), English only, no collaborators, and keep the job going. It never cancels, stops, deletes or "
          "narrows the selection.")
# The replies the step may choose, by intent; "selection" is filled in by the driver from the run itself.
FIXED = {"proceed": "Yes, proceed.",
         "status": "Please continue the workflow that is already in progress; this is not a new request. What is its status?",
         "english": "English only, no translations."}
INTENTS = ("objective", "proceed", "status", "english", "selection", "option", "all", "notice", "wait")
SAFE_WHEN_RISKY = ("status", "english")  # replies that agree to nothing AWS proposes
NEGATED = re.compile(r"\b(?:won'?t|will not|wouldn'?t|doesn'?t|does not|don'?t|do not|cannot|can'?t|never|not)\s+(?:\w+\s+)?$", re.I)


def risky(text: str) -> bool:
    """Words of cancelling, stopping or leaving out, except right after a negation: "this won't stop the workflow" is no
    risk (reworded check, 5 December 2026), while "Not all programs: 14 will be skipped" still is."""
    return any(not NEGATED.search(text[max(0, m.start() - 40):m.start()]) for m in RISKY.finditer(text))


RISKY = re.compile(r"\b(cancel\w*|stop\w*|delet\w*|remov\w*|drop\w*|exclud\w*|skip\w*|abort\w*|start over|restart\w*|"
                   r"different (?:selection|business|functions?|domains?|programs?|set)|new selection|re-?select\w*|"
                   r"leav\w* out|left out|omit\w*|fewer|narrow\w*|only (?:the|one|some))\b", re.I)
# What choosing an option does, in Claude's words (P1-35 step 4): an option is sent only when it keeps everything.
EFFECTS = ("keeps everything", "narrows or drops", "cancels or restarts", "unclear", "not an option")
SCHEMA = {"type": "object", "required": ["intent", "reason", "sure", "effect"], "properties": {
    "intent": {"type": "string", "enum": list(INTENTS)},
    "option": {"type": "string"},
    "effect": {"type": "string", "enum": list(EFFECTS)},
    "reason": {"type": "string"},
    "sure": {"type": "boolean"}}}
PROMPT = """You answer one question from AWS Transform's chat for a run that cannot stop to ask a person. Answer only with the JSON.

{intent}

AWS's question:
<<<
{question}
>>>

The recent chat, oldest first (AWS is SYSTEM, the run is USER):
<<<
{chat}
>>>

The job's plan: {plan}

Choose the one intent that keeps the job going toward that intent:
- "objective": AWS asks what the job should do, its objective or which plan to run. Reframe answers "Assess and reimagine", with every setup answer.
- "proceed": AWS asks to confirm or proceed with what the run already chose. Reply "Yes, proceed."
- "status": AWS asks a question about what to do with a workflow it says is already running. Reply that it should continue, and ask its status. A message that only offers to give a status, and asks nothing, is a "notice".
- "english": AWS asks about output languages. Reply "English only."
- "selection": AWS asks again which business functions to reimagine. Reframe resends the run's own selection.
- "option": AWS lists options, and one of them keeps the whole source and the job going. Put that option in "option", copied word for word from AWS's message.
- "all": AWS lists readings, parts or groups and asks which of them to include, and the run's intent (the whole source) covers every one of them. Reframe answers "All of them", naming each item AWS listed.
- "notice": AWS's message asks nothing and offers no choice: it only reports progress, or that work has started, resumed or finished. Nothing is sent.
- "wait": anything else, anything that would cancel, stop, delete, restart with a different selection or leave part of the source out, or when you are not sure.
{phase}
Set "effect" to what sending your reply does to the source and the job: "keeps everything" when every business function, domain and program stays in and the job goes on; "narrows or drops" when anything is left out; "cancels or restarts" when the job or the selection starts again or stops; "unclear" when you cannot tell. Use "not an option" for any intent but "option".
Set "sure" to false unless the question clearly fits the intent you chose. Give the reason in one sentence."""


# How an item of a list ends in prose, which is not part of the option: "1. Check what input is needed, or" and
# "2. Resume execution of the next phase?" offer "Check what input is needed" and "Resume execution of the next phase"
# (run d97e64, 4 December 2026).
TAIL = re.compile(r"(?:[\s?.!,;:]+|,?\s+(?:or|and)\b)+$", re.I)


def _words(text: str) -> str:
    return re.sub(r"\s+", " ", plain(text)).strip().casefold()


def _option(text: str) -> str:
    """An option's words as compared: without the punctuation or "or" that ends it in a sentence."""
    return TAIL.sub("", _words(text))


def listed(text: str) -> set[str]:
    """The options AWS listed, as items of a list (-, *, a number): each item whole, its bold label, and its words before a
    dash or colon, so "**Check status** – I can get you an update" offers "Check status"."""
    found = set()
    for line in text.splitlines():
        m = re.match(r"\s*(?:[-*\u2022]|\d+[.)])\s+(.+)", line)
        if not m:
            continue
        item = m[1].strip()
        found.add(_option(item))
        found |= {_option(b) for b in re.findall(r"\*\*(.+?)\*\*", item)}
        head = re.split(r"\s+[\u2013\u2014-]\s+|:\s", plain(item), maxsplit=1)[0]
        found.add(_option(head))
    found |= {_option(choice) for choice in prose_choices(text)}
    # and the bold labels of such a question: "Should I **resume execution** of the next phase, or **check ...**?"
    found |= {_option(b) for q in re.findall(r"[^.?!\n]*\?", text) if " or " in q for b in re.findall(r"\*\*(.+?)\*\*", q)}
    return {f for f in found if f}


# A choice offered in a sentence rather than a list (reworded check, 5 December 2026): "Should I check which input is
# needed, or resume execution of the next phase?" offers "check which input is needed" and "resume execution of the next phase".
ASKING = re.compile(r"^(?:should i|shall i|would you like (?:me )?to|do you want (?:me )?to|can i|may i|want me to)\s+", re.I)


def prose_choices(text: str) -> list[str]:
    """The alternatives of the message's closing question when it offers them as "A, or B?" (two or three, no list)."""
    questions = [q.strip() for q in re.findall(r"[^.?!\n]*\?", plain(text)) if " or " in q]
    if not questions:
        return []
    asked = ASKING.sub("", questions[-1].strip().rstrip("?"))
    parts = [p.strip(" ,;") for p in re.split(r",?\s+or\s+|,\s+", asked) if p.strip(" ,;")]
    return parts if 2 <= len(parts) <= 3 else []


def items(text: str) -> list[str]:
    """The items of AWS's list as it wrote them: each one's bold label, or its words before a dash or colon."""
    found = []
    for line in text.splitlines():
        m = re.match(r"\s*(?:[-*\u2022]|\d+[.)])\s+(.+)", line)
        if m:
            bold = re.findall(r"\*\*(.+?)\*\*", m[1])
            label = bold[0] if bold else re.split(r"\s+[\u2013\u2014-]\s+|:\s", plain(m[1]), maxsplit=1)[0]
            found.append(TAIL.sub("", re.sub(r"\s+", " ", plain(label)).strip()))
    return [f for f in found if f]


class NotRead(str):
    """Why nothing was sent for a message Claude could not read yet (its usage limit, its sign-in, a failure): the driver
    asks again later instead of leaving the message to the person for good (P1-35 step 6)."""


class Noted(str):
    """Why nothing was sent for a message the step read as a notice: the driver notes it instead of asking the person."""


LIST_ITEM = re.compile(r"\s*(?:[-*\u2022]|\d+[.)])\s+(.+)")


def _item_text(line: str) -> str:
    m = LIST_ITEM.match(line)
    return m[1] if m else ""


def _item_options(item: str) -> set[str]:
    """The ways an item of a list can be chosen: the item whole, its bold label, and its words before a dash or colon."""
    found = {_option(item)} | {_option(b) for b in re.findall(r"\*\*(.+?)\*\*", item)}
    found.add(_option(re.split(r"\s+[\u2013\u2014-]\s+|:\s", plain(item), maxsplit=1)[0]))
    return {f for f in found if f}


# The alternative to a yes, which a yes does not agree to: "or **no** to cancel", "Reply no to stop" (reworded check, 5 December 2026)
THE_NO = re.compile(r"(?:,?\s*\bor\b)?\s*(?:\b(?:reply|answer|say|type|respond)(?:\s+with)?\s+)?[*_\"']*\bno\b[*_\"']*\s+(?:to|if you want to|if you'd like to)\s+[^.?!\n]*", re.I)


def without_the_no(text: str) -> str:
    """What a yes agrees to: the message without the alternative it offers for a no."""
    return THE_NO.sub("", text)


def agreed_to(text: str, option: str) -> str:
    """What sending `option` agrees to: the message without the other items of the list the option was chosen from. Those
    are alternatives not taken; every other line, other lists included, is kept."""
    lines = text.splitlines()
    blocks: list[list[int]] = []
    for i, line in enumerate(lines):
        if LIST_ITEM.match(line):
            if blocks and blocks[-1][-1] == i - 1:
                blocks[-1].append(i)
            else:
                blocks.append([i])
    chosen = _option(option)
    drop: set[int] = set()
    for block in blocks:
        hits = [i for i in block if chosen in _item_options(_item_text(lines[i]))]
        if hits:
            drop |= set(block) - {hits[0]}
            break
    return "\n".join(line for i, line in enumerate(lines) if i not in drop)


def check(reply: dict[str, Any], question: Question, texts: dict[str, str], allowed: tuple[str, ...] | None = None) -> tuple[Answer | None, str, str]:
    """The reply to send, or None with why it waits for the person, and the reply Claude suggests for the person to accept
    (when the step was not sure but every check passes; else ""). `texts` holds the reply for each intent; `allowed` the
    intents the job's phase allows (P1-35 step 3; None allows every one)."""
    intent, reason = str(reply.get("intent") or ""), str(reply.get("reason") or "").strip()
    if intent not in INTENTS or intent == "wait":
        return None, f"the step chose to wait: {reason or 'no reason given'}", ""
    if allowed is not None and intent not in allowed:
        return None, f"the step chose {intent!r}, which this phase of the job never sends ({', '.join(allowed)} only): {reason}", ""
    if intent == "notice":  # nothing is sent, so even an unsure reading is noted: the driver's stall rule acts if AWS then waits
        return None, Noted(f"AWS's message asks nothing{'' if reply.get('sure') is True else ' (Claude was not sure)'}: "
                           f"{reason or 'no reason given'}"), ""
    if intent == "status" and "?" not in question.text and not offers_choices(question.text):
        # a status question is a reply to a question; a message that asks nothing, even one that offers a status check, is a
        # notice (reworded check, 5 December 2026: "Tell me if you need a status check" drew one, as "Reimagine workflow
        # initiated" did on run d97e64 and started a chat round of its own)
        return None, Noted(f"AWS's message asks nothing, so no status question is sent: {reason or 'no reason given'}"), ""
    answer, why = _checked(intent, reply, question, texts, reason)
    if reply.get("sure") is not True:  # every check ran: a safe reply is offered to the person, never sent
        return None, f"the step was not sure ({intent}): {reason}", answer.text if answer else ""
    return answer, why, ""


def _checked(intent: str, reply: dict[str, Any], question: Question, texts: dict[str, str], reason: str) -> tuple[Answer | None, str]:
    option = str(reply.get("option") or "").strip().strip("*").strip()
    scope = agreed_to(question.text, option) if intent == "option" else without_the_no(question.text) if intent == "proceed" else question.text
    if intent not in SAFE_WHEN_RISKY and risky(plain(scope)):
        return None, f"the question speaks of cancelling, stopping or leaving something out, so {intent!r} is not sent"
    effect = reply.get("effect")
    if intent not in SAFE_WHEN_RISKY and effect not in (None, "keeps everything", "not an option"):
        return None, f"the step says its reply {effect}"
    if intent == "option":
        if not option or _option(option) not in listed(question.text):
            return None, f"the option it chose is not one AWS listed: {option[:120]!r}"
        if RISKY.search(option):
            return None, f"the option it chose would cancel, stop or leave something out: {option[:120]!r}"
        if effect is not None and effect != "keeps everything":  # readings recorded before P1-35 have no effect; the words still hold
            return None, f"the step says the option it chose {effect}: {option[:120]!r}"
        return Answer(option, f"AWS's chat question had no recorded shape; Reframe's fallback chose AWS's option: {reason}"), ""
    if intent == "all":  # composed by Reframe from AWS's own list, so it can only ever include, never narrow
        listed_items = items(question.text)
        if len(listed_items) < 2:
            return None, "AWS listed no items to include all of"
        if any(RISKY.search(i) for i in listed_items):
            return None, "one of AWS's items would cancel, stop or leave something out"
        text = "All of them, so the whole source is assessed: " + "; ".join(listed_items) + "."
        return Answer(text, f"AWS's chat question had no recorded shape; Reframe's fallback chose all of AWS's items: {reason}"), ""
    text = texts.get(intent) or ""
    if not text:
        return None, f"the run has no reply for {intent!r} yet"
    return Answer(text, f"AWS's chat question had no recorded shape; Reframe's fallback chose {intent!r}: {reason}"), ""


PHASE = 'In this phase of the job ({phase}), choose only from: {allowed}. If none of them fits, choose "wait".'


def ask(claude, workdir: Path, question: Question, messages: list[dict[str, Any]], plan: Any,
        phase: tuple[str, tuple[str, ...]] | None = None) -> dict[str, Any] | None:
    """The step's reply, or None when the step did not finish (not signed in, the usage limit, a failure)."""
    chat = "\n".join(f"{m.get('messageOrigin', '?')}: {str(m.get('text') or '')[:600]}"
                     for m in sorted(messages, key=lambda m: str(m.get("createdAt")))[-8:])
    told = PHASE.format(phase=phase[0], allowed=", ".join(f'"{i}"' for i in phase[1])) if phase else ""
    prompt = PROMPT.format(intent=INTENT, question=question.text[:3000], chat=chat or "(none)", plan=json.dumps(plan)[:1500], phase=told)
    step = claude.run(f"aws-fallback-{re.sub(r'[^A-Za-z0-9-]', '', question.id)[:40]}", prompt, timeout=600, schema=SCHEMA)
    if not step.ok:
        return None
    reply = claude.structured(step)
    return reply if isinstance(reply, dict) else None


def for_run(folder, auth: str | None = None) -> Callable[..., tuple[Answer | None, str, str]]:
    """The fallback for one run: a Claude Code session with no tools, in its own folder, made when first needed."""
    made: dict[str, Any] = {}

    def fallback(question: Question, messages: list[dict[str, Any]], plan: Any, texts: dict[str, str],
                 phase: tuple[str, tuple[str, ...]] | None = None) -> tuple[Answer | None, str, str]:
        if "claude" not in made:
            made["claude"] = _claude(folder, auth or (folder.state.get("claude") or {}).get("auth") or "subscription")
        try:
            reply = ask(made["claude"], folder.root / "aws-fallback", question, messages, plan, phase)
        except OSError as error:  # Claude Code not installed: the question waits, as before
            return None, f"Claude Code could not start ({error})", ""
        if reply is None:
            return None, NotRead("the fallback step did not finish (Claude's sign-in or usage limit, or a failure)"), ""
        answer, why, suggested = check(reply, question, texts, phase[1] if phase else None)
        folder.save(f"aws-fallback/{re.sub(r'[^A-Za-z0-9-]', '', question.id)[:40]}.json",
                    {"question": question.text, "reply": reply, "sent": answer.text if answer else None, "why": why, "suggested": suggested})
        return answer, why, suggested
    return fallback


def _claude(folder, auth: str):
    from reframe.claude.runner import ClaudeCode, environment
    work = folder.root / "aws-fallback"
    work.mkdir(parents=True, exist_ok=True, mode=0o700)
    policy = work / "policy.json"  # no tools: the step answers from its prompt
    policy.write_text(json.dumps({"permissions": {"deny": ["Bash", "Read", "Edit", "Write", "Glob", "Grep", "WebFetch", "WebSearch",
                                                            "Task", "Agent", "NotebookEdit"]}}))
    aws_credentials = None
    if auth == "bedrock" and folder.state.get("profile"):  # as the reconciliation signs in to Bedrock
        from reframe.core.pipeline import Context
        aws_credentials = Context.load(folder).aws.credentials_environment
    return ClaudeCode(work, policy, None, folder.root / "claude-logs",
                      environment(auth, aws_credentials=aws_credentials, region=folder.state.get("region")))
