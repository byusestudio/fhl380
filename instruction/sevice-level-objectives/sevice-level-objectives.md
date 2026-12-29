# Service level objectives

In the previous topic, we established the security requirements necessary to protect data and control access within your enterprise-quality humanitarian software. While security ensures that only the right people can access the system, reliability ensures that the system is actually there when they need it. In the "Design" module, we have already mapped out our architectural components and interactions. Now, we must define the metrics that govern how well that architecture performs under pressure.

Designing for reliability is not about achieving absolute perfection; it is about defining acceptable thresholds of failure. In the context of SE Studio, where your software may serve critical humanitarian needs, understanding the balance between cost, complexity, and uptime is essential. We achieve this balance through the triplet of reliability metrics: Service Level Indicators (SLI), Service Level Objectives (SLO), and Service Level Agreements (SLA), alongside the critical disaster recovery metrics of `RPO` and `RTO`.

## Measuring Reliability

Reliability is often a vague concept until it is quantified. To design a system that "works well," we must first define what "working" looks like. We do this by breaking reliability down into three distinct layers of increasing abstraction.

### Service Level Indicators (SLI)

A Service Level Indicator is a quantitative measure of some aspect of the level of service that is provided. Think of this as the raw data you collect from your system. Common indicators include:

*   **Availability:** The proportion of time that a service is functional (e.g., the ratio of successful requests to total requests).
*   **Latency:** The time it takes to service a request (e.g., the `p95` or 95th percentile response time).
*   **Throughput:** The number of operations processed per second.
*   **Durability:** The probability that data remains intact over a period of time.

In your SE Studio project, an SLI might be the percentage of `HTTP 200` responses returned by your server over a five-minute window. If your system is experiencing high `HTTP 500` errors, your SLI will drop, indicating a reliability issue.

### Service Level Objectives (SLO)

A Service Level Objective is a target value or range of values for a service level that is measured by an SLI. This is the goal your team sets for itself. It is usually expressed as `SLI <= Target` or `Lower Bound <= SLI <= Upper Bound`.

For example, if your SLI is "the latency of the data entry API," your SLO might be "99% of data entry API requests will complete in under `200ms` over a rolling 30-day period." 

Setting SLOs is a design decision. It forces you to consider the trade-offs between speed and stability. A 100% SLO is practically impossible and prohibitively expensive; choosing `99.9%` (known as "three nines") implies that you can tolerate roughly 43 minutes of downtime per month.

### Service Level Agreements (SLA)

A Service Level Agreement is a formal contract between a service provider and an end-user that defines the consequences of failing to meet the SLO. While SLOs are internal goals for the engineering team, SLAs are external promises. In a commercial environment, failing an SLA usually results in financial penalties or service credits. In a humanitarian context, the "penalty" might be a loss of trust or the inability of field workers to perform life-saving tasks.

## Disaster Recovery Metrics: RPO and RTO

While SLOs manage the day-to-day performance of your system, we also need metrics for when things go catastrophically wrong—such as a database corruption or a regional data center outage. This is where `RPO` and `RTO` come into play.

### Recovery Point Objective (RPO)

`RPO` defines the maximum amount of data loss that is acceptable, measured in time. It answers the question: "How much data can we afford to lose?"

If you perform a database backup every 24 hours, and your database crashes right before the next backup, you have lost 24 hours of data. In this case, your `RPO` is 24 hours. If your humanitarian project involves real-time tracking of medical supplies, a 24-hour `RPO` might be unacceptable, necessitating more frequent backups or streaming replication to achieve an `RPO` of minutes or seconds.

### Recovery Time Objective (RTO)

`RTO` defines the maximum amount of time it should take to restore the system after a failure. It answers the question: "How long can we afford to be down?"

If your server goes down and it takes your team four hours to provision a new one and restore the data from a backup, your `RTO` is 4 hours. Designing for a low `RTO` (e.g., minutes) often requires automated failover and redundant architecture, which increases the complexity of your design.

The following diagram illustrates the relationship between the moment of disaster and these two metrics:

```mermaid
%%{init: { 'theme': 'neutral', 'themeVariables': { 'mainBkg': '#ffffff', 'lineColor': '#000000', 'primaryTextColor': '#000000', 'actorBorder': '#000000', 'participantBorder': '#000000', 'noteBorderColor': '#000000' } }}%%
flowchart LR
    A[Normal Operation] --> B((Disaster Event))
    B --> C[System Restored]
    
    subgraph DataLoss [Data Loss Period]
    D[Last Backup/Sync] -.-> B
    end
    
    subgraph Downtime [Downtime Period]
    B -.-> C
    end
    
    D -- "RPO (Recovery Point Objective)" --> B
    B -- "RTO (Recovery Time Objective)" --> C
```

## The Error Budget Concept

One of the most powerful ways to use SLOs is through the creation of an "Error Budget." If your availability SLO is `99.9%`, your error budget is the remaining `0.1%`. 

`Error Budget = 100% - SLO`

This budget represents the amount of unreliability you are willing to tolerate in a given period. If your team is moving fast and deploying new features that cause small outages, you consume your error budget. If you exhaust your budget, the engineering priority shifts: you stop shipping new features and focus entirely on reliability until the budget is replenished. This creates a self-regulating mechanism between the need for architectural innovation and the need for stability.

## Implementation in SE Studio

When designing your SE Studio solution, you should apply these principles to your specific architecture. 

1.  **Identify Critical Paths:** Not every component needs the same SLO. The "Search" function might have an SLO of `95%`, while the "Donate" or "Record Patient Data" function might require `99.99%`.
2.  **Define your Metrics:** For your server, decide what counts as a "good" request. Is it just an `HTTP 200`, or does it also have to be served in under `500ms`?
3.  **Plan for Failure:** Look at your database design. If the primary node fails, what is the process for recovery? Document your target `RPO` and `RTO`. If you are using a managed service like AWS RDS, your `RPO` might be very low due to automated snapshots, but your `RTO` depends on how quickly you can trigger a restore.

### Common Challenges and Solutions

| Challenge | Description | Solution |
| :--- | :--- | :--- |
| **Measuring the Wrong Thing** | Teams often monitor "CPU Usage" as an SLI. However, users don't care about your CPU; they care if the page loads. | Focus on user-facing metrics like latency and successful completion of business logic. |
| **Unrealistic Expectations** | Stakeholders often ask for "100% uptime." | Explain the exponential cost of increasing nines. Moving from `99.9%` to `99.99%` usually requires doubling the infrastructure and complexity. |
| **Silent Failures** | If your monitoring system is down, your SLIs will look perfect even if the system is broken. | Implement "dead man's switches" or external health checks that ping your system from outside your network. |

## Summary

Service Level Objectives provide the quantitative framework for the reliability of your software. By defining Service Level Indicators (SLIs), you choose what to measure; by setting Service Level Objectives (SLOs), you define what success looks like; and by establishing `RPO` and `RTO`, you prepare for the inevitable moments when things go wrong. In the humanitarian engineering context of SE Studio, these metrics are not just technical benchmarks—they are a commitment to the users who depend on your system to function correctly and consistently.
