# Evidence Gathering

![Evidence Gathering comic](../../comic/01-11-evidence-gathering.jpg)

In the context of the Software Engineering Studio, building enterprise-quality software for humanitarian purposes requires more than technical proficiency; it requires a deep understanding of the problem space. Evidence gathering is the rigorous process of collecting qualitative and quantitative data to validate your assumptions about the problem, the people it affects (customers/users), and the viability of your proposed solution. Without a solid foundation of evidence, even the most elegantly written code may fail to address the actual needs of the community it serves.

![evidenceGathering-1.jpg](evidenceGathering-1.jpg)

Gathering evidence transforms a "hunch" into a "justified frame." This process moves the project from the realm of personal opinion into a space of defensibility, where every design decision can be traced back to a specific data point or stakeholder insight. In humanitarian work, where resources are often scarce and the stakes for the end-user are high, this phase is critical to ensure that the software produced is both ethical and impactful.

## Qualitative and Quantitative Data

Effective evidence gathering relies on two distinct but complementary types of data. 

**Qualitative data** focuses on the "why" and the "how." it provides rich, descriptive insights into user experiences, motivations, and pain points. In the Frame module, qualitative data is often gathered through semi-structured interviews, focus groups, and direct observation of current workflows. For example, if you are building a system for a rural health clinic, qualitative data might include a nurse's description of the frustration they feel when a paper-based filing system leads to lost patient records.

**Quantitative data** focuses on the "what" and the "how many." It provides numerical evidence that can be analyzed statistically to show the scale and frequency of a problem. This might include the number of records lost per month, the average time taken to process a patient, or survey results where n = 50 users rate a current process on a scale of 1 to 10. Quantitative data provides the "weight" behind your argument, allowing you to say that a problem is not just anecdotal but systemic.


```masteryls
{"id":"8529b18e-58c8-4752-908d-b28e9844ee04", "title":"Types of data", "type":"teaching" }
I don't understand the difference between quantitative and qualitative data
```


## Methods for Gathering Evidence

There are several primary methods used to collect evidence in a software engineering context. Selecting the right method depends on your current goals within the problem framing process.

### Stakeholder Interviews

Interviews are the gold standard for qualitative evidence. When engaging with humanitarian partners, it is essential to interview a diverse range of stakeholders, including the "decision-makers" (those who fund or oversee the project) and the "end-users" (those who will interact with the software daily). 
*   **Best Practice:** Use open-ended questions that encourage storytelling. Instead of asking "Is the current system slow?", ask "Can you describe a time when the current system prevented you from completing your work?"

### Surveys and Questionnaires

Surveys allow you to reach a broader audience quickly. They are excellent for gathering quantitative data to support the findings of your interviews. If three interviewees mention that data entry is a bottleneck, a survey can help you determine if 85% of the total staff feels the same way.
*   **Best Practice:** Keep surveys short and focused. Ensure that Likert scales (e.g., 1-5) are clearly defined to minimize ambiguity in the results.

### Artifact Analysis and Observation

Often, evidence exists in the tools people already use. Analyzing existing spreadsheets, paper forms, or legacy software provides a baseline for what your solution needs to accomplish. Direct observation (sometimes called "shadowing") involves watching a user perform their tasks in their natural environment. This often reveals "workarounds" that users might not even think to mention in an interview because they have become second nature.

### Secondary Research

Not all evidence must be gathered firsthand. Existing literature, government reports, and case studies of similar humanitarian interventions provide a macro-level view of the problem. For instance, if you are tackling food insecurity, searching for **UN Food and Agriculture Organization** reports can provide context on the scale of the issue in your target region.

### Historical and Cultural Context

Contextual evidence should explain why the present problem has persisted without turning history into a stereotype or a single inevitable cause. Use multiple sources: local historians, community leaders, oral histories, institutional records, ethnographic studies, reports written from the region's perspective, and proxy data such as satellite imagery or historical service usage.

In a "data desert," where reliable census or longitudinal records do not exist, triangulate available sources and clearly state their limitations. For example, a currency collapse or conflict may help explain why users distrust centralized systems, but it does not prove a specific technical requirement. Use the evidence to generate testable assumptions, then verify those assumptions with direct stakeholders or clearly identified proxies.

## Organizing and Correlating Evidence

Once data is collected, it must be organized so that it can be synthesized into a coherent frame. Raw data is noisy; organized evidence is actionable.

### Coding and Tagging Qualitative Data

When you have hours of interview transcripts, you need a way to find patterns. "Coding" involves labeling segments of text with keywords. For example, every time a user mentions "security" or "privacy," you tag that quote. Over time, you might find that _security_ is the most frequently mentioned concern, signaling it as a high priority for your solution's justification.

### Triangulation and Correlation

Correlation in evidence gathering is the process of looking for "triangulation", where multiple data sources point to the same conclusion. 

![evidenceGathering.jpg](evidenceGathering.jpg)


If your interviews suggest users find the interface confusing, and your quantitative analytics show a high "drop-off" rate on a specific form (e.g., `45%` of users quit halfway through), and your observations show users frequently asking for help on that same form, you have a strongly correlated piece of evidence that the UI is a critical problem.

## Practical Example: Literacy Tracking Software

Imagine you are building a tool to help humanitarian workers track literacy progress in refugee camps.

1.  **Qualitative Evidence:** You interview three field workers who explain that they often lose track of student progress because they move between camps and don't always have the same paper folder.
2.  **Quantitative Evidence:** You survey 25 field workers and find that 72% report losing at least one student's progress report per month.
3.  **Correlation:** The qualitative stories explain the "chaos" of the environment, while the quantitative data proves it is a recurring issue for nearly three-quarters of the staff.
4.  **Justification:** You can now frame the problem: "The current paper-based tracking system results in a 72% failure rate in data continuity, preventing long-term literacy gains for refugee students."

## Common Challenges and Solutions

**Challenge: Confirmation Bias.**
It is tempting to look for evidence that supports your favorite solution rather than evidence that truly defines the problem.
>   **Solution:** Actively seek "disconfirming evidence." Ask stakeholders, "What is a reason why this software might fail?" or "What parts of the current process actually work well and shouldn't be changed?"

**Challenge: Access to End-Users.**
In humanitarian projects, end-users may be in different time zones or have limited internet access.
>   **Solution:** Rely on "proxies" (people who work closely with the end-users) if necessary, but prioritize at least one or two direct interactions to ensure your data isn't filtered through too many layers.

**Challenge: Small Sample Sizes.**
In niche humanitarian fields, you might only have `n < 10` potential users to talk to.
>   **Solution:** Focus heavily on deep qualitative insights. While the data might not be statistically significant in a global sense, it is highly significant for the specific "customer" you are serving.

## Summary

Evidence gathering is the bridge between a vague humanitarian goal and a concrete software engineering project. By utilizing both qualitative and quantitative methods, organizing data through coding, and correlating insights via triangulation, you create a robust foundation for your project. This evidence doesn't just support your solution; it defines the problem and identifies the customer with a level of clarity that ensures the software you build in the SE Studio will provide real, defensible value to the world.


### External Resources

To deepen your understanding of evidence-based software design, consider exploring these resources:
*   *The Mom Test* by Rob Fitzpatrick: A guide on how to talk to customers and gather evidence when everyone is lying to you (usually out of politeness).
*   *Contextual Design* by Hugh Beyer and Karen Holtzblatt: A technical approach to gathering evidence through immersion in the user's environment.
