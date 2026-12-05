# Ecosystem

rig works on its own. The open-source CLI keeps task history in your clone.
Teams can add Relay, HQ and UI to share a view of work across clones.

```mermaid
%% alt: Rig CLI records events locally. Optional Rig Relay forwards them to Rig HQ, which serves workflow data to Rig UI.
flowchart TD
    rig[Rig CLI] -->|local events| relay[Rig Relay]
    relay -->|event batches| hq[Rig HQ]
    hq -->|API and live stream| ui[Rig UI]
```

## rig

[rig](https://github.com/AindriuB/rig) is a harness-agnostic CLI for a
branch-per-task agentic workflow. Each task is an append-only event log, stored
as git refs in your own clone. It needs no server and no account.

## rig-relay

rig-relay is an optional per-developer forwarder. It reads the events rig has
recorded in a clone and posts them in batches to a rig-hq server. It only reads
from rig and only writes to rig-hq.

## rig-hq

rig-hq is an optional, self-hosted team view. It stores the event logs that
many developers' relays send, and serves them over a read-only REST API, so a
team lead can see what is in flight, blocked or stale.
See the [rig-hq page](rig-hq.md).

## rig-ui

Rig UI v0.1.0 is an early preview of the optional dashboard. Follow a task
from its workflow state into its run history in the [Rig UI preview](rig-ui.md).
