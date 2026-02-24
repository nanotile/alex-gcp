# Alex - the Agentic Learning Equities Explainer (GCP Edition)

## Multi-agent Enterprise-Grade SaaS Financial Planner on Google Cloud Platform

![Course Image](assets/alex.png)

_If you're looking at this in Cursor, please right click on the filename in the Explorer on the left, and select "Open preview", to view it in formatted glory._

### Welcome to The Capstone Project for Week 3 and Week 4!

This is the **GCP-specific version** of the Alex project. For AWS deployment, see the [alex repository](https://github.com/your-org/alex).

#### The directories:

1. **guides** - step by step guides to deploy to production (Guides 0-8)
2. **backend** - the agent code, organized into subdirectories, each a uv project
3. **frontend** - a NextJS React frontend integrated with Clerk
4. **terraform** - separate terraform subdirectories with state for each part (0-8)
5. **scripts** - deployment and management scripts

#### Project Structure Visualization

For a detailed file structure diagram with complete architecture overview, see [KB_FILE_STRUCTURE.md](KB_FILE_STRUCTURE.md).

```mermaid
graph TB
    ROOT[alex-gcp/]

    %% Top Level Directories
    ROOT --> GUIDES[guides/<br/>📚 9 Step-by-Step Guides]
    ROOT --> BACKEND[backend/<br/>🤖 AI Agents + Cloud Run]
    ROOT --> FRONTEND[frontend/<br/>🎨 NextJS + Clerk]
    ROOT --> TERRAFORM[terraform/<br/>🏗️ Infrastructure]
    ROOT --> SCRIPTS[scripts/<br/>🛠️ Deployment Tools]

    %% Guides Directory
    GUIDES --> G_WEEK3[Week 3: Research]
    GUIDES --> G_WEEK4[Week 4: Platform]
    G_WEEK3 --> G0[0_foundation.md]
    G_WEEK3 --> G1[1_network.md]
    G_WEEK3 --> G2[2_embeddings.md]
    G_WEEK3 --> G3[3_ingestion.md]
    G_WEEK3 --> G4[4_researcher.md]
    G_WEEK4 --> G5[5_database.md]
    G_WEEK4 --> G6[6_agents.md]
    G_WEEK4 --> G7[7_frontend.md]
    G_WEEK4 --> G8[8_monitoring.md]

    %% Backend Directory
    BACKEND --> B_AGENTS[5 AI Agents]
    BACKEND --> B_INFRA[Infrastructure]
    B_AGENTS --> PLANNER[Planner<br/>Orchestrator]
    B_AGENTS --> TAGGER[Tagger<br/>Classifier]
    B_AGENTS --> REPORTER[Reporter<br/>Analysis]
    B_AGENTS --> CHARTER[Charter<br/>Visualization]
    B_AGENTS --> RETIREMENT[Retirement<br/>Projections]
    B_INFRA --> RESEARCHER[Researcher<br/>Cloud Run]
    B_INFRA --> INGEST[Ingest<br/>Cloud Functions]
    B_INFRA --> DATABASE[Database<br/>Library]
    B_INFRA --> API[API<br/>FastAPI]

    %% Frontend Directory
    FRONTEND --> F_PAGES[pages/]
    FRONTEND --> F_COMPONENTS[components/]
    FRONTEND --> F_LIB[lib/]

    %% Terraform Directory
    TERRAFORM --> TF_INFRA[Independent Modules]
    TF_INFRA --> TF0[0_foundation]
    TF_INFRA --> TF1[1_network]
    TF_INFRA --> TF2[2_embeddings]
    TF_INFRA --> TF3[3_ingestion]
    TF_INFRA --> TF4[4_researcher]
    TF_INFRA --> TF5[5_database]
    TF_INFRA --> TF6[6_agents]
    TF_INFRA --> TF7[7_frontend]
    TF_INFRA --> TF8[8_monitoring]

    %% Scripts Directory
    SCRIPTS --> S_DEPLOY[deploy.py]
    SCRIPTS --> S_LOCAL[run_local.py]
    SCRIPTS --> S_DESTROY[destroy.py]

    %% Styling
    classDef guidesStyle fill:#e1f5ff,stroke:#0288d1,stroke-width:2px
    classDef backendStyle fill:#fff3e0,stroke:#f57c00,stroke-width:2px
    classDef frontendStyle fill:#f3e5f5,stroke:#7b1fa2,stroke-width:2px
    classDef terraformStyle fill:#e8f5e9,stroke:#388e3c,stroke-width:2px
    classDef scriptsStyle fill:#fff9c4,stroke:#f9a825,stroke-width:2px

    class GUIDES,G_WEEK3,G_WEEK4,G0,G1,G2,G3,G4,G5,G6,G7,G8 guidesStyle
    class BACKEND,B_AGENTS,B_INFRA,PLANNER,TAGGER,REPORTER,CHARTER,RETIREMENT,RESEARCHER,INGEST,DATABASE,API backendStyle
    class FRONTEND,F_PAGES,F_COMPONENTS,F_LIB frontendStyle
    class TERRAFORM,TF_INFRA,TF0,TF1,TF2,TF3,TF4,TF5,TF6,TF7,TF8 terraformStyle
    class SCRIPTS,S_DEPLOY,S_LOCAL,S_DESTROY scriptsStyle
```

#### Data Flow Architecture

```mermaid
graph LR
    USER[👤 User] --> FRONTEND[NextJS<br/>Frontend]
    FRONTEND --> CLERK[🔐 Clerk<br/>Auth]
    FRONTEND --> API[FastAPI<br/>Backend]
    API --> PUBSUB[📬 Pub/Sub<br/>Queue]

    PUBSUB --> PLANNER[🎯 Planner<br/>Orchestrator]
    PLANNER --> TAGGER[🏷️ Tagger]
    PLANNER --> REPORTER[📊 Reporter]
    PLANNER --> CHARTER[📈 Charter]
    PLANNER --> RETIREMENT[💰 Retirement]

    REPORTER --> RESEARCHER[🔍 Researcher<br/>Cloud Run]
    REPORTER --> GCS[📦 Cloud Storage<br/>Vectors]

    TAGGER --> DB[(🗄️ Cloud SQL<br/>PostgreSQL)]
    REPORTER --> DB
    CHARTER --> DB
    RETIREMENT --> DB

    GCS --> VERTEX_EMB[🤖 Vertex AI<br/>Embeddings]
    RESEARCHER --> VERTEX_LLM[☁️ Vertex AI<br/>Gemini]

    classDef userStyle fill:#4caf50,stroke:#2e7d32,color:#fff
    classDef frontendStyle fill:#2196f3,stroke:#1565c0,color:#fff
    classDef agentStyle fill:#ff9800,stroke:#e65100,color:#fff
    classDef gcpStyle fill:#9c27b0,stroke:#6a1b9a,color:#fff

    class USER userStyle
    class FRONTEND,CLERK,API frontendStyle
    class PLANNER,TAGGER,REPORTER,CHARTER,RETIREMENT,RESEARCHER agentStyle
    class PUBSUB,DB,GCS,VERTEX_EMB,VERTEX_LLM gcpStyle
```

#### Order of play:

##### Week 3

- On Week 3 Day 3, we will do 0_foundation, 1_network, and 2_embeddings
- On Week 3 Day 4, we will do 3_ingestion
- On Week 3 Day 5, we will do 4_researcher

##### Week 4

- On Week 4 Day 1, we will do 5_database
- On Week 4 Day 2, we will do 6_agents
- On Week 4 Day 3, we will do 7_frontend
- On Week 4 Day 4, we will do 8_monitoring

#### Keep in mind

- Please submit your community_contributions, including links to your repos, in the production repo community_contributions folder
- Regularly do a git pull to get the latest code
- Reach out in Udemy or email (ed@edwarddonner.com) if I can help! This is a gigantic project and I am here to help you deliver it!

## GCP Architecture Overview

### Core Services by Guide

**Guide 0-1**: Foundations
- GCP project and API enablement
- VPC networking and firewall rules
- Service accounts and IAM

**Guide 2**: Vertex AI Embeddings
- Vertex AI text embedding endpoint
- Text vectorization service

**Guide 3**: Vector Storage
- Cloud Storage bucket for vectors
- Cloud Functions for ingestion
- Vector search implementation

**Guide 4**: Research Agent
- Cloud Run service (Researcher)
- Artifact Registry for container images
- Cloud Scheduler (optional)

**Guide 5**: Database
- Cloud SQL PostgreSQL with private IP
- Serverless VPC connector
- Database schema and seed data

**Guide 6**: Agent Orchestra (The Big One)
- 5 Cloud Run services: Planner, Tagger, Reporter, Charter, Retirement
- Pub/Sub for orchestration
- Cross-service communication

**Guide 7**: Frontend
- NextJS static site on Cloud Storage
- Cloud CDN
- Cloud Run backend API
- Clerk authentication

**Guide 8**: Monitoring
- Cloud Monitoring dashboards
- Log-based metrics
- Alerting policies
- LangFuse observability

### Agent Collaboration Pattern

```
User Request → Pub/Sub → Planner (Orchestrator)
                          ├─→ Tagger (if needed)
                          ├─→ Reporter ──┐
                          ├─→ Charter ───┼─→ Results → Database
                          └─→ Retirement ┘
```

### Cost Management

**Cost optimization**:
- Stop Cloud SQL when not actively working (biggest savings)
- Cloud Run scales to zero automatically
- Use `terraform destroy` in each directory
- Monitor costs in Cloud Billing

### Cleanup Process

```bash
# Destroy in reverse order (optional, but cleaner)
cd terraform/8_monitoring && terraform destroy
cd terraform/7_frontend && terraform destroy
cd terraform/6_agents && terraform destroy
cd terraform/5_database && terraform destroy  # Biggest cost savings
cd terraform/4_researcher && terraform destroy
cd terraform/3_ingestion && terraform destroy
cd terraform/2_embeddings && terraform destroy
cd terraform/1_network && terraform destroy
cd terraform/0_foundation && terraform destroy
```

## Key Differences from AWS Version

| Component | AWS (alex) | GCP (alex-gcp) |
|-----------|------------|----------------|
| **Agent Runtime** | Lambda | Cloud Run |
| **Entry Point** | `lambda_handler.py` | `main.py` (FastAPI) |
| **Database** | Aurora Serverless v2 | Cloud SQL PostgreSQL |
| **DB Access** | Data API | Private IP with Serverless Connector |
| **Embeddings** | SageMaker Serverless | Vertex AI |
| **LLM** | Bedrock Nova Pro | Vertex AI Gemini |
| **Vectors** | S3 Vectors | Cloud Storage |
| **Queue** | SQS | Pub/Sub |
| **CDN** | CloudFront | Cloud CDN |
| **Monitoring** | CloudWatch | Cloud Monitoring |
| **Guides** | 1-8 (8 guides) | 0-8 (9 guides) |

**Agent Logic**: The core agent code (`agent.py`, `templates.py`) is **100% identical** between AWS and GCP versions. Only the entry points and infrastructure differ.

**Frontend**: The NextJS frontend is **100% identical** and completely cloud-agnostic. It works with both AWS and GCP backends.

## Getting Started

### Prerequisites

- **GCP Account** with billing enabled
- **gcloud CLI** installed and configured
- **Terraform** installed
- **Docker** Desktop running
- **uv** Python package manager
- **Node.js** and npm
- **Git** version control

### Quick Start

1. **Clone this repository**:
   ```bash
   git clone https://github.com/your-org/alex-gcp.git
   cd alex-gcp
   ```

2. **Follow the guides in order**:
   - Start with Guide 0: `guides/0_foundation.md`
   - Progress through guides 1-8 sequentially
   - Each guide builds on the previous one

3. **Configure terraform.tfvars**:
   - Each terraform directory has a `terraform.tfvars.example`
   - Copy to `terraform.tfvars` and fill in your values
   - **IMPORTANT**: Never commit `terraform.tfvars` (it's gitignored)

4. **Deploy incrementally**:
   ```bash
   cd terraform/0_foundation
   cp terraform.tfvars.example terraform.tfvars
   # Edit terraform.tfvars with your values
   terraform init
   terraform apply
   ```

## Repository Context

This repository is part of the **Alex project split**:

- **alex-gcp** (this repo): GCP-only deployment
- **alex**: AWS-only deployment

Both repositories share:
- Identical agent logic (OpenAI Agents SDK)
- Same frontend (cloud-agnostic NextJS)
- Same testing framework and patterns
- Same git utilities

For migration information and history, see `MIGRATION.md` in the [alex repository](https://github.com/your-org/alex).

## Technology Stack

### AI/ML
- **OpenAI Agents SDK**: Multi-agent orchestration
- **Vertex AI**: Gemini models for LLM
- **Vertex AI Embeddings**: Text vectorization
- **Cloud Storage**: Vector storage
- **LiteLLM**: Universal LLM interface

### Backend
- **Python 3.12**: All backend code
- **uv**: Python package management
- **FastAPI**: Cloud Run service framework
- **asyncio**: Async/await concurrency

### Frontend
- **NextJS 14**: React framework (Pages Router)
- **React 18**: UI library
- **Clerk**: Authentication
- **TailwindCSS**: Styling

### GCP Infrastructure
- **Cloud Run**: Serverless containers for agents
- **Cloud SQL**: PostgreSQL database
- **Cloud Storage**: Object storage and static hosting
- **Cloud CDN**: Content delivery
- **Cloud Functions**: Event-driven functions
- **Pub/Sub**: Message queue
- **Cloud Monitoring**: Logs and metrics
- **IAM**: Identity and access management
- **Secret Manager**: Secure credentials
- **Artifact Registry**: Container registry
- **VPC**: Virtual private cloud

### Infrastructure as Code
- **Terraform**: GCP resource provisioning
- **Docker**: Container images for Cloud Run

## Support

### For GCP Users

Use this repository. All guides (0-8) are GCP-specific.

**Resources:**
- GCP-specific guides in `guides/`
- GCP cost management tips in guides
- GCP architecture documented in README.md

### Questions?

- **GCP Issues**: Open issues in this repository
- **AWS Issues**: Open issues in alex repository
- **General Questions**: Email ed@edwarddonner.com

---

*Last Updated: November 2025*
*Project Version: GCP Edition*
*Repository: alex-gcp*
