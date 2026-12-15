# Elastic Observability

## Objective

Understand how Elastic can collect, search, correlate, and visualize logs, metrics, traces, and events to investigate service reliability.

## What Is Elastic Observability?

Elastic Observability is a set of Elastic capabilities used to collect and analyze telemetry. It brings application performance monitoring, infrastructure monitoring, log analytics, uptime monitoring, and alerting into the Elastic Stack.

The main signals used in Elastic Observability are:

- **Logs:** Discrete application and infrastructure events.
- **Metrics:** Numerical measurements collected over time.
- **Traces:** Distributed request paths and span operations.
- **Events:** Deployments, configuration changes, incidents, or infrastructure changes.

Elastic can receive these signals directly or through OpenTelemetry and Elastic Agent.

## Elastic Architecture

```text
Applications
     |
     +--> OpenTelemetry SDK
     |
     +--> Elastic Agent
     |
     v
Fleet / Ingestion Pipeline
     |
     v
Elasticsearch
     |
     +--> Discover
     +--> Kibana Dashboards
     +--> APM
     +--> Alerting
     +--> AI for Observability
```

Elasticsearch stores and indexes data. Kibana provides search, visualization, investigation, and management capabilities.

## Data Collection

Elastic can collect telemetry using several methods:

| Method | Use |
|---|---|
| Elastic Agent | Collect logs, metrics, traces, and infrastructure data |
| OpenTelemetry SDK | Instrument applications and export OTLP telemetry |
| OpenTelemetry Collector | Receive, process, and route telemetry |
| APM Server | Receive APM and trace data |
| Ingest pipelines | Parse, normalize, enrich, and filter documents |
| APIs | Add application or event data programmatically |

The method should match the application technology and operational architecture.

## Unified Telemetry Model

Elastic telemetry should use consistent fields where possible.

Common fields include:

| Field | Purpose |
|---|---|
| `@timestamp` | Time at which the event occurred |
| `service.name` | Identifies the producing service |
| `service.version` | Identifies the deployed service version |
| `deployment.environment` | Identifies production, testing, or development |
| `host.name` | Identifies the host or node |
| `trace.id` | Correlates logs and traces |
| `transaction.id` | Identifies an application transaction |
| `span.id` | Identifies an operation within a trace |
| `event.dataset` | Identifies the source and data type |

Consistent field names improve dashboards and cross-signal searches.

## Logs

Logs are useful for investigating exact events and error conditions.

Example log:

```json
{
  "@timestamp": "2026-12-14T15:04:15Z",
  "service.name": "payment-service",
  "deployment.environment": "production",
  "log.level": "error",
  "trace.id": "4bf92f3577b34da6a3ce929d0e0e4736",
  "message": "Database connection timeout"
}
```

Logs should be:

- Structured whenever possible.
- Parsed by ingest pipelines or integrations.
- Correlated with trace IDs.
- Free of secrets and unnecessary personal data.
- Retained according to operational and regulatory requirements.

## Metrics

Metrics support dashboards, alerts, trend analysis, and service-level objectives.

Examples include:

- Request throughput.
- HTTP error percentage.
- Response duration percentiles.
- CPU and memory utilization.
- Database connection usage.
- Queue depth.
- Container restart count.

Metric data is useful for detecting changes and measuring impact. It should be combined with logs and traces to explain why a change occurred.

## Traces

Tracing shows the path of a request across services and dependencies.

A distributed checkout trace may include:

```text
checkout-service
├── validate-cart
├── payment-service
│   └── database-query
└── inventory-service
```

Elastic APM can help identify:

- Slow services.
- Failing transactions.
- Slow database operations.
- External dependency latency.
- Errors associated with a trace.
- Affected service instances or regions.

## Applications and Services

Elastic classifies application telemetry into services and transactions.

Useful views include:

- Service overview.
- Latency distribution.
- Throughput.
- Error rate.
- Service dependencies.
- Hosts and containers.
- Transaction details.
- Trace waterfall.

These views support the Golden Signals: latency, traffic, errors, and saturation.

## Service Maps

A service map represents observed dependencies between services.

Example:

```text
Checkout → Payment → Database
                    ↓
                 Audit
```

Service maps are useful for:

- Understanding request dependencies.
- Identifying downstream failure propagation.
- Locating frequently used external services.
- Prioritizing observability coverage.
- Investigating a change that affects multiple services.

The map shows observed behavior. It may omit dependencies that were not instrumented or sampled.

## Discover

Discover provides interactive search across indexed documents.

Operators can filter:

- Time range.
- Service.
- Environment.
- Log level.
- Host.
- Trace ID.
- Field value.

Search fields should be chosen consistently. An investigation may begin with broad filters and become more specific as evidence is discovered.

## ES|QL

Elastic Query Language (ES|QL) enables filtering, transformation, aggregation, and display of result data.

Example:

```esql
FROM logs-*
| WHERE @timestamp >= "2026-12-14T14:10:00Z"
    AND @timestamp <= "2026-12-14T14:30:00Z"
    AND service.name == "checkout-service"
    AND log.level == "error"
| STATS error_count = COUNT(*) BY message
| SORT error_count DESC
| LIMIT 20
```

Generated queries should be reviewed for:

- Correct index or data view.
- Valid field names.
- Inclusive or exclusive time boundaries.
- Required service and environment filters.
- Appropriate result limits.
- PII or secret exposure.

## Dashboards

Dashboards should present:

- Service health.
- Request volume.
- Error rate.
- Latency percentiles.
- Saturation indicators.
- Recent deployments.
- Open alerts.
- Links to traces and logs.

Use consistent units, time ranges, and service filters. Avoid dashboards that combine unrelated environments or services without clear labels.

## Alerting

Elastic alerts can detect abnormal conditions in logs or metrics.

A useful alert includes:

- Scope.
- Condition.
- Time window.
- Threshold or query.
- Severity.
- Service owner.
- Runbook link.
- Dashboard link.
- Validation step.

Alert on sustained user impact when possible. Avoid alerts that are only based on a resource threshold without evidence of application impact.

## Investigating an Incident

A typical Elastic investigation follows these steps:

```text
1. Detect the alert or symptom.
2. Confirm user impact and affected service.
3. Establish the incident time range.
4. Compare current and baseline metric data.
5. Inspect service maps and dependencies.
6. Analyze traces for slow or failing operations.
7. Search correlated logs using trace IDs.
8. Review deployment and infrastructure changes.
9. Form and validate hypotheses.
10. Document the result and corrective action.
```

## Correlation Workflow

Example cross-signal investigation:

```text
Metric:
checkout-service HTTP 500 rate increased.

Trace:
Most failures include a slow payment-service database span.

Log:
The database connection timed out in payment-service.

Deployment:
Payment-service version 3.2.1 was deployed five minutes before the increase.

Validation:
Compare traces and logs with version 3.2.0 and a healthy region.
```

No single signal proves the root cause. The evidence set and validation determine the conclusion.

## OpenTelemetry and Elastic

OpenTelemetry can send traces, metrics, and logs to Elastic using OTLP.

Recommended practices include:

- Use standard resource attributes.
- Preserve trace and span IDs.
- Configure semantic conventions consistently.
- Filter sensitive data before indexing.
- Route telemetry through an OpenTelemetry Collector.
- Define sampling based on operational needs.
- Use consistent service and environment names.

## Security and Governance

- Apply role-based access control.
- Use separate spaces or roles for teams when appropriate.
- Encrypt network communication.
- Protect PII and secrets.
- Define index and data-view permissions.
- Configure retention and lifecycle policies.
- Log administrative and alert changes.
- Restrict tools and AI actions through policy.

## Common Mistakes

- Treating an alert as proof of a root cause.
- Searching without a service and time scope.
- Using inconsistent service names.
- Exporting PII or secrets.
- Overusing broad wildcard queries.
- Retaining every trace indefinitely.
- Combining environments in a shared dashboard.
- Using averages that hide latency outliers.
- Closing incidents without recovery validation.

## Exercise

Analyze the following scenario:

> The checkout HTTP 500 rate increased in production from 14:10 to 14:30 UTC. Traces show slow payment-service database spans, and an error log contains a database timeout message.

Answer:

1. Which Elastic views should be used first?
2. Which fields are required to correlate the log and trace?
3. What ES|QL or KQL filters would scope the investigation?
4. What deployment evidence should be reviewed?
5. What validation is required before stating that the database caused the incident?
