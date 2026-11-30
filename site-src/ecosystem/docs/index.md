# Ecosystem

rig works on its own. Everything else here is an optional add-on: you can use
rig for years and never install any of it.

```mermaid
%% alt: rig feeds rig-relay, which forwards to rig-hq, which rig-ui (planned) will display
flowchart LR
    rig[rig] --> relay[rig-relay]
    relay --> hq[rig-hq]
    hq --> ui[rig-ui - planned]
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

rig-ui is planned and does not exist yet. It is meant to be a dashboard that
reads the rig-hq API.
