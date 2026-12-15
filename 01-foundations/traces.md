# Traces

## Objective

Understand what distributed traces are, how spans represent operations, and how tracing helps investigate latency and failures across services.

## What Is a Trace?

A **trace** represents the complete journey of a request through one or more components in a distributed system.

A trace is composed of **spans**. Each span represents an operation, such as:

- Handling an HTTP request.
- Querying a database.
- Calling a remote service.
- Publishing a message.
- Processing a background job.

Spans show the operation duration, parent-child relationships, attributes, and status.

```text
POST /api/checkout
├── checkout-service [250 ms]
│   ├── validate-cart [20 ms]
│   ├── payment-service [180 ms]
│   │   └── database-query [140 ms]
│   └── inventory-service [30 ms]
```

The example shows that most of the checkout latency occurred in the payment service's database query.

## Trace Structure

Every trace contains:

| Element | Description |
|---|---|
| Trace ID | Identifies the complete distributed request |
| Span | Represents one operation within the trace |
| Span ID | Identifies a specific span |
| Parent span ID | Identifies the span that initiated the operation |
| Start time | Indicates when the operation began |
| Duration | Indicates how long the operation took |
| Attributes | Describe operation-specific context |
| Status | Indicates success or error |

## Trace and Span Example

```json
{
  "trace_id": "4bf92f3577b34da6a3ce929d0e0e4736",
  "span_id": "00f067aa0ba902b7",
  "parent_span_id": "b7ad6b7169203331",
  "name": "POST /api/checkout",
  "service.name": "checkout-service",
  "start_time": "2026-12-14T11:58:10Z",
  "duration_ms": 250,
  "status": "OK",
  "http.method": "POST",
  "http.route": "/api/checkout",
  "http.status_code": 200
}
```

Trace and span IDs should not be used as metric labels because they have very high cardinality.

## Root and Child Spans

The first span in a trace is usually the root span. It represents the operation that initiated the request.

```text
Trace
└── POST /api/checkout                  Root span
    ├── validate-cart                   Child span
    ├── payment-service                 Child span
    │   └── database-query              Child span
    └── inventory-service               Child span
```

Child spans inherit context from their parent, allowing telemetry backends to reconstruct the request path.

## Context Propagation

**Context propagation** carries tracing identifiers and other relevant context between services.

For HTTP requests, context is commonly transmitted through headers such as `traceparent`:

```text
traceparent: 00-4bf92f3577b34da6a3ce929d0e0e4736-00f067aa0ba902b7-01
```

Without propagation, a downstream service may create an unrelated trace instead of continuing the same distributed trace.

Context propagation can also be implemented for:

- Message queues.
- gRPC calls.
- Internal HTTP calls.
- Background jobs.
- Custom protocols.

Both the producer and consumer must support context propagation for the correlation to work.

## Sampling

Sampling determines which traces are recorded or retained.

Common sampling approaches include:

| Approach | Description |
|---|---|
| Head sampling | Makes a sampling decision when the trace begins |
| Tail sampling | Makes a decision after the complete trace is available |
| Ratio sampling | Records a percentage of traces |
| Rule-based sampling | Retains traces based on attributes or outcomes |
| Always-on sampling | Records every trace |

Sampling reduces storage and processing costs. However, it may reduce the ability to investigate low-frequency errors or rare paths.

A useful strategy may retain:

- 100% of error traces.
- 100% of traces that exceed a latency threshold.
- A smaller percentage of healthy traces.
- 100% of traces for a controlled test environment.

## Attributes and Resource Attributes

**Span attributes** describe a specific operation.

Examples include:

- HTTP method and route.
- Database system and operation.
- Message destination.
- Response status code.
- Error type.

**Resource attributes** describe the entity producing telemetry.

Examples include:

- `service.name`
- `service.version`
- `deployment.environment`
- `host.name`
- `k8s.pod.name`

Keep resource attributes consistent across logs, metrics, and traces.

## Semantic Conventions

Semantic conventions define standard names and formats for telemetry attributes.

Examples include:

```text
http.request.method
http.response.status_code
db.system.name
db.namespace
messaging.destination.name
rpc.system
```

Using standard conventions makes telemetry easier to search and enables consistent dashboards and analysis across services.

## Span Status

A span status indicates whether an operation succeeded or failed.

Typical states include:

- `Unset`: No explicit status was set.
- `Ok`: The operation completed successfully.
- `Error`: The operation failed or returned an error condition.

HTTP 500 responses and database connection errors should normally be marked as errors. A 404 response may be an expected application condition and should be classified according to its operational meaning.

## Trace Analysis

Tracing supports several investigation questions:

- Which operation is the slowest?
- Which service contributed the most latency?
- Which request path failed?
- Did a request continue into every expected dependency?
- Which database or external API returned an error?
- Was the problem isolated to a specific node or region?

Example trace analysis:

```text
1. POST /api/checkout: 250 ms
2. payment-service: 180 ms
3. database-query: 140 ms
4. inventory-service: 30 ms
```

The database query is the strongest candidate for additional investigation, but the observation alone does not prove the root cause.

## Correlation with Logs and Metrics

Traces provide a request-level path. Metrics show trends, and logs provide detailed event context.

During an investigation:

1. Metrics detect increased latency or error rate.
2. Traces identify the slow or failing operation.
3. Logs associated with the same `trace_id` explain the underlying event.

Logs should include `trace_id` and `span_id` when available. This enables navigation from a log record to the corresponding trace.

## Best Practices

- Propagate trace context across every service boundary.
- Use OpenTelemetry semantic conventions.
- Add meaningful operation names and attributes.
- Record database and external dependency operations.
- Use sampling based on operational needs.
- Retain error and slow traces when possible.
- Correlate traces with logs and metrics.
- Avoid storing personal data or secrets in span attributes.
- Set span status consistently.
- Do not create manual spans for every trivial function call.

## Common Mistakes

- Generating disconnected traces across service boundaries.
- Recording unique IDs as span or metric labels.
- Creating a trace without meaningful span boundaries.
- Using generic span names such as `process` or `call`.
- Recording secrets in HTTP or database attributes.
- Sampling every service independently with incompatible policies.
- Assuming the longest span always proves the root cause.
- Failing to correlate traces with deployments and infrastructure changes.

## Exercise

Analyze the following scenario:

> A checkout request takes 2 seconds. The checkout span lasts 2 seconds, the payment span lasts 1.8 seconds, and the database span lasts 1.5 seconds. All HTTP 500 responses increased during the last 15 minutes.

Answer:

1. Which service appears to contribute the most latency?
2. Which operation should be investigated first?
3. What trace ID context could connect the problem to logs?
4. What sampling policy could preserve important failing traces?
5. What additional evidence is required to verify that the database is the root cause?
