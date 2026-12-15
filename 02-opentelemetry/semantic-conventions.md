# OpenTelemetry Semantic Conventions

## What they are

Semantic conventions define standardized names, data types, and meanings for telemetry attributes. They help different applications and observability tools describe the same information consistently, making telemetry easier to query, correlate, and share.

OpenTelemetry conventions cover resource attributes and signal-specific data for traces, metrics, and logs. They are maintained by the OpenTelemetry project and evolve over time.

## What to document

- **Resources:** Attributes that identify the entity producing telemetry, such as `service.name`, `service.version`, and `deployment.environment.name`.
- **Traces and spans:** Attributes that describe operations and their context, such as `http.request.method`, `http.response.status_code`, and `url.route`.
- **Metrics:** Standard metric names, units, and attributes for measurements such as request duration or process metrics.
- **Logs:** Common attributes that help correlate a log record with its resource, trace, and span.
- **Naming and data types:** The expected attribute names, value types, and meanings.
- **Compatibility and versioning:** Which convention version or stability status your instrumentation uses, and how changes are managed.

## Example

For an HTTP request, instrumentation can use standard attributes rather than inventing project-specific names:

```text
service.name = "checkout"
http.request.method = "POST"
http.response.status_code = 201
url.route = "/orders"
```

Consistent attributes make it easier to build queries and dashboards that work across services and instrumentation libraries.

## Implementation guidance

1. Prefer the applicable OpenTelemetry semantic convention over a custom attribute name.
2. Use custom attributes only when the information is not covered by an existing convention; document their meaning and type.
3. Avoid putting high-cardinality or sensitive values, such as user IDs, email addresses, or raw request URLs, into metric attributes.
4. Review convention stability and migration guidance when upgrading instrumentation or changing convention versions.
