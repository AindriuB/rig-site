# Rig UI early preview

Rig UI v0.1.0 is an optional dashboard for teams using [Rig HQ and Relay](rig-hq.md).
Sign in to your team’s deployment to see work across clones. Flow reads workflow
states from HQ. Run follows the events recorded for one task.

## From workflow to task history

![Flow showing four planned tasks, five implementing, four reviewed, three verified and four merged.](preview/flow.png)

*Early preview · Flow.* In this synthetic workflow, five tasks are implementing.
The return paths show where work can come back for another pass.

![Run for Fixture task 7 showing two visits to reviewed and a third implementing round after verified.](preview/run.png)

*Early preview · Run.* Fixture task 7 is one of the five implementing tasks.
Its history shows how it got there. After its second review it reached verified,
then returned to implementing for round three. Both panels use the release’s synthetic test data.

## Run your own

Point the dashboard at your HQ server and configure an OpenID Connect client
for sign-in. The tagged Docker instructions list the required environment
variables and callback URL.

- [Docker setup for v0.1.0](https://github.com/AindriuB/rig-ui/blob/v0.1.0/README.md#run-with-docker)
- [Rig UI v0.1.0 release](https://github.com/AindriuB/rig-ui/releases/tag/v0.1.0)
- [Rig UI repository](https://github.com/AindriuB/rig-ui)
