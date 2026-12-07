# SE Studio Repositories

![SE Studio Repositories comic](../../comic/01-05-cohort-repository.jpg)

SE Studio has two primary repositories, the **Cohort Repository**, and the **Solution Repository**. The Cohort repository tracks solution discovery, ideation, project deadlines and issues. The Solution Repository is, or produces, the production artifact used by customers.

## Cohort Repository

The primary artifact for defining, monitoring, and showcasing your progress is the **Cohort GitHub Repository**. The repository is structured into distinct sections that follow the natural progression of solution development.

The diagram below illustrates how the Cohort Repository acts as a central hub for exploring, developing, and finalizing an SE Studio solution.

```mermaid
%%{init: { 'theme': 'neutral', 'themeVariables': { 'mainBkg': '#ffffff', 'lineColor': '#000000', 'primaryTextColor': '#000000', 'actorBorder': '#000000', 'participantBorder': '#000000', 'noteBorderColor': '#000000' } }}%%
flowchart TD
    Repo[Cohort Repository]
    Repo --> Readme[README.md]
    Repo --> Teams[Teams]
    Teams --> TeamA[Blue Team]
    TeamA --> Frame
    TeamA --> Research
    TeamA --> Design
    TeamA --> Final
    Repo --> Members[Members]
    Repo --> Resources[Resources]
```


### Organizing the Repository

All teams use the same repository organization in order to enable fluidity between teams. Below is an example of a standard directory structure designed for collaboration:

```text
.
├── README.md
├── teams/
│   ├── blue/
│   │   ├── frame/
│   │   ├── research/
│   │   ├── design/
│   │   ├── validate/
│   │   ├── final/
│   │   └── README.md
│   └── <teamname>/
│       ├── <frame ... final>/
│       └── README.md
├── members/
│   ├── cosmocougar/
│   │   └── README.md
│   └── <firstname><lastname>/
│       └── README.md
└── resources/
```

```masteryls
{"id":"e0bb0202-28d8-49ff-b60b-35337d2e6cd9", "title":"Cohort Repository", "type":"url-submission", "syncGrade":false, "autoGrade":false, "validateUrl":true, "gradingCriteria":"- The URL contains\n- At least two completed checklist items are explained clearly", "urlPrompt":"Convert the user provided URL to create a URL that is the path to the raw GitHub content for the README.md file found in the provided directory."}
Your first task is to confirm your ability to access and contribute to the cohort repository. 

1. Obtain the repository URL for your cohort.
2. Confirm that you have collaborator access to the repository.
3. Create a folder under the **members** directory named with your first and last name (all lowercase, no spaces).
4. Create a file in your member folder named `README.md` containing a public description of your technical skills and experience.

**Example**: _https://github.com/byusestudio/cohort2027/tree/main/members/cosmocougar_
```


## Application Repository

The Application Repository serves as the "Single Source of Truth" for a software project. Unlike a simple code bucket, this repository is a multi-dimensional asset that contains everything necessary to build, document, market, and deploy the application. By centralizing these components, teams ensure that the application is reproducible across any environment, be it development, staging, production, or customer installation, without manual intervention or "tribal knowledge."

A well-structured Cohort Repository typically includes:
*   **Application Source Code:** The core logic and functional code written by developers.
*   **CI/CD Pipeline Workflows:** Definitions (such as GitHub Actions YAML files) that automate testing, linting, and building.
*   **Installation & Deployment Automation:** Scripts or configuration files (like Helm charts, Terraform modules, or Ansible playbooks) used to provision the application layer.
*   **Documentation & Marketing:** The README, architectural diagrams, and even high-fidelity assets (logos, screenshots) used for external promotion.

The diagram below illustrates how the Solution Repository acts as a central hub, feeding into various lifecycle stages:

```mermaid
%%{init: { 'theme': 'neutral', 'themeVariables': { 'mainBkg': '#ffffff', 'lineColor': '#000000', 'primaryTextColor': '#000000', 'actorBorder': '#000000', 'participantBorder': '#000000', 'noteBorderColor': '#000000' } }}%%
flowchart TD
    Repo[Solution Repository]
    Repo --> Code[Source Code]
    Repo --> Automation[CI/CD & Automation]
    Repo --> Docs[Docs & Marketing]
    
    Code --> Build[Build Process]
    Automation --> Deploy[Environment Deployment]
    Docs --> User[User Awareness]
    
    Deploy --> Env1[Staging]
    Deploy --> Env2[Production]
```

### Organizing the Repository

To maintain clarity, the file system of a Solution Repository should be intuitive. Below is an example of a standard directory structure designed for scalability and reproducibility:

```text
/my-app-repo
├── .github/workflows/      # CI/CD pipeline definitions
├── src/                    # Application source code
├── automation/             # Scripts for installation and setup
│   ├── terraform/          # Application-level infra (e.g., S3 buckets)
│   └── scripts/            # Bash/Python setup scripts
├── docs/                   # Technical documentation and guides
├── assets/                 # Marketing images, logos, and icons
├── README.md               # The primary entry point
└── LICENSE                 # Legal usage terms
```

By including the deployment automation within the same repository as the source code, you solve the "it works on my machine" problem. When the code changes, the automation logic is updated alongside it, ensuring that the deployment process remains compatible with the current version of the software.

```masteryls
{"id":"d95fd003-0e5b-45de-b70a-8362e4262e6c","title":"The Purpose of an Application Repository","type":"multiple-choice"}
Why is it considered best practice to include deployment automation and documentation within the same repository as the application source code?

- [x] To ensure reproducibility and synchronization between the application logic and its environment requirements
  Great job! By keeping code, automation, and documentation together, you ensure that any developer can reproduce the exact environment needed for a specific version of the app, minimizing configuration drift.
- [ ] To reduce the total number of files that the Git server has to track
  You might think this is about performance, but Git handles large numbers of files easily. The real benefit is about ensuring that the instructions for the code stay perfectly synchronized with the code itself.
- [ ] To prevent the security team from auditing the deployment process
  Actually, keeping automation in the repository makes it easier for security teams to audit the process through version history! Transparency is a key benefit of this approach, not something to avoid.
- [ ] To allow the application to run without a CI/CD pipeline
  The repository actually relies on the CI/CD pipeline definitions stored within it to function correctly in a modern workflow. Including these files doesn't eliminate the need for the pipeline; it defines how the pipeline should behave.
```
