# Customer identification

Once you have identified a justifiable and defensible problem to solve within the SE Studio, your next imperative is to determine exactly who you are solving it for. In the context of humanitarian software engineering, the "customer" is rarely a monolithic entity. It is a complex ecosystem of populations, organizations, and stakeholders. Failing to precisely identify these groups leads to "feature creep," wasted resources, and software that—while technically functional—fails to achieve its intended social impact.

Customer identification is the process of narrowing your focus from the broad population to the specific individuals whose lives will be fundamentally altered by your solution. This stage of the Frame module ensures that your engineering efforts are anchored in human reality rather than abstract assumptions.

### Moving Beyond the General Public

A common mistake in early-stage software design is over-generalizing the user base. If you are building a platform to coordinate food distribution, your customer is not "hungry people." That definition is too broad to inform technical requirements. "Hungry people" include urban homeless populations, rural families during a drought, and refugees in a transit camp. Each of these groups has vastly different access to hardware, internet stability, and literacy levels.

To avoid the trap of tangential users, you must apply the principles of segmentation. You are looking for the "Primary Customer"—the person who experiences the problem most acutely and whose adoption of your software is critical to success. By focusing on a specific niche, you can design features that solve 100% of the problem for a few, rather than 10% of the problem for everyone.

### Principles of Customer Profiling

Drawing on the principles found in professional profiling guides, such as those produced by Attest, we can categorize our understanding of the customer into four distinct layers. In a humanitarian software context, these layers help us move from "who they are" to "how they interact with technology."

*   **Demographics and Environment:** This includes age, location, and language, but also critical environmental factors like `bandwidth_availability` or `power_stability`. For a humanitarian project, knowing that a user resides in a region with `90%` mobile penetration but `20%` smartphone ownership changes your entire architectural approach.
*   **Psychographics:** This explores motivations, fears, and values. Why would a volunteer use your app instead of a paper ledger? Perhaps they value transparency or are motivated by the desire to see the aggregate impact of their community's work.
*   **Behaviors:** Look at existing workflows. How do they currently solve the problem? If they use a specific messaging app for coordination, your solution might need to integrate with that behavior rather than trying to replace it.
*   **Needs and Pain Points:** This is the core of the profile. You must identify the specific friction point. For example, "I spend four hours a week manually tallying supply requests" is a concrete pain point that software can solve.

### The Stakeholder Ecosystem

In software engineering for a humanitarian purpose, the person using the software (the user) is often different from the person who authorizes its use (the customer/decision-maker). We must map the entire stakeholder ecosystem to ensure the software survives deployment.

```mermaid
%%{init: { 'theme': 'neutral', 'themeVariables': { 'mainBkg': '#ffffff', 'lineColor': '#000000', 'primaryTextColor': '#000000', 'actorBorder': '#000000', 'participantBorder': '#000000', 'noteBorderColor': '#000000' } }}%%
flowchart TD
    A[The Problem] --> B{Stakeholder Mapping}
    B --> C[Direct Users]
    B --> D[Beneficiaries]
    B --> E[Decision Makers]
    C --> C1[Field Workers]
    C --> C2[Data Entry Clerks]
    D --> D1[Local Community Members]
    E --> E1[NGO Directors]
    E --> E2[Government Regulators]
    style A fill:#f9f,stroke:#333,stroke-width:2px
```

In this model, the `Direct Users` provide the input and interact with the UI, while the `Beneficiaries` are the people whose lives improve because the system exists. For example, in a medical records system, the doctor is the user, but the patient is the beneficiary. If the software is too difficult for the doctor to use, the beneficiary never receives the improved care.

### Creating Customer Personas

A persona is a research-based, fictionalized representation of your target customer. It transforms data points into a "human" that the development team can empathize with. A well-constructed persona helps the engineering team ask: "Would Sister Maria understand what this 'Sync' button does?"

A effective persona for the SE Studio should include:
*   **A Name and Photo:** To make them feel real to the team.
*   **Role and Context:** "Community Health Volunteer in rural Bolivia."
*   **Technical Literacy:** On a scale of `1` to `10`, where do they sit? Do they use apps daily, or is a smartphone a new tool for them?
*   **The "Moment of Frustration":** A short narrative describing the exact point in their day where the problem you are solving makes their life difficult.
*   **Goals:** What does "success" look like for them?

### Practical Example: Water Well Maintenance

Imagine you are designing a system to report broken water wells in sub-Saharan Africa. 

**The Generalization:** "People who need water."
**The Refined Customer:** "Local village water committee heads."

**The Persona: Samuel**
Samuel is a 50-year-old farmer in a village three hours from the nearest city. He owns a basic Android smartphone but has a limited data plan (`< 500MB` per month). His goal is to ensure the village well is fixed within 48 hours when it breaks. His pain point is that he currently has to call an NGO office, but the line is often busy, and he has no way to track if the repair crew is actually coming.

By identifying Samuel specifically, the engineering team realizes they cannot build a heavy, data-hungry web app. They must prioritize offline-first functionality and perhaps an SMS-based notification system for status updates.

### Challenges and Solutions

**The Assumption Gap:** Developers often project their own technological comfort onto the customer. 
*   **Solution:** Conduct "Proxy Interviews" if you cannot reach the end-user directly. Talk to NGO workers who have spent years in the field with those users.

**Focusing on the Wrong Stakeholder:** Teams often build what the "Director" asks for (high-level dashboards) while ignoring what the "Field Worker" needs (easy data entry).
*   **Solution:** Apply the `80/20` rule. Ensure that `80%` of your development effort eases the burden of the person entering the data. If the data entry is hard, your dashboards will be empty and useless.

**Scope Creep from Tangential Users:** Trying to satisfy the needs of secondary stakeholders too early.
*   **Solution:** Define a "Primary Persona." If a proposed feature doesn't directly help the Primary Persona solve the core problem, move it to the "Post-V1" backlog.

### Summary

Identifying the customer is an exercise in empathy and exclusion. You must exclude the "general public" to focus on the specific individuals—like Samuel the farmer or a local health volunteer—who will actually use your software. By utilizing segmentation, mapping the stakeholder ecosystem, and developing detailed personas, you ensure that your software is designed for the constraints and realities of the humanitarian field. This focus prevents you from building "ivory tower" software and moves you toward creating tools that truly empower those on the front lines of social change.

For further reading on how to structure these profiles, students are encouraged to review the **Attest Customer Profiling Guide**, which provides a framework for categorizing user motivations and behaviors.