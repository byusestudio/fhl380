# Checkpoints

![Checkpoints comic](../../comic/checkpoints.jpg)

## Sequence Checkpoints ⭐

The SE Studio Sequence is organized into three distinct sequence checkpoints designed to guide a project from conceptualization to full-scale production. These checkpoints ensure that technical and business requirements are validated at each stage, providing a structured framework for managing risk and ensuring high-quality delivery throughout the development lifecycle.

| Sequence Checkpoint | Description | Evidence |
| :--- | :--- | :--- |
| **1. Solution Definition** | Establishes the project’s technical architecture, scope, and strategic goals to ensure alignment before development begins. | Architectural diagrams, requirement specifications, and stakeholder sign-off. |
| **2. MVP Deployment** | Focuses on the launch of a Minimum Viable Product (MVP) to validate core functionality and gather user feedback in a staging environment. | Deployment logs, User Acceptance Testing (UAT) results, and functional prototype. |
| **3. Enterprise Deployment** | Scales the solution for full production use, prioritizing security, high availability, and operational monitoring. | Production environment metrics, security audit reports, and performance monitoring dashboards. |

## Working Block Checkpoints ⭐

Each of the sequence checkpoints are further subdivided into working block checkpoints to ensure continuous momentum, proactive risk mitigation, and ensures that all stakeholders remain synchronized as the project advances toward enterprise-grade deployment.

Working block checkpoints can be distinct or cyclical. They are defined by a specific time period and usually include multiple feedback points. For example, when working on the Framing working checkpoint, a period of 3 weeks is defined. After the first week a mentor reviews the deliverable artifact. After the second week a peer team reviews the deliverable artifact. At the conclusion of the third week the team presents the artifact to the entire cohort. 

## 1. Solution Definition Working Block Checkpoints

For the solution definition sequence checkpoint, there the 5 working blocks that mirror the disciplinary pattern of engagement phases related to definition and validation.


| Working block checkpoints | Description |
| :--- | :--- |
| **Frame** | Defining the user's problem, objectives, success metrics, and identifying key stakeholders. |
| **Research** | Gathering user insights, market data, and technical requirements to inform the solution. |
| **Design** | Developing prototypes, wireframes, or architectural plans based on research findings. |
| **Validation** | Testing the design against user needs and technical constraints to ensure it works as intended. |
| **Finalization** | Polishing the assets, completing documentation, and handoff for production developlment. |

### Working cycle ⭐

During each working block checkpoint, individual teams validate and enhance their proposals through the following process:

<img alt="reviewCycle.png" src="reviewCycle.png" width="400" />

1.  **Submit:** Each team pushes its deliverables to its assigned GitHub team repository.
1.  **Mentor Review:** Assigned mentor teams provide feedback using the **Strength / Question / Next Step** format. Mentors provide coaching comments on the pull request or during small-group conferences. The review uses a rubric with at least one concrete strength and one actionable next step.
1.  **Refine:** Teams discuss the feedback, assign tasks in GitHub, and revise their artifacts during the checkpoint revision window. Students may request a private follow-up if needed.
1.  **Peer Review:** Assigned peer teams provide feedback using the **Strength / Question / Next Step** format. Faculty reviews the peer review artifacts against the rubric to provide formal written guidance. The review uses a rubric with at least one concrete strength and one actionable next step.
1.  **Refine:** Teams discuss the feedback, assign tasks in GitHub, and revise their artifacts during the checkpoint revision window. Students may request a private follow-up if needed.
1.  **Pitch party:** Each team pitches their solution to the cohort for feedback and peer review.
1.  **Select:** Faculty facilitate the decision to narrow down the proposals using published criteria and submitted evidence. While cohort feedback informs the decision, the final selection is not determined by a popularity vote.

![progressPresentation.png](progressPresentation.png)


```masteryls
{"id":"8b7eef9c-a213-41b9-ae5b-f152485b1108","title":"The Purpose of Pitch Reviews","type":"multiple-choice"}
In the context of project checkpoints, what is the primary purpose of conducting peer and public pitch reviews?

- [ ] To replace the need for technical testing and prototyping by relying entirely on audience opinion to determine if a solution works.
  Great attempt at thinking about the value of the audience! However, while pitch reviews provide excellent feedback on your *concept*, they cannot replace the technical validation found in prototyping and testing. The correct purpose is to gather diverse perspectives and external validation to refine your project's value proposition and identify blind spots you might have missed.
- [ ] To assign a final performance grade and determine the ultimate success or failure of the project before it is finished.
  I appreciate your focus on accountability! However, pitch reviews during checkpoints are meant to be **formative**, meaning they are tools for growth and improvement. The primary goal isn't to issue a final grade, but rather to provide the feedback necessary to refine the value proposition and identify flaws while there is still time to fix them.
- [ ] To ensure the project details remain confidential and are only shared with competitors once the product is fully launched.
  It's good to be cautious about project details, but pitch reviews actually serve the opposite purpose. Sharing your pitch is a strategic move to gain the validation and feedback needed for success. The main goal is to use external viewpoints to refine your ideas and identify potential flaws, rather than keeping the project a secret.
- [x] To gather diverse perspectives and external validation to refine the project's value proposition and identify overlooked flaws.
  You've got it! The core goal of these reviews is to step outside of your "bubble." By presenting to peers and the public, you receive feedback that helps you see the project through different eyes, allowing you to strengthen your arguments and fix issues before the final delivery.
```

## 2. MVP Deployment Working Checkpoints

The transition from a theoretical Solution Definition to a functional Minimum Viable Product (MVP) is a critical checkpoint in the product development lifecycle. This phase is characterized by the transformation of concepts into a living system. Instead of focusing solely on high-level features, this stage prioritizes the establishment of "plumbing" — the infrastructure, automation, and operational processes that allow a team to build, deploy, and monitor software reliably.

During this checkpoint, the team allocates essential infrastructure. This typically involves provisioning a GitHub repository for version control and setting up cloud environments using providers like AWS, Vercel, or Supabase. By securing these resources early, the team ensures that the development environment mimics production as closely as possible, reducing the "it works on my machine" syndrome.


| Checkpoint | Description |
| :--- | :--- |
| **Dev Setup** | Establishing the foundational workspace, including the selection of programming languages, initialization of GitHub repositories, and configuration of issue tracking, project management, and developer tooling. |
| **Testing Practices and Infrastructure** | Defining the strategy and tools for unit, integration, and end-to-end (E2E) testing to ensure code reliability and prevent regressions during the development lifecycle. |
| **Cloud Setup** | Provisioning the hosting environment and cloud resources (e.g., servers, databases, storage) required to support the application’s production and staging needs. |
| **CI/CD** | Building Continuous Integration and Continuous Deployment pipelines to automate the building, testing, and deployment of code changes, ensuring a rapid and reliable release cycle. |
| **Skeleton App** | Creating a minimal "walking skeleton" of the application—a basic functional structure that validates that all components of the tech stack are properly connected and deployable. |
| **Observability Infrastructure** | Implementing logging, monitoring, and alerting systems to provide real-time visibility into the application’s health, performance, and error states. |
| **Iterative MVP Deployments \*** | The practice of releasing small, functional increments of the product to a live environment to reduce risk and allow for continuous technical and functional assessment. |
| **Customer Validation** | Engaging with real users to test individual feature reaction. |
| **Security/HCI/Quality Audits** | Conducting systematic reviews to identify security vulnerabilities, evaluate Human-Computer Interaction (HCI) for usability, and ensure the code meets professional quality standards. |
| **Beta Deployment** | Releasing the feature-complete MVP to a controlled, broader audience for final stress testing, performance tuning, and stabilization prior to the official launch. |
| **Customer Validation** | Engaging with real users to test the MVP’s value proposition, gathering feedback to confirm the product effectively solves the target problem. |


###  Technical and Operational Scaffolding

Before the first line of business logic is written, the operational framework must be defined. This includes establishing working schedules, communication channels (like Slack or Teams), and issue resolution protocols. A robust deployment pipeline is also non-negotiable.

The following components must be established to pass this checkpoint:

*   **CI/CD Pipelines:** Automated workflows that handle building, testing, and deploying the code every time a change is merged.
*   **Observability:** Implementing logging and monitoring tools to ensure the team can see how the application performs in real-time.
*   **Automation:** Scripting repetitive tasks to minimize human error and increase velocity.
*   **Human-Computer Interaction (HCI):** Reaching out to customers to initiate feedback loops immediately upon the deployment of the skeleton application.

###  From Skeleton to MVP

The deployment starts with a **Skeleton Application**. This is a minimal, non-functional version of the app that contains no real features but proves the deployment pipeline works from end to end. Once the skeleton is live, the team begins populating it with core MVP features. This process is supported by foundational activities such as security auditing and quality assurance (QA) to ensure that the rapid pace of development does not compromise the integrity of the system.


###  Beta Deployment

A public beta is a strategic checkpoint where a product is released to a wide, external audience before its official launch. This phase transitions the project from internal validation to real-world application, serving as the final quality assurance gate.

#### Purpose of a Public Beta
The primary objective of a public beta is to validate the product’s performance and usability at scale. Key purposes include:

*   **Scalability and Stress Testing:** Evaluating how the infrastructure handles a large volume of concurrent users and identifying potential bottlenecks that internal testing cannot replicate.
*   **Diverse Environment Testing:** Exposing the software to a wide variety of hardware configurations, operating systems, and network conditions to identify compatibility issues.
*   **Edge Case Discovery:** Leveraging a larger user base to uncover rare bugs or "edge cases" that occur outside of standard use cases.
*   **Market Validation:** Gathering qualitative feedback on user experience (UX) and feature utility to ensure the product meets the needs of its target audience.

#### Execution of a Public Beta
To execute a public beta effectively, the development team must move through several operational steps:

1.  **Establishing a Stability Baseline:** Before opening access, the product must reach a "feature-complete" state where all core functions are operational and no known critical bugs exist.
2.  **Defining Feedback Channels:** Clear mechanisms must be implemented for users to report bugs and provide suggestions. This often includes integrated feedback forms, dedicated support forums, or automated crash reporting.
3.  **Monitoring and Analytics:** Teams must deploy telemetry tools to track system performance, error rates, and user engagement metrics in real-time.
4.  **Iterative Patching:** The beta phase is not static; developers must be prepared to release frequent updates and patches based on the data and feedback collected.
5.  **Exit Criteria:** The public beta concludes once the product meets predefined success metrics, such as a specific reduction in crash frequency or a target user satisfaction score, signaling readiness for General Availability (GA).


```masteryls
{"id":"fa4372b3-e564-45d4-acee-77cb5201f6ac","title":"The Skeleton Deployment","type":"multiple-choice"}
What is the primary goal of the Skeleton deployment checkpoint after the Solution Definition is complete?

- [ ] To complete the full set of final product features before showing anything to the customer.
  You might think waiting for a finished product is best, but this is incorrect. The goal is to deploy a skeleton app early to initiate HCI (Human-Computer Interaction) processes and gather feedback as features are added incrementally.
- [x] To establish the technical infrastructure, automation, and operational processes required to deploy and monitor the future MVP deployment.
  Exactly! You have correctly identified that the skeleton is about building the "scaffolding"—infrastructure, CI/CD, and observability—so that the team can safely populate the MVP with features while maintaining quality and security.
- [ ] To focus exclusively on manual coding without worrying about cloud infrastructure or automation until the end.
  That is not the right approach. Building without automation or cloud infrastructure leads to deployment bottlenecks. This checkpoint requires that infrastructure and CI/CD are established upfront to ensure a professional delivery process.
- [ ] To write the user documentation and marketing materials for the product launch.
  While documentation is important, you are jumping ahead. This checkpoint focuses on the technical "plumbing," such as GitHub repos, cloud allocation, and the deployment of the skeleton application, rather than marketing.
```

## 3. Enterprise Deployment Working Checkpoints

The transition from a public beta to full-scale enterprise deployment marks the shift from a "feature-complete" product to a "mission-critical" solution. While the beta phase is primarily concerned with gathering user sentiment and identifying edge-case bugs, the enterprise deployment phase focuses on stability, scale, and risk mitigation. This phase ensures that the software can survive the rigors of global environments, where downtime or security breaches can have significant privacy, financial and legal consequences.

![enterpriseCheckpoints.jpg](enterpriseCheckpoints.jpg)

To successfully move from a development state to a supported enterprise product, teams must systematically clear specific checkpoints. These checkpoints are designed to transform a promising prototype into a hardened, compliant, and resilient system capable of supporting thousands of concurrent users across different regulatory landscapes.

The following table outlines the core checkpoints required to move from beta to a production-ready enterprise solution:

| Checkpoint | Objective | Key Activities |
| :--- | :--- | :--- |
| **Beta Feedback Integration** | Product Refinement | Prioritizing and implementing fixes or UI adjustments based on public beta usage data. |
| **Feature Enhancement\*** | Functionality | Iterative enhancement of existing features to ensure completeness. |
| **Security & Compliance** | Risk Mitigation | Vulnerability scanning, penetration testing, and verifying alignment with legal standards (e.g., GDPR, SOC2). |
| **Summative User Testing** | Market Reach | Testing for internationalization (i18n), WCAG accessibility standards, and user validation. |
| **Operational Performance** | Reliability | Stress testing for load, scalability, resilience, and disaster recovery procedures. |
| **Deployment Validation** | Customer Success | End-to-end testing of the installation and onboarding process from the customer's perspective. |


###  Security & Compliance Checkpoints

In any development or project lifecycle, security and compliance checkpoints serve as critical gates to identify, assess, and mitigate risks before they escalate. Integrating these reviews ensures that security is a proactive feature rather than a reactive fix.

#### 1. Risk Mitigation Strategies
Risk mitigation checkpoints involve evaluating the potential impact and likelihood of security threats. By establishing these gates early, teams can avoid "security debt" and ensure the project remains within the organization’s risk appetite.

*   **Threat Modeling:** At this checkpoint, teams analyze the architecture for potential entry points and attack vectors.
*   **Mitigation Validation:** Verifying that specific controls (e.g., encryption, multi-factor authentication) are active and correctly configured.

#### 2. Vulnerability Scanning and Penetration Testing
These checkpoints involve rigorous testing of the system's defenses through both automated and manual methods.

*   **Automated Vulnerability Scanning:** These checkpoints utilize tools to perform Static Application Security Testing (SAST) and Dynamic Application Security Testing (DAST). The goal is to identify known vulnerabilities (CVEs) in code and dependencies.
*   **Penetration Testing:** Unlike automated scans, this checkpoint involves security professionals simulating real-world attacks. This manual review identifies complex logic flaws and exploit chains that automated tools often miss.

#### 3. Verifying Alignment with Legal and Industry Standards
Compliance checkpoints ensure that the project adheres to mandatory legal frameworks and industry certifications. Failure to pass these checkpoints can result in legal penalties and loss of customer trust.

| Standard | Focus Area | Verification Requirement |
| :--- | :--- | :--- |
| **GDPR** | Data Privacy | Verify data encryption, "Right to be Forgotten" workflows, and residency requirements for EU citizens. |
| **SOC2** | Service Security | Audit the five Trust Services Criteria: Security, Availability, Processing Integrity, Confidentiality, and Privacy. |
| **HIPAA** | Healthcare Info | Ensure Protected Health Information (PHI) is handled with strict access controls and audit logging. |
| **PCI-DSS** | Payment Security | Validate that credit card data is processed and stored according to strict isolation and encryption standards. |

###  Summative User Testing

In the final stages of a project checkpoint, the focus shifts from iterative prototyping to the formal validation of the product’s interface and experience. This phase integrates Human-Computer Interaction (HCI) principles with summative user testing to ensure the solution is ready for deployment.

#### 1. HCI Verification and Accessibility
Before a product is cleared for release, it must undergo a final HCI audit. This ensures that the design adheres to established cognitive and ergonomic standards:

*   **Heuristic Evaluation:** A final review against Nielsen’s 10 Usability Heuristics to identify any lingering violations in consistency, error prevention, or user control.
*   **Accessibility Compliance (WCAG):** Ensuring the interface meets Web Content Accessibility Guidelines. This includes verifying color contrast ratios, screen reader compatibility, and keyboard-only navigation.
*   **Cognitive Load Assessment:** Analyzing the final workflow to ensure that the user’s mental effort is minimized and that the system status remains transparent at all times.

#### 2. Summative User Testing
Unlike formative testing, which occurs during development to influence design, **summative testing** is conducted at the final checkpoint to evaluate the effectiveness of the completed system.

| Metric | Description |
| :--- | :--- |
| **Task Completion Rate** | The percentage of users who successfully finish a specific workflow without intervention. |
| **Time-on-Task** | The duration required for a user to complete a core function, measured against established benchmarks. |
| **Error Frequency** | The number of unintended actions performed by the user, used to determine if the UI is intuitive. |
| **System Usability Scale (SUS)** | A standardized survey used to quantify the user's subjective perception of the product's ease of use. |

#### 3. The Feedback Loop and "Go/No-Go" Decision
The final application of user testing results in a data-driven decision process. The data collected during this checkpoint serves two primary purposes:

1.  **Validation:** Does the product meet the predefined success criteria and user requirements?
2.  **Risk Mitigation:** Are there any "show-stopper" usability issues that could lead to product failure or high support costs post-launch?

If the system meets the established HCI benchmarks and user performance targets, the project passes the checkpoint. If significant friction remains, the team must perform a final "hotfix" iteration before the product is considered "Ready for Production."


###  Opeartional Performance

Once feedback from the public beta is incorporated, the focus shifts to "hardening" the system. This involves more than just fixing bugs; it requires **failure response testing**. In this stage, engineers intentionally inject faults into the system—such as cutting off database connectivity or simulating a regional cloud outage—to observe how the system recovers. A truly enterprise-grade solution must demonstrate high resilience, ensuring that even if a component fails, the entire system does not collapse.

Furthermore, compliance is a non-negotiable gateway. Before deployment, the solution must be validated against industry-specific legal requirements. This includes ensuring data privacy controls are in place and that the software is accessible to all users, regardless of physical ability. The final step is a validation of the deployment process itself: if a customer cannot successfully install and configure the solution without heavy manual intervention from the developer, the product is not yet ready for the enterprise market.

```masteryls
{"id":"e696a4f0-17cf-4139-bff1-61a02bd31c24","title":"Identifying Enterprise Readiness","type":"multiple-choice"}
A team has completed their public beta and fixed all reported UI bugs. What is the most critical next step before they can claim the product is ready for enterprise deployment?

- [ ] Beginning the development of the next major version's feature set
  You should pause on new features for now. Before moving to a new version, you must ensure the current version is hardened for enterprise use through security, scalability, and resilience testing.
- [ ] Increasing the marketing budget to reach a wider audience
  While marketing is important, it doesn't address technical readiness. You first need to validate that the system can handle the load and meet the compliance needs of enterprise clients.
- [x] Hardening security and testing for resilience and recovery
  Correct! Enterprise customers require a solution that is secure, compliant, and capable of recovering from failures. This transition from beta to enterprise is defined by these rigorous stability checks.
- [ ] Closing the beta and asking users to wait for the final release
  Simply closing the beta doesn't guarantee the product is ready. You need to actively perform failure response testing and compliance validation to ensure the product meets enterprise standards.
```

###  Deployment Validation

Deployment validation from a Customer Success perspective shifts the focus from "does the code run" to "can the customer successfully use the product." This checkpoint ensures that the installation and onboarding processes are frictionless, documented correctly, and result in immediate value for the end user.


| Validation Focus | Success Criteria |
| :--- | :--- |
| **Installation** | The customer can complete setup using only the provided documentation. |
| **Onboarding** | Initial configuration is completed without requiring a support ticket. |
| **Value Realization** | The customer achieves their first successful outcome within the expected timeframe. |



#### 1. End-to-End Installation Testing
This involves simulating a "Day Zero" experience where a tester follows the provided documentation exactly as a customer would.

*   **Environment Parity:** Validating that the installation succeeds in various target environments (e.g., different Cloud Providers, OS versions, or hardware specifications) that mirror actual customer configurations.
*   **Documentation Accuracy:** Ensuring that every command, configuration flag, and prerequisite listed in the setup guide is accurate and up-to-date.
*   **Error Handling:** Verifying that if an installation fails (e.g., due to missing permissions or incorrect credentials), the system provides clear, actionable error messages that a customer can resolve without escalating to support.

#### 2. Onboarding Workflow Validation
Once the software is installed, the onboarding process must guide the user to their first "aha moment"—the point where they realize the product's value.

*   **Credential and Access Management:** Testing the initial login flow, password resets, and SSO integrations to ensure the customer is not locked out of their new environment.
*   **Guided Walkthroughs:** Verifying that in-app tutorials, tooltips, or configuration wizards correctly lead the user through the initial setup of core features.
*   **Default Configurations:** Ensuring that "out-of-the-box" settings are optimized for the majority of use cases, minimizing the manual effort required by the customer to get started.

#### 3. The Customer Lens (E2E Testing)
True validation requires viewing the deployment as a holistic journey rather than a series of technical tasks.

*   **Time-to-Value (TTV):** Measuring the time it takes from the start of installation to the completion of the first successful business transaction or use case.
*   **User Interface (UI) Consistency:** Checking that the deployment interface matches the branding and usability standards of the main application to maintain trust.
*   **Feedback Loops:** Confirming that telemetry or success signals are correctly sent to the Customer Success team, allowing them to proactively reach out if a customer gets stuck during the installation phase.
