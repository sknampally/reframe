"""P1-31: a run that reuses another run's AWS resources (reframe run --reuse <run>; docs/specification.md, section 4, stage 2).

The run makes its own AWS Transform job, and Claude's graph loader when Claude's graph is loaded. It reuses everything else
of the other run's: the AWS Transform workspace and reimagine connector, the source bucket, the Neptune graph and the graph's
network and roles. So a run neither waits for a new graph nor uses up a VPC.

AWS Transform allows one reimagine connector per workspace (a CardDemo run of 2 December 2026 was refused a second one:
"exceeded the quota for the number of allowed connectors for this type (1)"), and a connector is made with one bucket
(s3BucketArn). So the run uses the other run's connector and bucket, the owner's choice of 2 December 2026. Its source goes
under a key of its own, reframe/runs/<run>/source/, and AWS writes its job's results under transform-output/<job>/, so
runs never overwrite each other. Nothing of the other run's is changed.

The lending run is found from its own records: its Terraform receipt (the bucket and connector values) and its AWS
Transform IDs. Before anything is made, read-only calls check that its graph is still available and its workspace still
there; the transform stage checks that its connector is active. Teardown never lists what was reused, only this run's
job, loader and its own objects in the shared bucket; a run whose resources another run still uses is not torn down
until that run is.
"""

from __future__ import annotations

from typing import Any

from reframe.core.errors import NotSent, Outcome, Stop
from reframe.core.runfolder import RunFolder, find_run


def shared(state: dict[str, Any]) -> dict[str, Any] | None:
    """The other run's workspace, connector and bucket that this run uses, or None. A run recorded before reuse shared the
    bucket (it has no bucket here) made its own bucket and connector."""
    lent = state.get("reuse") or {}
    return lent if lent.get("bucket") else None


def source_prefix(run: str) -> str:
    """Where a run that shares another run's bucket puts its source: a prefix of its own, under Reframe's own."""
    return f"reframe/runs/{run}/source/"


def lender(run: str) -> RunFolder:
    """The run whose resources are reused, refused when it cannot lend them."""
    folder = find_run(run)
    state = folder.state
    if state.get("torn_down"):
        raise Stop(Outcome.REFUSED, f"run {run} is torn down; its AWS resources are gone. Start without --reuse for new ones")
    if (state.get("teardown") or {}).get("status") in ("requested", "running"):  # its workspace and graph may be going as we start
        raise Stop(Outcome.REFUSED, f"run {run} is being torn down; its AWS resources are going. Start without --reuse for new ones")
    if state.get("reuse"):
        raise Stop(Outcome.REFUSED, f"run {run} reuses run {state['reuse']['run']}'s resources itself; use --reuse {state['reuse']['run']}")
    applied = folder.load("changes/terraform-project-apply.receipt.json") or {}
    connector = (applied.get("outputs") or {}).get("reimagine_connector") or {}
    transform = state.get("transform") or {}
    if not connector.get("configuration") or not applied["outputs"].get("bucket") or not transform.get("workspace_id") \
            or not transform.get("connector_id"):
        raise Stop(Outcome.REFUSED, f"run {run} has not made its graph, bucket and AWS Transform connector yet (no receipts for them)")
    return folder


def borrow(source: RunFolder, account: str, region: str, reader, workspaces: list[dict[str, Any]]) -> dict[str, Any]:
    """What the new run records: the other run's workspace, connector and bucket, and the graph's Terraform values.
    `reader` is a neptune.Reader; `workspaces` is AWS Transform's listing of workspaces."""
    state, run = source.state, source.root.name
    if state.get("account") != account or state.get("region") != region:
        raise Stop(Outcome.REFUSED, f"run {run} is in another AWS account or region ({state.get('region')}); --reuse needs the same ones")
    outputs = source.load("changes/terraform-project-apply.receipt.json")["outputs"]
    configuration, bucket = dict(outputs["reimagine_connector"]["configuration"]), outputs["bucket"]
    arn = configuration.get("neptuneClusterArn")
    try:
        cluster = next((c for c in reader.clusters() if c.get("DBClusterArn") == arn), None)
    except NotSent as error:
        raise Stop(Outcome.WAITING_SIGNIN, f"the Neptune clusters could not be read ({str(error)[:200]})") from error
    if cluster is None:
        raise Stop(Outcome.REFUSED, f"run {run}'s Neptune graph is not in this region any more")
    if cluster.get("Status") != "available":
        raise Stop(Outcome.REFUSED, f"run {run}'s Neptune graph is {cluster.get('Status') or 'in an unknown state'}, not available")
    workspace_id = state["transform"]["workspace_id"]
    if not any((w.get("id") or w.get("workspaceId")) == workspace_id for w in workspaces):
        raise Stop(Outcome.REFUSED, f"run {run}'s AWS Transform workspace is not there any more")
    name = str(cluster.get("DBClusterIdentifier") or arn)
    variables = {"existing_graph": {"name": name, "cluster_arn": arn, "cluster_resource_id": configuration["neptuneClusterResourceId"],
                                    "configuration": configuration},
                 "shared_bucket": bucket}
    return {"reuse": {"run": run, "workspace_id": workspace_id, "connector_id": state["transform"]["connector_id"], "bucket": bucket},
            "graph": {"kind": "existing", "name": name, "from_run": run, "variables": variables}}


def borrowers(folder: RunFolder) -> list[str]:
    """The runs, not torn down, that reuse this run's resources: in the same runs folder (<runs>/<project>/<run>). A run
    that recorded the reuse but stopped before it made anything (no receipt of a change) uses nothing, so it does not count."""
    found = []
    for path in sorted(folder.root.parent.parent.glob("*/*/run.json")):
        state = RunFolder(path.parent).state
        made = any((path.parent / "changes").glob("*.receipt.json"))
        if (state.get("reuse") or {}).get("run") == folder.root.name and not state.get("torn_down") and made:
            found.append(path.parent.name)
    return found
