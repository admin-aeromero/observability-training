# Foundations

## Objetivo

Establecer una base sólida de observabilidad para comprender cómo se recopilan, relacionan e interpretan los datos de telemetría.

### Telemetry Data (logs, metrics, traces)

**Logs:** a textual log of a discrete event at a specific time.

* Example: A logged login attempt recorded with timestamp, user ID, and IP address
Ideal for: Troubleshooting, debugging, and verifying code execution

**Metrics:** numerical measurements over time (temporal data) that reflect system performance.
* Example: CPU utilization at 85% or HTTP request rate of 1200/s.
Ideal for: Real-time monitoring, alerts, and trend analysis

**Traces:** the path of a request or transaction through various system components, divided into segments.
* Example: tracking a payment process through microservices on an e-commerce platform.
Ideal for: identifying performance bottlenecks and understanding request flows in distributed architectures.



## Contenido

- [Observability Basics](./observability-basics.md)
- [Metrics](./metrics.md)
- [Logs](./logs.md)
- [Traces](./traces.md)
- [SLI, SLO and SLA](./sli-slo-sla.md)
- [Golden Signals](./golden-signals.md)
- [RED vs USE Method](./red-vs-use-method.md)

## Estructura del módulo

```text
01-foundations/
├── README.md
├── observability-basics.md
├── metrics.md
├── logs.md
├── traces.md
├── sli-slo-sla.md
├── golden-signals.md
└── red-vs-use-method.md
```