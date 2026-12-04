# Document: picking a message broker

The user is writing an ADR in `docs/architecture decision record/0042-message-broker.md` and asks: "illustrate the
comparison of the three options".

The three options and the two criteria the ADR weighs:

| Option | Managed by Azure | Ordering guarantee |
|---|---|---|
| Azure Service Bus | yes | per session |
| Azure Event Hubs | yes | per partition |
| RabbitMQ on AKS | no | per queue |

There is nothing else to compare: no flow, no topology, no numbers beyond these.
