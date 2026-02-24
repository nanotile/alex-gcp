# Alex-GCP Repository Setup Status

## Completed Steps ✅

### Phase 1: AWS Cleanup (COMPLETE)
- ✅ Created archive branch `archive/multi-cloud-final`
- ✅ Created working branch `cleanup-aws-only`
- ✅ Deleted GCP code from alex (database_gcp/, tagger_gcp/, terraform_GCP/)
- ✅ Updated alex documentation to AWS-only
- ✅ Created MIGRATION.md documenting the split
- ✅ Committed and tagged alex as v2.0.0-aws-only

### Phase 2: GCP Repository Setup (IN PROGRESS)
- ✅ Initialized alex-gcp repository structure at `/home/kent_benson/AWS_projects/alex-gcp`
- ✅ Created directory structure (backend/, frontend/, guides/, scripts/, terraform/)
- ✅ Copied shared code from alex:
  - ✅ frontend/ (100% cloud-agnostic NextJS)
  - ✅ KB_github_UTILITIES/ (git workflow tools)
  - ✅ TESTING_CODE_GUIDES/ (testing documentation)
  - ✅ backend/tests_common/ (shared test utilities)

- ✅ Copied GCP infrastructure from archive branch:
  - ✅ terraform_GCP/ → terraform/ (all 9 terraform modules: 0-8)
  - ✅ backend/database_gcp/ → backend/database/ (Cloud SQL client library)
  - ✅ backend/tagger_gcp/ → backend/tagger/ (already has main.py for Cloud Run)

- ✅ Copied agent core files (agent.py, templates.py, pyproject.toml) for all 5 agents:
  - ✅ planner
  - ✅ tagger
  - ✅ reporter
  - ✅ charter
  - ✅ retirement

- ⏳ IN PROGRESS: Creating Cloud Run entry points (main.py, Dockerfile, requirements.txt)
  - ✅ tagger/main.py (already existed from tagger_gcp copy)
  - ✅ reporter/main.py (created)
  - ⏸️ PENDING: planner/main.py
  - ⏸️ PENDING: charter/main.py
  - ⏸️ PENDING: retirement/main.py
  - ⏸️ PENDING: Dockerfiles for all 5 agents
  - ⏸️ PENDING: requirements.txt or pyproject.toml updates for Cloud Run dependencies

## Remaining Work ⏸️

### Phase 2 Completion (Agent Entry Points)

**Planner Agent** (`backend/planner/main.py`):
- Create FastAPI server with POST `/orchestrate` endpoint
- Load job from database using job_id
- Call `create_agent()` from agent.py
- Run agent with portfolio summary
- Return orchestration results
- Pattern: Similar to reporter but simpler (no context needed)

**Charter Agent** (`backend/charter/main.py`):
- Create FastAPI server with POST `/visualize` endpoint
- Load portfolio data from database
- Call charter agent to generate chart data
- Save chart data to database
- Return visualization results
- Pattern: Similar to reporter

**Retirement Agent** (`backend/retirement/main.py`):
- Create FastAPI server with POST `/project` endpoint
- Load portfolio and user retirement data
- Call retirement agent for projections
- Save projections to database
- Return retirement scenarios
- Pattern: Similar to reporter

**Dockerfiles** (all 5 agents need one):
```dockerfile
FROM python:3.12-slim

# Install uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv

WORKDIR /app

# Copy agent files
COPY pyproject.toml uv.lock ./
COPY *.py ./

# Copy database library
COPY ../database /app/database

# Install dependencies
RUN uv sync --frozen

# Run with uvicorn
CMD ["uv", "run", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080"]
```

### Phase 3: GCP-Specific Guides

Create guides adapted from AWS versions:

**Guide 0: GCP Foundation** (`guides/0_foundation.md`)
- GCP project setup
- Enable required APIs (Cloud Run, Cloud SQL, Vertex AI, etc.)
- Service accounts and IAM roles
- gcloud CLI setup

**Guide 1: Network Setup** (`guides/1_network.md`)
- VPC creation
- Subnets and firewall rules
- Cloud NAT and Router
- Serverless VPC connector

**Guide 2: Vertex AI Embeddings** (`guides/2_embeddings.md`)
- Deploy Vertex AI text embedding model
- Test embedding generation
- Understand model endpoints

**Guide 3: Ingestion Pipeline** (`guides/3_ingestion.md`)
- Cloud Storage bucket for vectors
- Cloud Functions for ingestion
- Test document upload and search

**Guide 4: Researcher Agent** (`guides/4_researcher.md`)
- Deploy researcher on Cloud Run
- Configure Vertex AI (Gemini model)
- Set up Cloud Scheduler

**Guide 5: Database** (`guides/5_database.md`)
- Deploy Cloud SQL PostgreSQL
- Configure database
- Load seed data
- Test database library

**Guide 6: Agent Orchestra** (`guides/6_agents.md`)
- Deploy 5 agents on Cloud Run
- Set up Pub/Sub for orchestration
- Configure agent communication
- Test multi-agent workflows

**Guide 7: Frontend** (`guides/7_frontend.md`)
- Set up Clerk authentication
- Deploy NextJS to Cloud Storage
- Configure Cloud CDN
- Test portfolio management

**Guide 8: Monitoring** (`guides/8_monitoring.md`)
- Cloud Monitoring dashboards
- Log-based metrics
- Alerting policies
- LangFuse observability

### Phase 4: Documentation

**README.md**:
- Title: "Alex - Multi-agent Enterprise-Grade SaaS Financial Planner on GCP"
- Architecture diagram showing GCP services
- Data flow with Cloud Run, Cloud SQL, Vertex AI
- Quick start guide

**CLAUDE.md**:
- Import CLAUDE_CODE_SYSTEM_REQUIREMENTS.md and KB_FILE_STRUCTURE.md
- GCP-specific context
- Guide order (0-8)
- Common GCP issues and troubleshooting

**KB_FILE_STRUCTURE.md**:
- Project structure for alex-gcp
- Terraform modules (0-8)
- Agent directories with main.py pattern
- GCP deployment order
- Testing structure

**CLAUDE_CODE_SYSTEM_REQUIREMENTS.md**:
- Update to GCP-only version
- Cloud Run deployment patterns
- Cloud SQL database patterns
- Vertex AI model configuration
- Docker requirements for Cloud Run

### Phase 5: Deployment Scripts

**`scripts/deploy.py`**:
- Deploy frontend to Cloud Storage
- Invalidate Cloud CDN cache
- Update environment variables

**`scripts/run_local.py`**:
- Run agents locally with Cloud SQL
- Test with mock data
- Validate agent responses

**`scripts/destroy.py`**:
- Destroy terraform modules in reverse order (8→0)
- Confirm before deletion
- Clean up Cloud Storage buckets

### Phase 6: Initial Commit

**Git Setup**:
```bash
cd /home/kent_benson/AWS_projects/alex-gcp
git add .
git commit -m "Initial commit: GCP-only Alex repository

- Copied shared code (frontend, utilities, testing)
- Copied GCP infrastructure from archive
- Created Cloud Run entry points for 5 agents
- Added GCP-specific guides (0-8)
- Updated documentation for GCP deployment

This repository is part of the alex project split.
For AWS deployment, see: https://github.com/your-org/alex
For migration guide, see: MIGRATION.md in alex repository
"

git tag -a v1.0.0-gcp -m "Version 1.0.0 - GCP Edition"
git remote add origin https://github.com/your-org/alex-gcp.git
git push -u origin main --tags
```

## Key Differences: AWS vs GCP

| Component | AWS | GCP |
|-----------|-----|-----|
| **Agent Runtime** | Lambda | Cloud Run |
| **Entry Point** | `lambda_handler.py` | `main.py` (FastAPI) |
| **Database** | Aurora Serverless v2 | Cloud SQL PostgreSQL |
| **DB Access** | Data API (no VPC) | Private IP (serverless connector) |
| **Embeddings** | SageMaker Serverless | Vertex AI |
| **LLM** | Bedrock Nova Pro | Vertex AI Gemini |
| **Vectors** | S3 Vectors | Cloud Storage |
| **Queue** | SQS | Pub/Sub |
| **CDN** | CloudFront | Cloud CDN |
| **Monitoring** | CloudWatch | Cloud Monitoring |
| **Terraform Modules** | 2-8 (7 modules) | 0-8 (9 modules) |

## Testing Strategy

**Backend Tests**:
- Copy test_simple.py from AWS agents
- Update test_full.py for Cloud Run invocations
- Use tests_common for shared fixtures
- Mock Cloud SQL in local tests

**Frontend Tests**:
- No changes needed (100% cloud-agnostic)
- Same Jest and Playwright tests
- Same mock data and helpers

## Next Steps

1. **Complete agent entry points** (3 more main.py files + 5 Dockerfiles)
2. **Create GCP-specific guides** (9 guide files)
3. **Update documentation** (README, CLAUDE.md, KB_FILE_STRUCTURE.md, CLAUDE_CODE_SYSTEM_REQUIREMENTS.md)
4. **Create deployment scripts** (deploy.py, run_local.py, destroy.py)
5. **Initial commit and push** to GitHub
6. **Test deployment** end-to-end using guides 0-8

## Estimated Remaining Work

- **Agent entry points**: 2-3 hours (3 main.py + 5 Dockerfiles)
- **GCP guides**: 4-6 hours (9 comprehensive guides)
- **Documentation**: 2-3 hours (4 major docs)
- **Deployment scripts**: 1-2 hours (3 scripts)
- **Initial commit**: 30 minutes (git setup)
- **End-to-end testing**: 4-6 hours (full deployment test)

**Total**: ~14-21 hours of work remaining

---

*Last Updated*: November 27, 2025
*Repository Location*: /home/kent_benson/AWS_projects/alex-gcp
*Status*: Phase 2 in progress (agent entry points)
