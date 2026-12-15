# The Four Golden Signals

The Golden Signals are four measurements that provide a concise view of a service's health from the perspective of its users and its operational capacity. They are **latency**, **traffic**, **errors**, and **saturation**.

Monitor them together and break them down by service, operation, and environment where useful. A change in one signal can provide context for changes in another, but correlation alone does not establish a root cause.

## 1. Latency

Latency is the time required to complete an operation, such as an HTTP request, database query, or message-processing task. It helps show how responsive a service is.

Useful measurements include:

- Request duration distributions, especially p50, p95, and p99.
- Duration grouped by route, operation, or dependency.
- Successful and failed request durations considered separately.

Percentiles reveal slow experiences that averages can hide. For example, a stable average latency can coexist with a worsening p99 that affects a smaller portion of users.

## 2. Traffic

Traffic measures the demand placed on a service. The right unit depends on the system and the work it performs.

Examples include:

- HTTP requests per second.
- Messages or jobs processed per second.
- Database queries per second.
- Active connections or concurrent requests.

Traffic provides context for other signals. An increase in latency during a large traffic spike may have a different explanation than the same increase under steady demand.

## 3. Errors

Errors measure failed or unsuccessful operations. Define what counts as an error for each service, since failures can include HTTP error responses, exceptions, timeouts, rejected requests, or invalid results.

Useful measurements include:

- Failed operations per second.
- Error rate: failed operations divided by total operations over the same period.
- Errors grouped by type, route, dependency, or response status.

Track both the error count and the error rate. A high-volume service can have many errors even when its error rate is low, while a low-volume service can have a severe error rate with a smaller count.

## 4. Saturation

Saturation indicates how close a service or resource is to its usable capacity. As saturation increases, the service may queue work, slow down, reject requests, or become unavailable.

Examples include:

- CPU or memory utilization relative to available capacity.
- Disk or network utilization.
- Database connection-pool usage.
- Queue depth, worker-pool occupancy, or thread-pool usage.

Use measurements that reflect the resource's actual limit. For example, database connection usage is more informative when compared with the configured connection-pool capacity.

## Reading the signals together

Use the signals to form and investigate hypotheses, then verify them with traces, logs, deployment history, and other relevant evidence.

| Observation | Questions to investigate |
|---|---|
| Latency rises while traffic is steady | Did a dependency slow down, did a recent change affect processing, or is a resource becoming saturated? |
| Traffic rises and saturation rises | Is the service reaching a capacity limit? Can it scale, or is a downstream dependency limiting throughput? |
| Errors and latency rise together | Are requests timing out, failing in a dependency, or being rejected under load? |
| Errors rise while latency stays low | Are requests being rejected quickly, failing validation, or returning immediate dependency errors? |

These are investigation prompts, not proof of cause. Confirm each hypothesis using evidence from the system.

## Practical guidance

- Compare measurements with a baseline and the service's SLI/SLO targets; avoid applying one universal threshold to every service.
- Use consistent time windows and dimensions when correlating signals.
- Alert on user impact and sustained conditions, not only on a single resource-utilization value.
- Avoid relying only on averages; use distributions for latency and rates for errors.
- Pair metrics with traces and logs to understand where and why a problem occurred.

The Golden Signals are commonly associated with the [Google SRE Workbook: Monitoring](https://sre.google/workbook/monitoring/). For a complementary way to select resource metrics, see [RED vs. USE Method](./red-vs-use-method.md).
