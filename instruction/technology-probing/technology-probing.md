# Technology probing

Having mapped your constraints and collected the data necessary to fuel your application, you now face a critical fork in the road: which tools will you use to bridge the gap between your requirements and a functional reality? Technology probing is the systematic process of evaluating and testing potential technical stacks, third-party APIs, frameworks, or even specific algorithms through small, focused experiments known as "spikes."

In the context of the Software Engineering Studio, technology probing serves as a bridge between theoretical research and production development. It is the moment where we stop assuming a library works as advertised and start proving it. By building narrow, deep implementations—spikes—we reduce technical uncertainty and ensure that the "enterprise quality" software we build for humanitarian purposes is built on a foundation of verified capabilities rather than optimistic marketing claims.

### The Purpose of the Spike

A "spike" is a time-boxed technical investigation intended to answer a specific question or resolve a single uncertainty. Unlike feature development, the goal of a spike is not to write clean, maintainable code; the goal is to gain knowledge. Often, the code written during a technology probe is discarded once the lesson is learned. 

By probing, we aim to:
*   **Validate Assumptions:** Does the API actually return the data format we identified in the Data Collection phase?
*   **Identify Friction:** How difficult is the integration? If it takes three days just to configure the environment, the tool might be too rigid for our needs.
*   **Stress Test Performance:** Does the algorithm maintain an acceptable `O(n log n)` complexity when running against our actual sample datasets?
*   **Uncover Hidden Costs:** Are there "invisible" requirements, such as a specific operating system version or a paid tier, that weren't immediately obvious?

### Evaluating External Technology

When discovering potential technologies from previous solutions or new research, we must evaluate them through a lens of sustainability and humanitarian viability. Because many of our projects must survive long after the initial development team moves on, our criteria for "quality" must be rigorous.

#### Support and Longevity
In the humanitarian sector, software often needs to run for years with minimal maintenance. When probing a library or framework, examine its support base. Is the GitHub repository active? Are issues being resolved? If we use an obscure third-party API and it goes offline, our solution fails. We must ask: *Will this be supported in five years?* If the answer is "probably not," we must reconsider the risk.

#### Rigidity and Extensibility
Rigidity refers to how difficult it is to change a system. During your probe, try to push the technology slightly outside its intended use case. If the framework breaks or requires significant "hacks" to accommodate a unique humanitarian constraint—such as a specific language requirement or an offline-first workflow—it may be too rigid.

#### Security and Compliance
Building on the "Constraint Identification" phase, your probe must verify that the technology handles data securely. For example, if you are probing a cloud-based OCR (Optical Character Recognition) tool for medical records, you must verify that the data is encrypted in transit and at rest, and that the provider complies with relevant regulations like GDPR or HIPAA.

#### The True Cost of "Free"
We aim to use inexpensive technology, but "free" software often carries a high "ownership cost." If we adopt an open-source library that is poorly documented, the cost to our team is the time spent debugging it. If we choose to take ownership of a fork because the original project is abandoned, we are committing to maintaining that code indefinitely. We must calculate the cost to reimplement the functionality ourselves versus the cost of maintaining someone else's work.

### Probing Algorithms and Patterns

Technology probing is not limited to external libraries; it also covers the logic we intend to implement ourselves. If our solution requires a custom synchronization algorithm for intermittent connectivity, we should probe that logic before building the UI.

For example, if you are developing a way to deduplicate patient records in a disaster relief database, you might probe a specific fuzzy-matching algorithm. You would test it against the `m_1` and `m_2` samples from your data collection to see if it yields a high enough confidence score without consuming excessive CPU cycles. Testing the performance—ensuring it doesn't degrade to `O(n^2)` as the dataset grows—is a vital part of the probe.

```mermaid
%%{init: { 'theme': 'neutral', 'themeVariables': { 'mainBkg': '#ffffff', 'lineColor': '#000000', 'primaryTextColor': '#000000', 'actorBorder': '#000000', 'participantBorder': '#000000', 'noteBorderColor': '#000000' } }}%%
flowchart TD
    A[Identify Technical Uncertainty] --> B[Define Spike Goal]
    B --> C[Set Time-Box: e.g., 4-8 Hours]
    C --> D[Build Minimum Functional Probe]
    D --> E{Does it meet criteria?}
    E -- No --> F[Reject or Pivot]
    E -- Yes --> G[Document Results in Research Log]
    F --> A
    G --> H[Incorporate into Solution Design]
```

### The Build vs. Buy Decision

The ultimate output of a technology probe is a recommendation: do we adopt this existing technology, or do we build our own?

*   **Adopt:** Use when the technology is mature, well-supported, secure, and fits our constraints. This is our preferred path to maximize efficiency.
*   **Build:** Use when existing solutions are too expensive, too rigid, or create "black box" dependencies that we cannot trust or maintain. 

When you decide to adopt, your probe should have already answered what it would cost to reimplement it. This "reimplementation cost" serves as a benchmark for risk management. If the third-party service triples its price or changes its license, we need to know exactly how much effort it will take to swap it out for a custom-built alternative.

### Common Challenges and Solutions

**Challenge: Scope Creep in Spikes.**
Students often start a probe and end up trying to build the entire feature. This wastes time and blurs the line between research and development.
*   *Solution:* Set a strict time-limit (e.g., "I will spend exactly four hours seeing if I can get this API to return a single valid JSON response"). If you can't get it working in that time, that is a finding in itself.

**Challenge: The "Happy Path" Fallacy.**
It is easy to make a technology work under perfect conditions. However, humanitarian software often operates under stress (low bandwidth, older hardware).
*   *Solution:* Purposefully break the environment during your probe. Use a network throttler to simulate poor connectivity or feed the probe malformed data from your collection to see how the framework handles errors.

**Challenge: Neglecting Documentation.**
Because spike code is often "throwaway," teams sometimes forget to record what they learned, leading to the same questions being asked three weeks later.
*   *Solution:* Every probe must result in a "So What" summary in the research log. Even if the probe failed, documenting *why* it failed is "negative knowledge" that is just as valuable as a success.

### Summary

Technology probing transforms our research from "what exists" to "what works for us." By using time-boxed spikes to evaluate support, rigidity, security, and cost, we ensure that our technical choices are grounded in empirical evidence. Whether we are testing a complex third-party API or a simple sorting algorithm, the goal remains the same: to fail fast, learn quickly, and build our humanitarian interventions on a foundation of sustainable, verified technology. This rigorous evaluation ensures that when we finally move to the design and deployment phases, we do so with a clear understanding of the tools in our hands.