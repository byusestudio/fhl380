# Constraint identification

![Constraint Identification comic](../../comic/01-15-constraint-identification.jpg)

In the previous topic, we explored the importance of building upon existing work and learning from the successes and failures of those who came before us. However, understanding what *can* be built is only half of the research phase. To build enterprise-quality software, especially for humanitarian purposes, you must also understand what you *cannot* or *should not* do. Constraint identification is the process of mapping the boundaries of your solution space. It ensures that you aren't blinded by technical possibilities while ignoring the legal, ethical, and social realities that will inevitably define your project's success or failure in the real world.

Remember that our goal is to "fail fast." If a project is destined to be shut down by a regulatory body or rejected by its intended users, it is much better to discover that during the research phase than after spending six months and a significant budget on development.


```mermaid
%%{init: { 'theme': 'neutral', 'themeVariables': { 'mainBkg': '#ffffff', 'lineColor': '#000000', 'primaryTextColor': '#000000', 'actorBorder': '#000000', 'participantBorder': '#000000', 'noteBorderColor': '#000000' } }}%%
flowchart TD
    Start[Problem Statement] --> Tech[Technical Constraints]
    Start --> Legal[Legal/Regulatory Constraints]
    Start --> Ethic[Ethical/Moral Constraints]
    Start --> Soc[Social/Cultural Constraints]
    
    Tech --> Sol[Solution Space]
    Legal --> Sol
    Ethic --> Sol
    Soc --> Sol
    
    Sol --> Success{Feasible?}
    Success -- Yes --> Prototype[Build/Test]
    Success -- No --> Pivot[Pivot or Fail Fast]
```


## The Danger of Technical Myopia

Engineers often suffer from technical myopia: the tendency to view every problem exclusively through the lens of code, architecture, and algorithms. When you focus solely on the "how" of the technology, you risk being blindsided when you move into production.

Consider the case of Facebook’s Free Basics initiative in India. At its inception, the project was viewed primarily as a technical and logistical challenge: how to deliver a "lite" version of the internet to users with limited connectivity and no data plans. Technically, the platform was a success. However, the project was blindsided by a massive social and regulatory backlash. Critics argued that the "walled garden" approach violated net neutrality principles and represented a form of "digital colonialism." Because the team failed to prioritize these social and legal constraints during the design phase, the project was ultimately banned by the national telecom regulator after a bitter public battle.

If you identify these constraints early, you can design your solution to navigate them, rather than hitting them like a brick wall once you launch.

## Categories of Constraints

To perform a comprehensive search for constraints, it is helpful to categorize them into four primary areas: Technical, Legal, Ethical, and Social.

### Technical Constraints
While software engineers are most comfortable here, these constraints go beyond which language or framework to use. Technical constraints include the environment in which the software must survive. For humanitarian projects, this might include:
*   **Connectivity:** Will the software function in "offline-first" environments where internet access is intermittent?
*   **Hardware:** Does the target population have access to high-end smartphones, or are they using decade-old devices with limited memory and `O(n)` processing constraints?
*   **Interoperability:** Does the solution need to integrate with ancient legacy systems used by local governments?

![operatingConstraints.jpg](operatingConstraints.jpg)

### Legal Constraints
Legal constraints are non-negotiable boundaries set by governments and international bodies. A common example is the General Data Protection Regulation (GDPR). If your target market includes any users within the European Union, you must design your data architecture to support the "right to be forgotten" and strict data portability.
*   **Data Sovereignty:** Some nations require that any data collected on their citizens stay physically located on servers within their borders.
*   **Accessibility:** In many jurisdictions, software used for public services must meet strict accessibility standards (like WCAG 2.1) to ensure it is usable by people with disabilities.



### Ethical Constraints
Just because something is legal and technically possible does not mean it is right. In a humanitarian context, the ethical stakes are high.
*   **Algorithmic Bias:** If you are using machine learning to allocate resources, you must ensure your model doesn't unintentionally discriminate against marginalized sub-populations.
*   **Privacy vs. Utility:** You may face constraints on how much data you can collect. While more data might lead to a better `H(m)` (entropy) calculation for your predictive models, the ethical risk of storing sensitive health or location data might outweigh the technical benefit.

### Social and Cultural Constraints
Software is never deployed into a vacuum; it is deployed into a human culture.
*   **Literacy and Language:** Is the solution designed for users who may have low digital literacy or who speak a dialect not supported by standard libraries?
*   **Trust and Adoption:** In many communities, there is a deep-seated distrust of outside technology. If your solution requires users to input sensitive information, the social constraint of "trust" becomes a functional requirement for your UI/UX design.

### Historical and Contextual Constraints
Many constraints are consequences of a community's history rather than isolated technical problems. Government structure, colonial or economic path dependencies, conflict, disaster, religious norms, and systemic exclusion can shape infrastructure, privacy expectations, trust, resource availability, and institutional stability. A community that has experienced surveillance may reject identity collection even when it is technically simple. A region that has never had reliable landline infrastructure may require a mobile-first design rather than a desktop-first one.

Use context to explain a constraint, but verify that explanation with stakeholders rather than assuming an outside perspective is complete. Research should remain constraint-focused: ask whether the historical factor changes an architecture, interface, data practice, or adoption requirement. Use oral histories, local historians, community leaders, and proxy reports when written records or census data are unavailable.

![socialDisruption.jpg](socialDisruption.jpg)

## Strategies for Identification and Mitigation

Identifying constraints is an active research task, not a passive one. You cannot find these constraints by looking at your code; you find them by looking at the world.

**1. Stakeholder Interviews**
Talk to more than just the end-users. Talk to the legal experts, the community leaders, and the IT administrators of the organizations you are trying to help. Ask questions like, "What is the biggest reason a project like this would be shut down by the government?" or "What fears do people here have about sharing their information?"

**2. PESTLE Analysis**
Standardize your research by performing a PESTLE analysis (Political, Economic, Social, Technological, Legal, and Environmental). This framework ensures that you don't miss a category simply because it wasn't on your radar.

**3. The "Pre-Mortem"**
Gather your team and imagine that it is one year in the future and the project has completely failed. Now, work backward to determine what killed it. Was it a change in data privacy laws? Was it a lack of adoption due to a complicated interface? This exercise helps surface hidden constraints that the team might be subconsciously avoiding.


```masteryls
{"id":"306b3a0e-28c8-47ea-89e9-408c4edeb499", "title":"Identifying constraints", "type":"essay" }
You are designing a solution for an social-economic environment that your team does not have experience with. What do you do?
```


## Addressing Constraints Properly

Once a constraint is identified, you have three primary ways to handle it:
*   **Design Around It:** If GDPR is a constraint, design your system to store no personally identifiable information (PII) at all. By making the data anonymous at the point of ingestion, the legal constraint no longer impacts your architecture.
*   **Budget for It:** If the constraint is social (e.g., lack of trust), you must allocate time and resources for community outreach and education, rather than just coding.
*   **Challenge It (Carefully):** Sometimes constraints are perceived rather than real. If a technical constraint like `bandwidth < 1Mbps` is cited, verify it with data. If it's true, it’s a hard constraint. If it’s a misconception, you’ve just expanded your solution space.

## Common Challenges

| Challenge | Potential Solution |
| :--- | :--- |
| **Hidden Constraints** | Use a "Pre-Mortem" exercise to imagine failure modes. |
| **Conflicting Constraints** | A legal requirement for data logging may conflict with an ethical requirement for privacy. These must be escalated to project stakeholders for a prioritized "trade-off" decision. |
| **Scope Creep** | Don't confuse "constraints" with "features." A constraint is a boundary; a feature is a destination. Focus on the boundaries first. |
| **Over-Engineering** | Do not build a complex solution for a constraint that might not exist. Always validate the existence of a constraint before designing for it. |

## Summary

Constraint identification is the act of defining the "fence" around your project. By identifying technical, legal, ethical, social, and historically grounded limitations early, you ensure that the solution you build is not only technically sound but also viable in the real world. Remember that in the research phase, finding a "deal-breaking" constraint is a success, not a failure. It allows you to pivot your strategy or move on to a more viable problem before significant resources are wasted.