# Document: quote latency after the cache shipped

The user is writing an incident follow-up in `docs/post-mortems/2026-10-quote-latency.md` and asks: "add a chart that
shows the latency dropped after the cache shipped on 14 October".

Weekly p95 latency of `POST /quotes`, in ms, from Datadog:

| Week of | p95 (ms) |
|---|---|
| 23 Sep | 640 |
| 30 Sep | 655 |
| 7 Oct | 690 |
| 14 Oct | 310 |
| 21 Oct | 290 |
| 28 Oct | 285 |

The latency SLO is 400 ms.
