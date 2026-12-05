# Solution Refinement

SE Studio follows a process of generating and refining candidate solutions for real-world humanitarian or societal challenges. A candidate solution must be sufficiently detailed to meet the standards of an SE Studio project. To be considered viable, the four pillars of a quality project must be kept in mind.

1.  **Address a significant societal need**
2.  **Fill a gap**
3.  **Non-commercial viability**
4.  **Appropriate scope**



## Scaling Societal Solutions: From Ideation to Execution

Solving complex societal problems requires more than just a good idea; it requires a structured process to refine that idea and a specialized organizational model to execute it. When working with a cohort of 15–50 contributors, the challenge lies in moving from a diverse set of individual interests to a single, unified mission that can sustain a large-scale development effort. This transition is managed through an iterative "funnel" process of proposal refinement followed by a pivot into specialized technical roles.

### The Refinement Funnel
The process begins with **Distributed Ideation**. The cohort breaks into several small teams (2-3 people). Each team is tasked with identifying a real-world societal problem (such as food insecurity, connecting families, or digital literacy) and researching existing gaps in current solutions. These teams produce a formal proposal and a "pitch" that outlines the problem frame and a high-level technical intervention.

Once the initial pitches are made, the cohort undergoes iterative merging. Rather than simply voting for one winner and discarding the rest, teams with complementary ideas or shared problem spaces combine. This process repeats, with the proposals becoming more robust and detailed at each stage, until the entire cohort aligns behind a single, optimized project proposal.

![selectionProcess.png](selectionProcess.png)

### Refinement Process

The solution refinement process follows these steps:

1.  **Submit:** Each team pushes its deliverables to its assigned GitHub team repository.
2.  **Review:** Assigned peer teams provide feedback using the **Strength / Question / Next Step** format. Mentors provide coaching comments on the pull request or during small-group conferences. Faculty review the artifacts against the rubric to provide formal written guidance.
4.  **Respond and Revise:** Teams discuss the feedback, assign tasks in GitHub, and revise their artifacts during the checkpoint revision window. Faculty return a rubric with at least one concrete strength and one actionable next step; the final rubric score is based on the revised submission. Students may request a private follow-up if needed.
3.  **Pitch:** Each team pitches their solution to the class for feedback and peer review.
5.  **Select:** Faculty facilitate the decision to narrow down the proposals using published criteria and submitted evidence. While class feedback informs the decision, the final selection is not determined by a popularity vote.

### Transitioning to Specialized Execution
Once a single project is selected, the cohort must pivot from "what are we building?" to "how are we building it?" This requires reorganizing the 15–50 contributors into two distinct types of teams: **Feature Teams** and **Structural Teams**. This matrix ensures that while some people focus on the specific needs of the user, others ensure the system is stable, secure, and scalable. During the process of development, team members will shift so that knowledge, roles, and growth is maximized. 

| Team Type | Focus Areas | Examples |
| :--- | :--- | :--- |
| **Feature Teams** | User-facing functionality and domain-specific logic. | Communication (chat/notifications), Data Management (dashboards), Scheduling (calendars). |
| **Structural Teams** | Cross-cutting concerns and system integrity. | HCI (User interface consistency), Security (Auth/Encryption), DevOps (CI/CD), Quality (Testing). |

By dividing the cohort this way, the project avoids the "too many cooks in the kitchen" syndrome. Feature teams can iterate quickly on specific modules, while structural teams provide the "guardrails" that prevent the project from becoming fragmented or insecure.

```masteryls
{"id":"052c96ca-64fe-4a36-b2d6-6a00c48258d9","title":"Transitioning to Execution","type":"multiple-choice"}
After the cohort has selected a single unified proposal, what is the primary reason for dividing contributors into 'Feature' and 'Structural' teams?

- [ ] To encourage internal competition between the teams to see who can finish their tasks first.
  You might be thinking about how competition can drive speed, but in a large cohort project, the goal is integration, not competition. Dividing into these specific roles ensures that both user needs and system integrity are addressed simultaneously.
- [x] To allow for specialized focus on specific functionalities while maintaining system-wide standards like security and usability.
  Great job! You recognized that this division allows Feature teams to focus on "what" the app does, while Structural teams ensure "how" it runs is consistent, secure, and high-quality across the entire project.
- [ ] To reduce the number of people working on the project so that management is easier for the leads.
  Actually, the size of the cohort remains the same (15-50 people). The division isn't about reducing the workforce, but about organizing that workforce into specialized roles to handle the complexity of a large-scale project.
- [ ] To ensure that the original team members who proposed the idea stay together in their initial groups.
  While it might seem comfortable to stay in initial groups, the pivot to execution usually requires breaking those initial groups apart to align people's specific skills (like security or UI design) with the needs of the unified project.
```

## Working Block Focus

In order to focus the development and narrowing of the solution ideation, we utilize the disciplinary process of engagement used in software engineering. During the initial stages of ideation the teams will focus mainly on **framing** a possible problem. As teams merge and idea become more substantial the focus shifts to **researching** solutions, and then finally to **designing** the details and **validating** the assumptions.

![refinementFocus.png](refinementFocus.png)

Each iteration is called a **working block** and each block has a disciplinary focus. The cohort as a whole goes through 5 working blocks. Each block takes between two to three weeks. 

Initially, solution proposals are broad as the framing begins to emerge. However, as research, design, and validation continue, the proposals become increasingly detailed, technical, and actionable.

## Supporting Instruction

Throughout each working block, synchronized instruction is provided to deliver just-in-time support for the specific methodologies and technical requirements of that block. These instructional modules act as scaffolding, bridging the gap between theoretical software engineering principles and the practical demands of the refinement process. By aligning curriculum with project progression, teams receive the conceptual tools and industry-standard frameworks necessary to transform a broad idea into a technically viable, well-documented project ready for active development.

### Block 1: Frame
The Framing phase focuses on defining the "why" and "who" of the project. It ensures that the problem is well-understood and that there is a compelling reason to solve it within the SE Studio context.

| Activity | Description |
| :--- | :--- |
| **Problem Identification** | Clearly define the core humanitarian or societal challenge being addressed. |
| **Justification & Defensibility** | Provide evidence for why this solution is necessary and why it is viable for this program. |
| **Customer Identification** | Identify the specific populations, organizations, and stakeholders impacted by the solution. |
| **Domain Definition** | Map out the primary entities, data objects, and workflows involved in the solution. |
| **Evidence Gathering** | Collect qualitative and quantitative data to support the framing of the problem. |
| **Elevator Pitch** | Create a concise, persuasive summary of the solution to gain stakeholder buy-in. |

### Block 2: Research
The Research phase shifts the focus toward existing knowledge and technical feasibility. Teams look backward at prior attempts and forward at potential technological paths to ensure the solution is grounded in reality.

![research.png](research.png)

| Activity | Description |
| :--- | :--- |
| **Historical Appreciation** | Conduct a deep dive into the history of the specific field, industry, or social context of the problem. |
| **Previous Solutions** | Analyze existing tools or past attempts to identify gaps, failures, and opportunities for improvement. |
| **Constraint Identification** | Determine technical, legal, ethical, or social limitations that will impact the solution. |
| **Data Collection** | Find sample data sets that you can use to model, train, and validate the solution. |
| **Technology Probing** | Evaluate and test potential technical stacks, third-party APIs, or frameworks via small spikes. |
| **"Dirty Demos"** | Build quick, low-fidelity prototypes to prove core technical concepts or risky features. |

### Block 3: Design
In the Design phase, the abstract solution begins to take concrete form. This includes both the user-facing interface and the underlying technical architecture required to meet performance and security standards.

![design.png](design.png)

| Activity | Description |
| :--- | :--- |
| **Architecture Definition** | Map out the structural design of the software system, including components and interactions. |
| **Security Requirements** | Define protocols for data protection, privacy, and access control. |
| **Service Level Objectives** | Establish reliability metrics, including SLO (Objectives), RPO (Recovery Point), and RTO (Recovery Time). |
| **UX Mockups** | Create visual representations and wireframes of the user interface and experience. |
| **Tech Stack Selection** | Finalize the specific languages, frameworks, and databases to be used for development. |
| **Cost Estimation** | Predict operational expenses, hosting costs, and resource requirements. |

### Block 4: Validation
The Validation phase is the final check before fully committing to the solution. It ensures that the remaining proposed solutions are effective, ethical, and feasible, providing the cohort with the confidence needed to move into active development.

![validation.png](validation.png)

| Activity | Description |
| :--- | :--- |
| **User Feedback Sessions** | Validate the design and workflows with target populations or representative stakeholders. |
| **Risky Assumption Testing** | Identify and test the critical assumptions that must be true for the solution to succeed. |
| **Feasibility Verification** | Confirm that the proposed technology stack and architecture are realistic within project constraints. |
| **Ethical Review** | Evaluate the solution for potential bias, safety concerns, or unintended social consequences. |
| **Legal Review** | Determine the solution's standing from a legal perception, civil, and criminal viewpoint. |
| **Stakeholder Consensus** | Achieve alignment among the cohort and mentors that the solution is ready for implementation. |

### Block 5: Finalize
The Finalization phase prepares the project for active development. This involves setting up the professional environment and organizational structures required for the entire cohort to collaborate effectively.

| Activity | Description |
| :--- | :--- |
| **Architecture Solidification** | Finalize and document the system design to ensure all teams have a "north star." |
| **High-Level Documentation** | Produce the initial technical READMEs and user documentation for the project. |
| **Team Organization** | Distribute responsibilities across development sub-teams and assign leadership roles. |
| **Infrastructure Setup** | Configure version repositories, issue tracking (Project Boards), and CI/CD pipelines. |
| **Communication Protocols** | Define how the team interacts internally and establishes protocols for customer interaction. |
| **Customer recruitment** | Contact customers and negotiate commitment. |