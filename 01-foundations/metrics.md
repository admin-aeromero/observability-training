# Metrics

## Objective

Understand what metrics are, how they are classified, and how they help monitor system health and detect performance problems.

## What Is a Metric?

A **metric** is a numerical measurement collected over time. It represents a value that can be aggregated, compared against thresholds, or used to detect trends.

A metric typically answers these questions:

- How many requests were processed?
- How much CPU or memory is being used?
- How many operations failed?
- How long did a request take?
- Is system behavior changing over time?

Metrics are useful for real-time monitoring, alerting, dashboards, capacity planning, and trend analysis.

## Metric Example

```text
http_server_request_duration_seconds_count{service.name="checkout-service",http.method="POST"} 124
http_server_request_duration_seconds_sum{service.name="checkout-service",http.method="POST"} 48.75
http_server_request_duration_seconds_bucket{service.name="checkout-service",le="0.5"} 118
http_server_request_duration_seconds_bucket{service.name="checkout-service",le="1"} 123
```

This metric describes HTTP request duration for the `checkout-service`.

- `count` indicates how many requests were measured.
- `sum` indicates the total duration of those requests.
- `bucket` groups requests by duration thresholds.
- Labels such as `service.name` and `http.method` provide dimensions for filtering and aggregation.

## Metric Types

| Type | Description | Example |
|---|---|---|
| Counter | A value that only increases | Total HTTP requests |
| Gauge | A value that can increase or decrease | Current memory usage |
| Histogram | Distribution of values across buckets | Request duration |
| Summary | Distribution with calculated quantiles | Response time percentile |

### Counter

A counter represents a cumulative value, such as the total number of requests or errors since the service started.

```text
http_requests_total{service.name="checkout-service"} 1240
```

Counters should generally be evaluated as rates. For example, 50 requests in five minutes is more useful than an absolute counter value.

### Gauge

A gauge represents a measurement that can move in either direction.

```text
process_memory_usage_bytes{service.name="checkout-service"} 268435456
```

Common gauges include CPU utilization, memory usage, queue depth, and active connections.

### Histogram

A histogram measures how values are distributed across configured buckets.

```text
http_request_duration_seconds_bucket{le="0.5"} 118
http_request_duration_seconds_bucket{le="1"} 123
```

Histograms allow the calculation of rates, averages, and percentiles.

### Summary

A summary provides calculated quantiles, such as p50 or p95, on the collector or application side.

Summaries are useful for latency analysis, but histograms are usually preferred when aggregation across multiple instances is required.

## Labels and Cardinality

Labels add dimensions to metrics. Examples include service name, endpoint, HTTP method, environment, and instance.

```text
http_requests_total{service.name="checkout-service",http.route="/api/checkout",http.method="POST"} 385
```

Labels allow precise queries and dashboards, but their values should not contain highly variable or unique data.

Avoid labels based on values such as:

- User IDs
- Session IDs
- Trace IDs
- Email addresses
- Request or order numbers

Using identifiers with high cardinality can increase storage, cost, and query complexity.

## Counters and Rates

A raw counter is cumulative. A rate calculates how quickly the counter changes over time.

```promql
rate(http_requests_total[5m])
```

This query estimates the average number of HTTP requests per second during the last five minutes.

## Error Rate

The error rate can be calculated by dividing failed requests by the total number of requests.

```promql
sum(rate(http_requests_total{http.status_code=~"5.."}[5m]))
/
sum(rate(http_requests_total[5m]))
```

The result helps determine whether reliability is decreasing and whether an alert should be triggered.

## Prometheus Query Example

```promql
histogram_quantile(
  0.95,
  sum(rate(http_server_request_duration_seconds_bucket[5m]))
  by (le, service.name)
)
```

This query calculates the p95 request duration by service.

## Correlation with Logs and Traces

Metrics detect changes and trends, logs explain specific events, and traces show the complete path of a request.

During an investigation:

1. A metric detects an increase in latency or errors.
2. A trace identifies the service or operation responsible.
3. The associated logs provide the error message and context.

For example, a p95 latency metric may indicate a database problem; a trace can identify the slow database operation, and a log can show the associated timeout.

## Best Practices

- Use clear, consistent metric names.
- Follow OpenTelemetry and Prometheus naming conventions.
- Export only metrics that support monitoring or operational decisions.
- Use low-cardinality labels.
- Use counters for cumulative events.
- Use gauges for current state.
- Use histograms for latency and request duration.
- Define alert thresholds based on measurable indicators.
- Combine metrics with logs and traces for root-cause analysis.
- Avoid alerting on individual values that do not represent a meaningful trend.

## Common Mistakes

- Using a counter as an absolute value instead of calculating a rate.
- Adding unique IDs as metric labels.
- Measuring everything without a clear operational purpose.
- Alerting on CPU usage without considering application impact.
- Comparing metrics with incompatible units or dimensions.
- Using an average to hide high latency outliers.
- Configuring too many buckets or labels.
- Creating alerts without a corresponding runbook or validation process.

## Exercise

Analyze the following scenario:

> The `checkout-service` currently receives 200 requests per second. During the last five minutes, 20 requests per second were rejected with HTTP 500 responses.

Answer:

1. What error rate is the service experiencing?
2. Which metric type is appropriate for the total number of HTTP requests?
3. Which Prometheus function can calculate requests per second?
4. What metric could indicate whether request latency is increasing?
5. What additional fields should be preserved in logs and traces to correlate this problem?
