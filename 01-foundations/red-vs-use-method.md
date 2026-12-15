# RED vs. USE Method

RED and USE are complementary methods for choosing what to measure when investigating service health and system performance. **RED focuses on requests handled by a service; USE focuses on the resources that service depends on.**

## The RED Method

Use RED to monitor request-driven services, such as APIs and web applications. For each service or operation, measure:

- **Rate:** The number of requests handled per unit of time, such as requests per second.
- **Errors:** The number or proportion of requests that fail. Define which outcomes count as errors for the service.
- **Duration:** How long requests take to complete. Prefer a latency distribution, including percentiles such as p50, p95, and p99, rather than relying only on an average.

### Example: checkout API

For a checkout endpoint, a RED dashboard might show:

- Request rate by route.
- Failed requests and error rate by response status.
- Request duration percentiles by route.

These measurements describe the service's behavior as experienced by callers. For asynchronous workers, apply the same ideas to jobs or messages: processing rate, failed jobs, and processing duration.

## The USE Method

Use USE to investigate system resources and identify bottlenecks. For each resource, measure:

- **Utilization:** The proportion of time the resource is busy or the proportion of its capacity in use.
- **Saturation:** The amount of work waiting for the resource or otherwise exceeding its immediately available capacity.
- **Errors:** The number or rate of errors associated with the resource.

Resources may include CPU, memory, disks, network interfaces, thread pools, database connection pools, and work queues. Choose measurements that reflect the resource's actual capacity and behavior.

### Example: checkout dependencies

For the systems supporting a checkout API, USE measurements might include:

- CPU utilization and run-queue length on the application hosts.
- Database connection-pool usage and the number of waiting connections.
- Queue depth and processing errors for background payment jobs.
- Disk latency and I/O errors on a database host.

## RED and USE compared

| Method | Focus | Questions it helps answer | Example measurements |
|---|---|---|---|
| RED | Service requests or operations | Is the service receiving work, failing, or responding slowly? | Request rate, error rate, p95/p99 duration |
| USE | Infrastructure and other resources | Is a resource busy, overloaded, or reporting errors? | CPU utilization, queue depth, disk errors |

## Using the methods together

Start with RED to determine whether users or callers are affected. Then use USE to examine whether a constrained resource could explain the service symptoms. For example, rising request duration together with a growing database connection wait queue is a useful investigative lead, but it does not by itself prove the database pool is the root cause.

Correlate these metrics with traces, logs, deployment changes, and dependency health to validate hypotheses. Use consistent time ranges and relevant dimensions, such as service, operation, instance, and environment.

## Practical guidance

- Establish a baseline and define service-specific objectives; there is no universal threshold for every metric.
- Prefer rates and distributions over raw totals and averages when they better represent behavior over time.
- Monitor both the service and its important dependencies; healthy infrastructure does not always mean a healthy service.
- Treat RED and USE as investigation frameworks, not substitutes for understanding the system or confirming a root cause.

The RED signals complement the [Golden Signals](./golden-signals.md), while USE provides a resource-focused way to investigate saturation and infrastructure health.
