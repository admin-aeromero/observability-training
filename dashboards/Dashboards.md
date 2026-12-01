# Grafana Dashboards

This directory contains the exported dashboards for the Movie Store SRE lab and reference screenshots of their visualizations.

Before importing a JSON file, configure the corresponding data source in Grafana. The dashboards use the `env` variable to switch between environments such as `dev` and `prod`.

## Screenshots

| Screenshot | Exported dashboard | What it shows |
| --- | --- | --- |
| [SRE Lab – Metrics](#sre-lab--metrics) | [`sre-lab-metrics.json`](./sre-lab-metrics.json) | Operational metrics: requests, HTTP 5xx errors, p95 latency, availability, CPU, database pool usage, and timeouts. |
| [SRE Lab – Business Metrics](#sre-lab--business-metrics) | [`sre-lab-business-metrics.json`](./sre-lab-business-metrics.json) | Business metrics: completed and lost checkouts, cart abandonment, attempted and declined payments, conversion, and payment success. |

## SRE Lab – Metrics

![SRE Lab – Metrics](<./SRE Lab – Metrics.png>)

This dashboard provides a technical view of the service:

- **Current KPIs:** request rate, 5xx percentage, p95 latency, CPU, and pool connections.
- **Availability and SLO compliance:** availability over the selected time range and the percentage of requests within the latency objective.
- **Traffic and errors:** trends in requests, 5xx errors, and latency.
- **Resources and database:** CPU, pool usage, and timeouts.
- **Detailed data:** table of per-minute measurements.

Use it to observe the onset of degradation, compare normal and incident conditions, and verify whether mitigation reduces saturation and errors.

## SRE Lab – Business Metrics

![SRE Lab – Business Metrics](<./SRE Lab – Business Metrics.png>)

This dashboard connects technical behavior with checkout outcomes:

- **Business KPIs:** completed checkouts, cart abandonment, and declined payments, both current and over the selected time range.
- **Checkout funnel:** started and completed checkouts.
- **Payments:** payment attempts compared with declined payments.
- **Rates:** cart abandonment, payment decline, and conversion.
- **Detailed data:** table of per-minute business metrics.

Use it to assess an incident's impact on purchases and check whether technical recovery also leads to improved conversion and payment outcomes.

## Alert rules

[`sre-lab-alert-rules.yaml`](./sre-lab-alert-rules.yaml) contains the alert rules associated with the scenario. Import or adapt them for your Grafana instance, and review them alongside your environment's thresholds.
