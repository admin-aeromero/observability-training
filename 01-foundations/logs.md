# Logs

## Objective

Understand what logs are, how they are structured, and how they help investigate events within an application or infrastructure.

## What Is a Log?

A **log** is a record of an event that occurred at a specific time. It can represent an HTTP request, an application error, a sign-in, a configuration change, or a system activity.

A log typically answers these questions:

- What happened?
- When did it happen?
- Which component was involved?
- What severity level does the event have?
- Is it related to a request or trace?

Logs are useful for debugging, auditing, problem detection, and incident reconstruction.

## Structured Log Example

```json
{
  "timestamp": "2026-12-11T13:18:03Z",
  "level": "error",
  "service.name": "checkout-service",
  "trace_id": "4bf92f3577b34da6a3ce929d0e0e4736",
  "span_id": "00f067aa0ba902b7",
  "http.method": "POST",
  "http.route": "/api/checkout",
  "http.status_code": 500,
  "message": "Payment provider returned an internal error"
}
```

The JSON format makes it easier to:

- Search specific fields.
- Filter by service, level, or HTTP code.
- Correlate the log with a trace.
- Process records automatically.
- Avoid unstructured text that is difficult to analyze.

## Common Fields

| Field | Purpose |
|---|---|
| `timestamp` | Indicates when the event occurred |
| `level` | Classifies severity |
| `message` | Describes the event |
| `service.name` | Identifies the service that produced the record |
| `trace_id` | Associates the record with a distributed request |
| `span_id` | Associates the record with an operation within the trace |
| `host.name` | Identifies the machine or node |
| `environment` | Identifies development, testing, or production |

## Log Levels

| Level | Use |
|---|---|
| `debug` | Detailed information used to diagnose issues during development |
| `info` | Important normal events in the application lifecycle |
| `warn` | An abnormal situation that does not immediately prevent operation |
| `error` | A failure that prevents an operation from completing |
| `fatal` | A failure that requires stopping the service or causes a critical outage |

Log levels should be used consistently. For example, a completed request normally should not be recorded as `error`.

## Structured and Unstructured Logs

### Unstructured

```text
2026-12-11 13:18:03 ERROR Checkout failed for user 1842
```

It is readable by a person, but it contains data that can be difficult to extract and query automatically.

### Structured

```json
{"timestamp":"2026-12-11T13:18:03Z","level":"error","service.name":"checkout-service","user_id":"1842","message":"Checkout failed"}
```

The structured format enables precise queries and adds reusable context to every event.

## Types of Logs

- **Application logs:** errors, business states, and code execution.
- **Access logs:** HTTP requests, remote address, route, and response time.
- **System logs:** startup, memory, disk, and operating system events.
- **Audit logs:** sign-ins, permission changes, and critical modifications.

## Correlation with Metrics and Traces

Logs describe specific events. Metrics show trends over time, and traces show the complete path of a request.

During an investigation:

1. A metric detects an increase in the error percentage.
2. A trace identifies the service or operation that is failing.
3. The associated logs show the error message and context.

The `trace_id` allows you to move from a log to its trace and analyze the complete problem.

## Best Practices

- Use a structured format, preferably JSON.
- Include a timestamp with a timezone or UTC format.
- Identify the service and environment.
- Use a short, actionable message.
- Add correlation IDs such as `trace_id` and `span_id`.
- Keep attributes consistent across services.
- Record necessary context without duplicating the entire request.
- Avoid personal data, keys, tokens, and secrets.
- Apply retention policies and access controls according to the sensitivity of the information.

## Common Mistakes

- Recording ambiguous messages such as `Something went wrong`.
- Recording sensitive data in plain text.
- Using `debug` or `error` indiscriminately.
- Creating excessive logs without operational value.
- Using different formats for each service.
- Recording complex objects without adding key context.
- Omitting an identifier that enables event correlation.

## Exercise

Analyze the following scenario:

> A payment application records the following event:

```json
{
  "timestamp": "2026-12-11T13:18:03Z",
  "level": "error",
  "service.name": "payment-service",
  "http.status_code": 500,
  "message": "Database connection timeout"
}
```

Answer:

1. What severity level corresponds to the event?
2. What information is missing to associate it with a distributed request?
3. Which additional fields would be useful for diagnosing the problem?
4. Which metric could indicate the impact of the error?
5. Which trace could identify the responsible component?
