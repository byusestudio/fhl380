# Introduction to framing

In the world of software engineering, there is a powerful temptation to begin every project by discussing technologies. We want to talk about which language to use, which database is most scalable, or which cloud provider offers the best credits. However, in the context of the SE Studio, where we build software for humanitarian purposes, the most critical activity happens before a single line of code is written or an architecture is debated. This activity is framing.

Framing is the process of defining the boundaries, the perspective, and the underlying "truth" of the problem you intend to solve. It is the act of drawing a mental map of the territory you are about to enter. Without a clear frame, a team is likely to build a "perfect" solution for a problem that does not exist or a solution that the intended users cannot actually use.

![framing.jpg](framing.jpg)

## Framing topics

To move from the abstract concept of framing to a concrete, actionable project foundation, we will work through several key activities designed to anchor our focus on the user’s reality before exploring any technical implementation.

| Activity | Description |
| :--- | :--- |
| **Problem Identification** | Clearly define the core humanitarian or societal challenge being addressed. |
| **Justification & Defensibility** | Provide evidence for why this solution is necessary and why it is viable for this program. |
| **Customer Identification** | Identify the specific populations, organizations, and stakeholders impacted by the solution. |
| **Domain Definition** | Map out the primary entities, data objects, and workflows involved in the solution. |
| **Evidence Gathering** | Collect qualitative and quantitative data to support the framing of the problem. |
| **Elevator Pitch** | Create a concise, persuasive summary of the solution to gain stakeholder buy-in. |

## Defining the Problem Space

To frame a problem is to describe the gap between the current state of the world and a desired future state. In a humanitarian context, this gap often involves significant human stakes. Framing requires us to resist the urge to see the world through the lens of a "solution space" (the tools we use) and instead immerse ourselves in the "problem space" (the reality of the user).

When we frame a problem, we are not just identifying it; we are giving it a specific shape. This shape dictates what is "in scope" and what is "out of scope." If you frame a problem too broadly, your team will be overwhelmed by complexity. If you frame it too narrowly, you may solve a symptom while leaving the actual disease untreated.


```masteryls
{"id":"70e66e79-2ff0-44bd-b9ee-2aff048fb8ed","title":"The Art of Framing Problems","type":"multiple-choice"}
A team is tasked with improving a grocery delivery app's high cart-abandonment rate. Before writing any code or designing new features, they must frame the problem. Which of the following statements represents the most effective way to frame this problem to ensure it is actionable and user-centric?

- [ ] "We need to optimize our PostgreSQL database queries to ensure the checkout page loads in under 200 milliseconds."
  It is great to see you focusing on performance! However, this statement jumps straight to a **technical solution** rather than framing the problem. When we frame a problem, we must describe the challenge from the **user's perspective** first. By focusing on database queries now, you risk ignoring the actual reasons why users are leaving, such as high delivery fees or a confusing interface. The correct approach is to define the user's obstacle before deciding on the technical fix.
- [x] "Users are struggling to complete their orders because they find the transition from the cart to the final payment screen confusing and non-intuitive."
  Excellent work! This is the correct choice because it frames the problem from the **user's perspective** and provides a clear **shape** to the project. It defines the "scope" by focusing specifically on the transition to the payment screen. This allows your team to investigate the "disease" (the confusing interface) rather than just a symptom, and it provides enough focus to prevent the team from becoming overwhelmed by the entire app's complexity.
- [ ] "Our goal is to revolutionize the entire digital retail landscape to ensure maximum profitability and global market dominance."
  I appreciate your ambition! While high-level goals are important for a company, this frame is **too broad**. As the subject material suggests, framing a problem too broadly causes a team to be overwhelmed by complexity. This statement doesn't help the team understand what is "in scope" for the specific issue of cart abandonment, making it nearly impossible to choose a starting point for development. You should aim for a frame that describes a specific user struggle.
- [ ] "The 'Complete Purchase' button is the wrong shade of blue and needs to be changed to hex code #0056b3 to increase visibility."
  You have a good eye for detail! However, this frame is **too narrow**. By focusing only on a button's color, you are attempting to solve a potential symptom while leaving the "actual disease" untreated. If the user is abandoning the cart because of hidden fees or a lack of guest checkout, changing a button color won't solve the core problem. Effective framing identifies the user's broader hurdle before narrowing down to a specific design choice.
```


## User Perspective vs. Technical Perspective

The core requirement of effective framing is shifting the perspective from the developer to the user. Technical perspectives focus on implementation details, while user perspectives focus on needs, constraints, and outcomes.

Consider the difference in these two ways of describing a project:

*   **Technical Frame:** "We need to build a distributed NoSQL database system with a mobile front-end that supports offline synchronization using service-workers."
*   **User Frame:** "A field nurse in a remote region needs to record patient data during power outages and ensure that the information eventually reaches the central hospital to trigger a resupply of essential medicines."

The technical frame is prescriptive; it decides the solution before fully understanding the need. The user frame is descriptive; it defines the success criteria based on human impact. By focusing on the nurse’s need, the team remains open to the most effective solution, which might not even involve a NoSQL database once the constraints of the local infrastructure are fully understood.

![framingProcess.jpg](framingProcess.jpg)

## Why Framing Must Be Done First

Framing is the foundation upon which all other activities in the SE Studio are built. There are three primary reasons why this must be the first step:

### Avoiding "Solutioneering"
Solutioneering is the habit of falling in love with a specific technology or feature and then hunting for a problem to justify it. When you frame first, you ensure that the problem drives the technology, not the other way around. In humanitarian work, resources are scarce. Building the wrong thing is not just a technical failure; it is an ethical one, as it wastes time and capital that could have saved lives or improved conditions.

### Establishing Success Metrics
You cannot measure progress if you haven't defined what "better" looks like. A well-framed problem includes a clear understanding of the user's current pain points. If the frame is "the manual reporting process takes four days and results in a `20%` error rate," then the success of the software is easily measured by the reduction of those two variables.

### Aligning the Team
In a multi-semester program like SE Studio, team members will change, and project scopes will evolve. A strong initial frame acts as a "North Star." It provides a shared language for the team, ensuring that the developers, stakeholders, and humanitarian partners are all talking about the same reality.

## The Humanitarian Context

In humanitarian software engineering, the cost of a poor frame is high. Our users are often in high-stress environments with limited digital literacy, poor connectivity, or limited physical resources.

If we frame our problem as "digitizing records," we might fail. If we frame it as "reducing the cognitive load on a volunteer during a disaster response," we are forced to consider the environment, the UI/UX simplicity, and the reliability of the system. Framing allows us to account for the human dignity of the people we are serving.

## Common Challenges in Framing

Framing is deceptively difficult. It requires a level of empathy and patience that many engineers find frustrating.

**Challenge: The Technical Bias:** Engineers often feel that they aren't "working" unless they are coding. This leads to rushing the framing process.
> **Solution:** Treat framing as a formal engineering requirement, much like a schema design or a security audit.

**Challenge: Vague Scoping:** Frames that are too generic (e.g., "Helping people in poverty") are useless. 
> **Solution:** Use specific customer identification and domain definition to narrow the scope until the problem is actionable.

**Challenge: Confusing Symptoms with Problems:** A user saying "the website is slow" is a symptom. The problem might be that "the slow load times prevent farmers from checking crop prices before the market closes." 
> **Solution:** Use the "Five Whys" technique to dig beneath the surface of technical complaints.

## Summary

Framing is the intentional act of defining a problem through the eyes of the user before committing to a technical path. It shifts the focus from **How do we build this?** to **What needs to change in the user's world?** By framing early and accurately, we avoid the waste of solutioneering, align our team's efforts, and ensure that our software provides genuine humanitarian value. In the following topics—Problem Identification, Customer Identification, and Evidence Gathering—we will explore the specific tools used to construct these frames, ensuring our software engineering efforts are both defensible and impactful.