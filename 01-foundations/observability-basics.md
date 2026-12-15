# Observability Basics

## Objective

Understand the difference between monitoring and observability, identify the main types of telemetry, and explain how they support system investigation.

## What Is Observability?

**Observability** is the ability to understand a system's internal state by analyzing the data it produces. It helps teams answer questions about system behavior, especially for failures that could not be predicted during design.

A system is observable when operators can ask new questions, investigate unknown problems, and connect evidence across services.

Observability does not only detect that a problem exists. It helps explain:

- What failed.
- When it began.
- Which service or dependency was affected.
- How many users or requests were impacted.
- What changed before the problem appeared.
- Where the request failed in a distributed system.

## Monitoring and Observability

Monitoring and observability are complementary, but they are not the same.

| Monitoring | Observability |
|---|---|
| Watches known conditions and predefined indicators | Enables investigation of known and previously unknown conditions |
| Uses dashboards, alerts, and threshold checks | Uses telemetry to form and validate hypotheses |
| Often answers, "Is the system outside its defined limits?" | Answers, "Why is the system behaving this way?" |
| Depends heavily on anticipated failure modes | Supports exploratory analysis across dimensions and services |

Monitoring can tell you that latency increased. Observability helps determine whether the increase came from a database, an external dependency, resource saturation, or a deployment.

## The Three Core Signals

The three core telemetry signals are logs, metrics, and traces. They provide different perspectives on the same system.

| Signal | Purpose | Example |
|---|---|---|
| Log | Records a discrete event | An HTTP request returned status 500 |
| Metric | Measures numerical values over time | 2.5% of requests returned an error |
| Trace | Shows the path of a request across components | Checkout spans API gateway, payment, and database |

Events may also be included as contextual records for deployments, configuration changes, incidents, scaling actions, or business transactions.

## Logs

A **log** is a timestamped record of an event. It is particularly useful for debugging and describing an exact state or error.

```json
{
  "timestamp": "2026-12-14T11:54:54Z",
  "level": "error",
  "service.name": "payment-service",
  "trace_id": "4bf92f3577b34da6a3ce929d0e0e4736",
  "message": "Database connection timeout"
}
```

Logs should be structured when possible. Consistent fields make it easier to filter, aggregate, and correlate records across systems.

## Metrics

A **metric** is a numerical measurement collected over time. It is useful for dashboards, trends, capacity planning, and alerts.

```text
http_requests_total{service.name="checkout-service",http.status_code="500"} 42
process_cpu_usage_percent{service.name="checkout-service"} 78
```

Common metric types include counters, gauges, histograms, and summaries.

Metrics are efficient for detecting changes, but they may not provide enough context to explain why a change occurred.

## Traces

A **trace** represents the complete journey of a request through one or more services. A trace contains spans that describe operations performed during the request.

```text
POST /api/checkout
├── checkout-service
│   ├── validate-cart
│   ├── payment-service
│   │   └── database-query
│   └── inventory-service
```

Traces are useful for:

- Identifying latency bottlenecks.
- Understanding service dependencies.
- Comparing request paths.
- Correlating distributed operations.
- Finding the service or operation that generated an error.

## Telemetry Correlation

Telemetry becomes more valuable when signals are correlated with consistent identities and context.

Useful correlation fields include:

- `trace_id`
- `span_id`
- `service.name`
- `environment`
- `host.name`
- `deployment.version`

For example:

1. A metric reveals an increase in HTTP 500 responses.
2. A trace identifies the failing service and operation.
3. A log associated with the same `trace_id` explains the underlying error.

Correlation does not automatically determine the root cause. It provides a consistent evidence trail for investigation.

## OpenTelemetry

**OpenTelemetry** is an open standard for generating, processing, and exporting telemetry. It provides APIs, SDKs, semantic conventions, and a collector for metrics, logs, and traces.

The normal telemetry workflow is:

```text
Application
    ↓
OpenTelemetry SDK
    ↓
OpenTelemetry Collector
    ↓
Telemetry Backends
    ↓
Grafana, Elastic, or other analysis tools
```

OpenTelemetry separates instrumentation from the final storage and visualization platform. This allows telemetry to be processed, enriched, filtered, and routed to one or more backends.

## Instrumentation

Instrumentation is the process of adding telemetry generation to applications and infrastructure.

It can be classified as:

- **Manual instrumentation:** Developers explicitly create spans, metrics, or log context.
- **Automatic instrumentation:** Libraries or agents collect telemetry automatically.
- **Zero-code instrumentation:** An agent or runtime environment instruments supported frameworks without source-code changes.

The best approach depends on the application language, framework, dependencies, operational constraints, and required telemetry detail.

## Context and Cardinality

Telemetry should include enough context to investigate a problem without creating excessive volume or exposing sensitive data.

Avoid using high-cardinality identifiers as metric labels. Common examples include user IDs, trace IDs, session IDs, and email addresses.

Use a consistent set of resource attributes instead:

- `service.name`
- `service.version`
- `deployment.environment`
- `cloud.region`
- `k8s.namespace.name`
- `k8s.pod.name`

## Observability Workflow

A useful investigation workflow follows these steps:

1. Define the expected service behavior.
2. Establish a baseline.
3. Detect a signal outside normal behavior.
4. Analyze affected services, operations, users, and time ranges.
5. Form hypotheses.
6. Validate hypotheses with metrics, logs, traces, and change history.
7. Identify the probable root cause.
8. Recommend and verify the corrective action.

Observability supports decisions, but it does not replace operational judgment.

## Best Practices

- Instrument based on meaningful user and system behavior.
- Use service, environment, and version attributes consistently.
- Define metrics with clear units and naming conventions.
- Include trace and span IDs in logs when available.
- Protect sensitive data in logs and traces.
- Establish retention policies for each telemetry type.
- Design dashboards for investigation rather than simple decoration.
- Alert on sustained user impact or business risk.
- Add runbook links and validation steps to operational alerts.

## Common Mistakes

- Enabling telemetry collection without a clear use case.
- Monitoring infrastructure while ignoring user experience.
- Logging all requests without considering cost and sensitive data.
- Using averages that hide latency outliers.
- Failing to correlate logs, metrics, traces, and deployment events.
- Alerting on every threshold violation.
- Assuming that an observed correlation is a proven cause.
- Building dashboards before defining the system's indicators and objectives.

## Exercise

Analyze the following scenario:

> The checkout service is reporting a higher number of HTTP 500 responses. A single node appears healthy, but users in one region report slow checkout operations.

Answer:

1. Which metric could confirm that the error rate increased?
2. Which trace could identify the failing service or operation?
3. Which log fields would help correlate the error with that trace?
4. What resource or deployment attributes could indicate whether the problem is isolated?
5. How would you distinguish an alert from the evidence that establishes the root cause?
