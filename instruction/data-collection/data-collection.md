# Data collection

In the context of the SE Studio program, data is the lifeblood of every application you will build. Whether you are developing a tool for tracking medical supplies in rural clinics or a platform for coordinating disaster relief, the efficacy of your software depends entirely on the quality, structure, and flow of information. Data collection is not merely the act of gathering files; it is a systematic process of identifying where data originates, how it is transformed, and where it must eventually reside to serve a humanitarian purpose.

To design an enterprise-quality solution, you must move beyond thinking of data as static fields in a database. You must understand its lineage—the journey from the moment a human or sensor records a fact to the moment a stakeholder views a report. This phase of research requires you to become an investigator, mapping out the ecosystem of information that your software will inhabit.

### The Lifecycle of Data: Source to Sink

Understanding data starts with identifying the "source" and the "sink." The source is where the data is born, and the sink is where it eventually settles for long-term storage or analysis. In a humanitarian software project, you might encounter sources as diverse as manual paper logs, legacy Excel spreadsheets, or real-time IoT sensors.

When evaluating these sources, you must ask several critical questions:
*   What is the native format of the data? (e.g., `.csv`, `.json`, `.xml`, or unstructured text)
*   What is the frequency of updates? (e.g., real-time, daily batches, or sporadic manual entries)
*   How is the data transported? (e.g., via REST API, manual upload, or `SFTP` transfers)

```mermaid
%%{init: { 'theme': 'neutral', 'themeVariables': { 'mainBkg': '#ffffff', 'lineColor': '#000000', 'primaryTextColor': '#000000', 'actorBorder': '#000000', 'participantBorder': '#000000', 'noteBorderColor': '#000000' } }}%%
flowchart TD
    A[Source Systems] --> B[Ingestion Layer]
    B --> C{Data Cleaning}
    C -->|Unstructured| D[Transformation & Normalization]
    C -->|Structured| E[Load to Destination]
    D --> E
    E --> F[Reporting & Validation]
```

### Data Cleanliness and Normalization

Rarely is raw data ready for use in a production environment. "Dirty" data—records with missing values, inconsistent formatting, or duplicate entries—can lead to catastrophic failures in enterprise systems. As a software engineer, you must determine how much normalization is required.

Normalization is the process of organizing data to reduce redundancy and improve integrity. For instance, moving from a single "flat" spreadsheet where a donor's name is repeated for every contribution to a relational model with `Donor` and `Contribution` tables is an application of normalization. You should aim for a standard such as Third Normal Form (`3NF`) for transactional systems to ensure data consistency. However, you must also recognize when to "denormalize" for the sake of reporting performance, where speed of retrieval `O(1)` or `O(log n)` might be prioritized over storage efficiency.

### Finding and Using Sample Datasets

You cannot build a robust solution in a vacuum. To model, train, and validate your software, you need representative data. If your humanitarian partner cannot provide live data due to privacy concerns, you must find or generate sample datasets that mirror the complexity of the real world.

Valuable resources for sample data include:
*   **The Humanitarian Data Exchange (HDX):** An open platform for sharing data across crisis-affected regions.
*   **Kaggle:** While known for machine learning, it hosts thousands of real-world datasets in various schemas.
*   **World Bank Open Data:** Excellent for economic and social indicators that might provide context for your project.
*   **Synthetic Data Generation:** Tools like `Faker` or custom scripts can help you generate `n` records of data that follow a specific schema `S` to test the limits of your system.

When using sample data, ensure that the scale is realistic. If you expect your system to eventually handle `10^6` records, testing with a 10-row spreadsheet will not reveal the performance bottlenecks you are likely to encounter.

### Understanding Storage and Reporting Systems

Designing the solution requires an intimate knowledge of how data is stored in both the source and the reporting systems. A source system might be an optimized `OLTP` (Online Transactional Processing) database designed for fast writes, while your reporting system might be an `OLAP` (Online Analytical Processing) warehouse designed for complex queries.

The gap between these two systems is where the "logic" of your application lives. You must understand the constraints of the existing systems. For example, if a source system uses a legacy `EBCDIC` encoding while your modern web application expects `UTF-8`, you must account for that transformation early in the research phase to avoid data corruption.

### Common Challenges and Solutions

Data collection is rarely a linear process. You will likely encounter several hurdles that require engineering intuition:

**Challenge: Missing Data (The `null` problem)**
In humanitarian contexts, data collection is often interrupted by infrastructure failures or human error.
*   *Solution:* Decide on a strategy for missing values—will you use default values, perform interpolation, or simply flag the record as "incomplete"?

**Challenge: Schema Drift**
The format of the data you are collecting might change over time without notice from the source provider.
*   *Solution:* Implement a validation layer or a "schema registry" that checks incoming data against an expected contract before it hits your primary storage.

**Challenge: PII and Security**
Humanitarian data often contains Personally Identifiable Information (PII) that could put vulnerable populations at risk if leaked.
*   *Solution:* Apply anonymization or pseudonymization techniques during the collection phase. Ensure that `user_id` values are hashed and that sensitive strings are scrubbed before reaching development environments.

### Practical Example: Tracking Relief Supplies

Imagine you are building a system to track food distribution. The source data comes from different local NGOs, each using their own Excel format. 

One NGO uses a column `Date_Delivered`, while another uses `timestamp`. One records quantities in `kg`, another in `lbs`. Your task in the data collection research phase is to create a unified schema. You must define a "canonical" format where all inputs are normalized to `SI` units and standard `ISO 8601` date formats. This transformation ensures that when your application calculates the total food delivered, the math `sum(quantity)` is actually accurate across all sources.

### Summary

Data collection is the foundational research task that informs the architecture of your entire software system. By mapping the flow from source to sink, identifying cleanliness requirements, and securing representative sample data, you ensure that the solution you build is grounded in reality. In the SE Studio environment, mastering this process is what separates a student project from an enterprise-grade humanitarian tool.

**External Resources for Further Study:**
*   *The Data Warehouse Toolkit* by Ralph Kimball (for understanding dimensional modeling).
*   *The Humanitarian Data Exchange (HDX)* (for exploring real-world humanitarian datasets).
*   *W3C Data Quality Vocabulary* (for learning formal ways to describe data quality).