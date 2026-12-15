# OpenTelemetry Architecture

## Objective

Understand how applications generate telemetry, how the OpenTelemetry Collector receives and processes it, and how the data reaches Grafana and Elastic.

## Architecture Overview

```text
Demo Application
       |
       | OpenTelemetry SDK
       v
OpenTelemetry Collector
       |
       +--------------------+
       |                    |
       v                    v
   Grafana              Elastic
 Prometheus/Loki        Observability
    /Tempo
```

The architecture separates:

- **Telemetry generation:** Instrumented applications and infrastructure.
- **Telemetry collection:** The OpenTelemetry Collector receives, processes, and exports signals.
- **Telemetry storage:** Grafana-compatible and Elastic-compatible backends retain the data.
- **Telemetry analysis:** Dashboards, queries, alerts, and AI-assisted investigations use stored telemetry.

## Main Components

| Component | Responsibility | Example |
|---|---|---|
| Demo application | Generates logs, metrics, and traces | Checkout or payment service |
| OpenTelemetry SDK | Implements instrumentation in a language | Java, .NET, Node.js, or Python SDK |
| Instrumentation library | Generates telemetry automatically | HTTP, database, and messaging libraries |
| OpenTelemetry Collector | Receives, transforms, batches, and exports telemetry | Agent or gateway collector |
| Grafana stack | Stores and visualizes compatible telemetry | Prometheus, Loki, and Tempo |
| Elastic | Stores and analyzes logs, metrics, and traces | Elastic Observability |

## Telemetry Flow

```text
1. A user sends a request.
2. The application creates spans and propagates trace context.
3. The SDK records metrics and structured log context.
4. The SDK or Collector receives the telemetry.
5. The Collector processes the telemetry.
6. Exporters send signals to observability backends.
7. Operators query and correlate the data.
```

## Instrumented Application

Applications generate telemetry using:

- **Automatic instrumentation:** Framework libraries create spans and metrics without source-code changes.
- **Manual instrumentation:** Developers add custom spans, metrics, events, or attributes.
- **Zero-code instrumentation:** An agent starts and configures telemetry at application runtime.

The application should generate telemetry for meaningful operations rather than every internal function call.

## OpenTelemetry SDK

The SDK manages telemetry generation and export. It commonly provides:

- Tracer, meter, and logger providers.
- Context and baggage propagation.
- Resource attributes.
- Sampling configuration.
- Batch or simple processors.
- OTLP exporters.

Example resource attributes may include:

```text
service.name=checkout-service
service.version=1.4.2
deployment.environment=training
host.name=checkout-pod-01
```

## OpenTelemetry Collector

The Collector provides a vendor-neutral pipeline for receiving and processing telemetry.

### Receivers

Receivers accept telemetry from applications and infrastructure.

Common receivers include:

- OTLP receiver.
- Host metrics receiver.
- Kubernetes receiver.
- Prometheus receiver.
- Filelog receiver.
- Jaeger or Zipkin receiver.

### Processors

Processors modify or filter telemetry before export.

Examples include:

- Batch processor.
- Resource processor.
- Attributes processor.
- Memory limiter.
- Transform processor.
- Filter processor.
- Tail sampling processor.

Processors should be used for legitimate operations such as batching, resource enrichment, sampling, and sensitive-data removal.

### Exporters

Exporters send processed telemetry to one or more destinations.

```text
OTLP Exporter → Grafana-compatible backend
OTLP Exporter → Elastic
Prometheus Exporter → Prometheus
```

## Collector Deployment Patterns

### Agent Pattern

```text
Application → Local Collector Agent → Backend
```

An agent runs close to the application, often as a sidecar or daemon. It performs initial processing and reduces direct application connections to each backend.

### Gateway Pattern

```text
Application → Collector Agents → Collector Gateway → Backends
```

A gateway centralizes processing such as sampling, enrichment, routing, and batching. It is useful for multiple applications or Kubernetes nodes.

## Pipeline Configuration

A Collector pipeline combines one or more receivers, processors, and exporters.

```text
receivers:
  otlp:
    protocols:
      grpc:
      http:

processors:
  batch:
  memory_limiter:

exporters:
  otlp/grafana:
  otlp/elastic:

service:
  pipelines:
    traces:
      receivers: [otlp]
      processors: [memory_limiter, batch]
      exporters: [otlp/grafana, otlp/elastic]
```

Each signal can have independent pipelines and exporters.

## Trace Propagation

The application propagates a trace context to downstream services and the Collector.

```text
Client
  → checkout-service
    → payment-service
      → database
```

The context follows the request across service boundaries. This allows Grafana Tempo and Elastic traces to reconstruct the complete path.

The Collector should preserve trace IDs and service attributes instead of modifying correlation identifiers without an explicit need.

## Correlation Between Backends

The same request can be represented across multiple backends:

- Prometheus stores metrics.
- Loki stores logs.
- Tempo stores traces.
- Elastic stores indexed telemetry.

Consistent resource attributes, trace IDs, and timestamps allow operators to navigate from a dashboard to a trace and then to associated logs.

## High Availability and Scaling

A production deployment should consider:

- Collector resource limits.
- Queue length and memory usage.
- Retry behavior.
- Multiple collector instances.
- Load balancing.
- Network failure handling.
- Sampling policy consistency.
- Secure authentication and encryption.

The Collector should not become a single point of failure or a bottleneck.

## Security and Governance

Telemetry can contain sensitive information.

- Encrypt communication with TLS.
- Authenticate SDK and Collector connections.
- Apply least-privilege access to backends.
- Remove secrets, tokens, passwords, and personal data.
- Use attributes that are useful for operations.
- Define data retention by telemetry type.
- Monitor Collector health and export failures.

## Common Mistakes

- Sending telemetry directly to every backend from every application.
- Using one pipeline for every signal without considering requirements.
- Disabling memory protection.
- Exporting unfiltered data indefinitely.
- Removing trace IDs or service attributes during processing.
- Running only one Collector without resilience.
- Instrumenting all internal calls without meaningful boundaries.
- Adding secrets to span attributes or logs.

## Exercise

Analyze the following architecture:

> A checkout application sends OTLP telemetry to a Collector. The Collector processes the data and exports metrics to Prometheus, logs to Loki, and traces to Tempo. Elastic also receives selected traces and logs.

Answer:

1. Which component instruments the checkout application?
2. Which Collector components receive and export telemetry?
3. Which processor could protect the Collector from memory exhaustion?
4. How can a log be correlated with a trace?
5. What security controls should be applied before exporting production telemetry?


