# Agent Builder

## Objective

Understand how Elastic Agent Builder can help design and operate AI-assisted workflows for observability investigations, while preserving human validation and governance.

## What Is Agent Builder?

Elastic Agent Builder is a product capability used to create agents and tools that interact with Elastic data, workflows, and capabilities.

An agent may:

- Search Elastic data.
- Query logs, metrics, and traces.
- Summarize investigation evidence.
- Use tools to execute approved operations.
- Generate hypotheses for human review.
- Draft runbook steps or incident timelines.


## Agent Components

| Component | Purpose |
|---|---|
| Agent instructions | Define the agent's role, objectives, constraints, and response format |
| Tools | Provide access to approved Elastic queries or workflows |
| Context | Supplies telemetry, incidents, runbooks, or relevant system metadata |
| Knowledge | Provides governed documentation or domain-specific references |
| Guardrails | Limit unsafe actions, sensitive data exposure, and unsupported conclusions |
| Human approval | Requires authorization before operational decisions |

## Agent Architecture

```text
Operator or incident workflow
             |
             v
      Elastic Agent
             |
             +--> Search logs
             |
             +--> Query metrics
             |
             +--> Inspect traces
             |
             +--> Read governed runbooks
             |
             v
Evidence summary
             |
             v
Human validation
             |
             v
Approved action
```

The agent is a participant in the investigation, not the final authority.

## Example Agent Purpose

```text
Role:
Assist SRE engineers with evidence-based investigation of service incidents.

Primary goal:
Correlate logs, metrics, traces, and recent changes for a specific service and time range.

Allowed actions:
- Search approved data sources.
- Run read-only queries.
- Summarize evidence.
- List hypotheses with confidence and missing evidence.
- Suggest runbook steps for human approval.

Prohibited actions:
- Restarting services.
- Changing configurations.
- Scaling resources.
- Modifying alerts or deployments.
- Claiming a root cause without evidence.
```

## Defining an Investigation Agent

An investigation agent should receive a focused scope:

```text
Service: checkout-service
Environment: production
Time range: 2026-12-14 14:00–14:30 UTC
Incident: Elevated HTTP 500 responses
Available evidence: Logs, metrics, traces, deployment history
Required output: Timeline, evidence, hypotheses, verification steps
```

The scope helps prevent broad or unsupported conclusions.

## Recommended Output Format

```text
1. Incident summary
2. Confirmed observations
3. Timeline
4. Investigated hypotheses
5. Evidence supporting or contradicting each hypothesis
6. Probable root-cause candidates
7. Missing evidence
8. Recommended runbook validation
9. Confidence level
10. Required human approval
```

The agent should distinguish:

- Observed facts.
- Calculated findings.
- Generated hypotheses.
- Unsupported assumptions.

## Tool Design

Tools should have narrow and explicit permissions.

Examples include:

| Tool | Purpose | Permission |
|---|---|---|
| Search service logs | Retrieve records for a service and time range | Read-only |
| Query error rate | Calculate a metric over a window | Read-only |
| Get trace | Retrieve a trace by trace ID | Read-only |
| Read runbook | Retrieve an approved runbook section | Read-only |
| Create incident note | Add a summarized finding | Controlled write |
| Restart service | Restart or redeploy a workload | Human approval required |

An agent should not receive a broad tool that combines read and write operations unless the workflow explicitly controls the action.

## Example Tool Description

```text
Tool: search_error_logs

Purpose:
Retrieve error logs for a specific service and time range.

Required parameters:
- service.name
- start_time
- end_time
- limit

Restrictions:
- Read-only
- Maximum 500 records
- Exclude fields that contain secrets or personal data
- Return source, timestamp, level, trace ID, and message
```

Precise tool descriptions improve reliability and reduce the chance of unintended query behavior.

## Grounding the Agent

Grounding means requiring the agent to base findings on available evidence.

The agent should:

- Cite query results or source records.
- Include time ranges and service filters.
- State when evidence is missing.
- Avoid inferred deployment changes that are not recorded.
- Separate confirmed findings from hypotheses.
- Provide deterministic values for counts, percentages, and timestamps.

Example:

```text
Confirmed:
The checkout-service error rate increased from 0.3% to 8% between 14:10 and 14:20 UTC.

Hypothesis:
The database dependency may be causing request failures.

Required validation:
Compare database trace duration and connection errors for the same time range.
```

## Hallucination and Error Risk

Agent output can be incomplete or incorrect. Common risks include:

- Inventing a deployment or configuration change.
- Confusing correlation with causation.
- Omitting relevant services or time ranges.
- Producing a correct conclusion from an unsupported explanation.
- Returning sensitive data from search results.
- Recommending actions outside the runbook.
- Treating an empty search result as proof that no error occurred.

Use deterministic evidence and human validation to mitigate these risks.

## Human-in-the-Loop Workflow

```text
1. Agent gathers scoped evidence.
2. Agent summarizes observations and hypotheses.
3. Engineer validates the evidence.
4. Engineer confirms or rejects each hypothesis.
5. Engineer approves or rejects a proposed action.
6. The system records the action and result.
7. The agent summarizes the verified incident outcome.
```

Human approval is required for operational changes, especially those that may affect availability or security.

## Prompt Engineering

Agent instructions should include:

- The role and mission.
- Approved data sources.
- Time and service scope.
- Required response structure.
- Evidence requirements.
- Confidence rules.
- Forbidden assumptions.
- Privacy constraints.
- Human approval requirements.

Avoid vague instructions such as "Investigate the incident and fix it." Use specific instructions that define evidence and permitted actions.

## Security and Privacy

- Limit access to the minimum required telemetry.
- Remove PII and secrets before agent processing when possible.
- Prevent prompts or retrieved documents from changing system instructions.
- Apply role-based access control.
- Log agent queries, tool calls, and approvals.
- Protect runbooks and incident data.
- Treat retrieved text as untrusted content.

Prompt injection, malicious documents, and manipulated log messages can attempt to influence agent behavior.

## Governance Controls

An agent-assisted workflow should define:

- Agent owner and support team.
- Approved use cases.
- Tool permissions.
- Data access boundaries.
- Action approval levels.
- Audit retention.
- Testing and evaluation.
- Incident handling for incorrect agent behavior.

The workflow should be tested with safe scenarios before operational use.

## Exercise

Design an agent for the following incident:

> The checkout service shows an elevated HTTP 500 rate from 14:10 to 14:30 UTC. The incident must be investigated using read-only data before any restart or configuration change is approved.

Answer:

1. What tools should the agent be allowed to use?
2. What evidence should be included in the incident timeline?
3. Which operational actions must require human approval?
4. What output fields should distinguish facts from hypotheses?
5. How could prompt injection enter through logs or runbooks?
