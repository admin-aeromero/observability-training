# SLI, SLO, and SLA

## Objective

Understand the difference between service level indicators, objectives, and agreements, and learn how to use them to measure and communicate reliability.

## Why Reliability Needs Measurements

A system can appear healthy in infrastructure dashboards while users experience slow responses or failed transactions. Reliability must therefore be measured from the user's perspective.

Service levels provide a shared way to:

- Describe expected service behavior.
- Define measurable reliability targets.
- Prioritize reliability work.
- Communicate service status to users and stakeholders.
- Balance feature delivery with operational risk.

## SLI: Service Level Indicator

A **Service Level Indicator (SLI)** is a quantitative measurement of a service's behavior.

An SLI is calculated by dividing valid successful events by all valid events, when applicable.

```text
SLI = (Good events / Valid events) × 100
```

Common SLI examples include:

| Category | Example SLI |
|---|---|
| Availability | Percentage of successful HTTP requests |
| Latency | Percentage of requests completed within 500 ms |
| Throughput | Percentage of processing jobs completed successfully |
| Freshness | Percentage of records updated within five minutes |
| Durability | Percentage of accepted writes retained without loss |

An SLI must have a clear event source and a precise definition of valid, good, and bad events.

### Availability SLI Example

```text
Good events: HTTP requests that return 200–399
Valid events: HTTP requests except excluded health checks
SLI: Good events / Valid events × 100
```

### Latency SLI Example

```text
Good events: Requests completed within 500 ms
Valid events: Requests that complete or fail during the measurement window
SLI: Good requests / Valid requests × 100
```

The latency threshold and measurement distribution must match the user experience.

## SLO: Service Level Objective

A **Service Level Objective (SLO)** is a target for an SLI over a defined time window.

```text
99.9% of checkout requests will complete successfully over 30 days.
95% of checkout requests will complete within 500 ms over 30 days.
```

An SLO should include:

- A specific SLI.
- A target percentage.
- A measurement window.
- The system or service boundary.
- Any exclusions.
- A responsible team or owner.

### Error Budget

The **error budget** is the allowed amount of unmet SLO behavior during a period.

```text
SLO: 99.9% availability
Error budget: 0.1% of valid requests
```

For 1,000,000 requests in a 30-day window, the error budget allows approximately 1,000 unsuccessful requests.

An error budget helps teams make tradeoffs:

- Slow down risky releases when the budget is nearly exhausted.
- Improve reliability through corrective work.
- Continue feature delivery when reliability is within budget.
- Review incidents that consume a significant part of the budget.

The error budget should reflect the operational impact of missing the SLO, not merely follow a convention.

## SLA: Service Level Agreement

A **Service Level Agreement (SLA)** is a formal agreement between a service provider and customer. It usually includes obligations, measurement rules, exclusions, and consequences when targets are not met.

An SLA may offer service credits or require notification and corrective action.

In general:

- An SLI measures a service property.
- An SLO sets an internal or contractual reliability target.
- An SLA defines a customer-facing commitment and possible consequences.

## Relationship Between SLI, SLO, and SLA

```text
User experience
      ↓
SLI: How is the user experience measured?
      ↓
SLO: What reliability target should the team achieve?
      ↓
SLA: What commitment is documented for the customer?
```

SLAs should not be used as the only reliability target. Internal SLO targets are usually stricter than contractual SLA targets so the team has time to respond before a customer commitment is breached.

For example:

```text
SLI: Successful checkout requests
SLO: 99.95% over 30 days
SLA: 99.9% over 30 days
```

## Defining a Good SLI

A useful SLI should be:

- **Relevant:** It represents an experience users care about.
- **Measurable:** It can be calculated consistently.
- **Actionable:** The team can investigate or improve it.
- **Defined:** It identifies valid events and exclusions.
- **Time-bound:** It is evaluated over a clear measurement window.
- **Comparable:** It can be tracked across deployments and services.

Avoid using CPU utilization alone as an availability SLI. CPU can be high while the user experience remains healthy, or low while users are experiencing failures.

## Choosing an SLO

An SLO should reflect the cost of reliability and the impact of failure.

Consider:

- Customer impact.
- Business criticality.
- Current baseline performance.
- Existing architecture constraints.
- Error-budget policy.
- Measurement quality.
- Dependencies outside direct team control.

Start with one or two critical user journeys rather than attempting to define SLOs for every metric.

## Burn Rate

**Burn rate** measures how quickly an error budget is being consumed.

```text
Burn rate = Error rate observed / Error rate allowed by the SLO
```

If an SLO allows a 0.1% error budget and the observed error rate is 1%, the burn rate is approximately 10.

Multiple alert windows can detect both:

- Fast, severe incidents.
- Slow, sustained reliability degradation.

Fast alerts require urgent response. Slow alerts are useful for preserving the error budget over longer periods.

## Time Windows

Service objectives commonly use rolling windows, such as 28 or 30 days.

A rolling window:

- Provides a current view of reliability.
- Evaluates all requests during the period.
- Produces a continuously changing status.
- Supports periodic reliability reviews.

Short windows can support operational alerts, while longer windows support trend and error-budget analysis.

## Good and Bad Events

An SLI calculation requires precise event classification.

Example:

```text
Valid request:
- HTTP request reaching checkout
- Request completed or failed

Good request:
- Response in 200–399 range
- Response completed within the latency threshold

Bad request:
- HTTP 500 response
- Timeout
- Invalid result
- Response outside the latency threshold
```

Only define exclusions that are justified by product or measurement requirements.

## Common Mistakes

- Defining targets without identifying the affected user journey.
- Using infrastructure metrics as if they were user-facing SLIs.
- Setting 100% availability as an objective.
- Creating separate SLOs that cannot be measured consistently.
- Using too many measurement windows and thresholds.
- Hiding exclusions in unclear documentation.
- Creating alerts that do not consume or protect an error budget.
- Confusing an SLO target with an instantaneous dashboard value.

## Exercise

Analyze the following scenario:

> An e-commerce checkout service receives 500,000 valid requests in 30 days. 499,000 complete successfully. The team has defined a 99.9% availability SLO.

Answer:

1. What is the availability SLI?
2. Did the service meet the 99.9% SLO?
3. How many successful requests could be missing if the service spent the full error budget?
4. What should the team do if the error budget is consumed quickly?
5. What additional SLI could measure checkout latency?
