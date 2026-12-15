
# Enterprise SRE and AI-Powered Observability Lab

This repository provides a complete hands-on training environment focused on Site Reliability Engineering (SRE), OpenTelemetry, Grafana, Elastic Observability, and AI-powered operations.

## Learning Goals

Participants will learn how to:

- Instrument applications using OpenTelemetry.
- Collect metrics, logs, and traces using industry standards.
- Visualize and analyze telemetry with Grafana and Elastic.
- Use AI capabilities to accelerate incident detection and root cause analysis.
- Validate AI-generated findings using deterministic evidence.
- Apply governance and safety controls before operational decisions.
- Explain the fundamental concepts of observability and its differences from traditional monitoring.
- Identify the four main types of telemetry data: metrics, logs, traces, and events.
- Understand the purpose of OpenTelemetry as a standard for generating and transporting observability signals.
- Interpret service indicators using SLIs, SLOs, and SLAs.
- Apply the Golden Signals and the RED and USE methods to detect, classify, and investigate performance problems.
- Correlate technical signals and events to diagnose incidents with greater accuracy.

## Training Workflow

Application

↓

OpenTelemetry

↓

Telemetry Pipeline

↓

Grafana + Elastic

↓

AI-Assisted Analysis

↓

Human Validation

↓

Operational Decision

## Core Technologies

- OpenTelemetry
- Grafana
- Prometheus
- Loki
- Tempo
- Elastic Observability
- ES|QL
- Elastic AI for Observability
- Grafana Assistant

## Business Outcomes

- Reduce Mean Time To Detection (MTTD)
- Reduce Mean Time To Resolution (MTTR)
- Improve Reliability Engineering Practices
- Enable Safe Adoption of Generative AI in Operations

## Target Audience

- SRE Engineers
- Platform Engineers
- DevOps Engineers
- Operations Teams
- Application Support Teams
- Cloud Engineers


## Observability Training Goals

## Repository Structure

observability-training/
│
├── README.md
│
├── 01-foundations/
│   ├── Foundations.md
│   ├── observability-basics.md
│   ├── metrics.md
│   ├── logs.md
│   ├── traces.md
│   ├── golden-signals.md
│   ├── sli-slo-sla.md
│   └── red-vs-use-method.md
│
├── 02-opentelemetry/
│   ├── README.md
│   ├── architecture.md
│   ├── collector/
│   │   ├── otel-collector.yaml
│   │   └── README.md
│   ├── instrumentation/
│   │   ├── java.md
│   │   ├── dotnet.md
│   │   ├── nodejs.md
│   │   └── python.md
│   └── semantic-conventions.md
│
├── 03-grafana/
│   ├── README.md
│   ├── dashboards.md
│   ├── prometheus.md
│   ├── loki.md
│   ├── tempo.md
│   ├── alerting.md
│   └── grafana-assistant.md
│
├── 04-elastic/
│   ├── README.md
│   ├── elastic-observability.md
│   ├── esql.md
│   ├── ai-observability.md
│   ├── agent-builder.md
│   └── root-cause-analysis.md
│
├── 05-ai-observability/
│   ├── README.md
│   ├── prompt-engineering.md
│   ├── ai-evaluation-framework.md
│   ├── hallucinations.md
│   ├── deterministic-vs-generative.md
│   └── incident-investigation.md
│
├── 06-ai-safety/
│   ├── README.md
│   ├── pii-protection.md
│   ├── prompt-injection.md
│   ├── governance.md
│   ├── human-in-the-loop.md
│   └── secure-runbooks.md
│
├── 07-incident-scenarios/
│   ├── latency-spike/
│   ├── memory-leak/
│   ├── cpu-saturation/
│   ├── vector-search-timeout/
│   ├── kubernetes-crashloop/
│   └── ecommerce-checkout-failure/
│
├── 08-hands-on-labs/
│   ├── lab01-telemetry-generation.md
│   ├── lab02-opentelemetry-collector.md
│   ├── lab03-grafana-investigation.md
│   ├── lab04-elastic-investigation.md
│   ├── lab05-ai-assisted-rca.md
│   └── lab06-runbook-validation.md
│
├── 09-capstone-lab/
│   ├── README.md
│   ├── scenario.md
│   ├── student-guide.md
│   ├── instructor-guide.md
│   └── answer-key.md
│
├── assets/
│   ├── diagrams/
│   ├── screenshots/
│   └── presentations/
│
└── datasets/
    ├── logs/
    ├── metrics/
    └── traces/


### Benefits of Training

#### Benefits for Participants

- Build practical skills in OpenTelemetry instrumentation and telemetry collection.
- Learn to investigate incidents using metrics, logs, traces, dashboards, and service maps.
- Understand how to calculate and interpret SLIs, SLOs, error budgets, and burn rates.
- Gain experience correlating Grafana and Elastic telemetry during real incident scenarios.
- Learn to distinguish confirmed evidence, hypotheses, and assumptions during root-cause analysis.
- Develop safe prompting, validation, and human-in-the-loop practices for AI-assisted operations.
- Improve the ability to communicate incident impact, evidence, decisions, and corrective actions.
- Practice structured investigation and troubleshooting in a vendor-neutral environment.
- Gain experience working with runbooks and evaluating whether AI-generated recommendations are safe.
- Strengthen confidence in identifying performance and reliability problems across distributed systems.

#### Benefits for the Business

- Reduce Mean Time to Detection (MTTD) through better dashboards, alerts, and telemetry coverage.
- Reduce Mean Time to Resolution (MTTR) through faster correlation and evidence-based investigations.
- Improve system reliability by identifying capacity risks and recurring failure patterns earlier.
- Increase confidence in service-level decisions through consistent SLIs, SLOs, and error budgets.
- Reduce alert fatigue by improving alert quality and prioritizing measurable user impact.
- Improve incident communication and standardize operational investigation practices.
- Enable controlled adoption of generative AI in operations.
- Lower operational risk by requiring deterministic evidence, governance, and human approval.
- Improve cross-team collaboration among SRE, platform, development, security, and operations teams.
- Reduce costs associated with telemetry sprawl by using consistent standards and focused retention.
- Accelerate onboarding by providing repeatable training, scenarios, and reference runbooks.
- Create a measurable foundation for AI-assisted root-cause analysis without replacing engineering judgment.

#### Example Training Outcomes

The following outcomes can be measured through workshops, labs, and capstone evaluation:

| Outcome | Example Measure |
|---|---|
| Participants can instrument an application | Generate metrics, logs, and traces for a sample workload |
| Participants can correlate telemetry | Move from an alert to traces and logs using service and trace identifiers |
| Participants can calculate reliability | Compute an availability SLI and remaining error budget |
| Participants can investigate a failure | Complete a structured incident timeline and validate a root-cause hypothesis |
| Participants can evaluate AI output | Identify unsupported statements and missing evidence |
| Participants can follow safe operations | Require human approval before a simulated operational action |