# Implementation Plan: Cloud-Native AI Todo Chatbot (Local Kubernetes)

**Branch**: `4-k8s-agentic-devops` | **Date**: 2026-02-15 | **Spec**: [specification.md](specification.md)
**Input**: Feature specification from `/specs/4-k8s-agentic-devops/specification.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

This plan outlines the execution of Phase IV for the AI Todo Chatbot project, focusing on containerization, orchestration, and local Kubernetes deployment using AI-assisted DevOps tools. The plan follows the Agentic Dev Stack workflow: Constitution → Specification → Plan → Tasks → Implementation, ensuring deterministic and dependency-aware execution with verifiable milestones.

## Technical Context

**Language/Version**: Python 3.12+, Node.js 18+
**Primary Dependencies**: FastAPI, Next.js, Docker, Kubernetes, Helm, kubectl-ai, Kagent, Gordon
**Storage**: Neon PostgreSQL (external to containerized application)
**Testing**: pytest, Jest, Playwright
**Target Platform**: Local Kubernetes (Minikube)
**Project Type**: Web application (frontend + backend)
**Performance Goals**: Fast startup and responsive chatbot interactions
**Constraints**: Minikube only, Helm charts only, Docker Desktop required
**Scale/Scope**: Single user deployment for demonstration and testing

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

✅ **Cloud-First Development**: Plan focuses on cloud-native deployment principles
✅ **Multi-User Security Isolation**: Preserves Phase III security measures
✅ **Immutable Infrastructure**: Container images are immutable with configuration injected via environment variables
✅ **Kubernetes Orchestration**: Uses Minikube as the only allowed Kubernetes runtime
✅ **Helm Package Management**: All Kubernetes resources managed through Helm charts
✅ **Declarative Infrastructure**: All infrastructure defined declaratively through Helm
✅ **Agent Responsibilities**: No introduction of new infrastructure tools, no change to application logic

## Project Structure

### Documentation (this feature)

```text
specs/4-k8s-agentic-devops/
├── plan.md              # This file (/sp.plan command output)
├── specification.md      # Feature specification
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
├── checklists/          # Quality assurance files
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
frontend/
├── Dockerfile           # Containerization configuration
├── .dockerignore
├── package.json
├── next.config.js
└── [existing frontend files]

backend/
├── Dockerfile           # Containerization configuration
├── .dockerignore
├── requirements.txt
├── pyproject.toml
├── app/
│   ├── main.py
│   ├── api/
│   └── models/
└── [existing backend files]

kubernetes/
├── charts/
│   ├── todo-chatbot/
│   │   ├── Chart.yaml
│   │   ├── values.yaml
│   │   ├── templates/
│   │   │   ├── frontend-deployment.yaml
│   │   │   ├── frontend-service.yaml
│   │   │   ├── backend-deployment.yaml
│   │   │   └── backend-service.yaml
│   │   └── [other template files]
│   └── [other charts]
└── [kubernetes configuration files]
```

**Structure Decision**: Web application structure with separate frontend and backend directories, plus a dedicated kubernetes directory for Helm charts and configuration.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

No violations - all requirements align with Phase IV Constitution.

## Milestone Breakdown

### Phase IV-A: Local Environment Preparation

**Objective**: Ensure all required tools are installed and configured for cloud-native development

**Tools Used**: Docker Desktop, Minikube, Helm, kubectl-ai, Kagent, Gordon

**Inputs**:
- Developer workstation with Docker Desktop installed
- Internet connectivity for downloading tools and images
- Access to existing Phase III Todo Chatbot codebase

**Outputs**:
- Running Minikube cluster
- Installed and configured CLI tools
- Verified connectivity to external Neon PostgreSQL database

**Validation Checks**:
- Minikube cluster status is "Running"
- Docker daemon is accessible
- Helm is properly configured
- kubectl-ai and Kagent are installed and functional
- Gordon (Docker AI Agent) is accessible or fallback procedures are documented

### Phase IV-B: Backend Containerization

**Objective**: Create a containerized image of the backend application with all dependencies

**Tools Used**: Docker, Gordon (Docker AI Agent), Docker Desktop

**Inputs**:
- Backend source code from Phase III
- Environment variables: COHERE_API_KEY, DATABASE_URL, BETTER_AUTH_SECRET
- Existing requirements.txt and pyproject.toml files

**Outputs**:
- Built Docker image for backend application
- Optimized multi-stage Dockerfile (generated by Gordon or fallback)
- Successfully running container in Docker Desktop

**Validation Checks**:
- Docker image builds without errors
- Container starts and listens on expected port
- Backend API endpoints are accessible
- Connection to external database is successful
- Cohere API integration functions correctly

### Phase IV-C: Frontend Containerization

**Objective**: Create a containerized image of the frontend application with all dependencies

**Tools Used**: Docker, Gordon (Docker AI Agent), Docker Desktop

**Inputs**:
- Frontend source code from Phase III
- Environment variables for backend API endpoint configuration
- Existing package.json and next.config.js files

**Outputs**:
- Built Docker image for frontend application
- Optimized multi-stage Dockerfile (generated by Gordon or fallback)
- Successfully running container in Docker Desktop

**Validation Checks**:
- Docker image builds without errors
- Container starts and serves static files
- Frontend can connect to backend API endpoints
- Chatbot UI loads and is interactive
- Authentication flow works correctly

### Phase IV-D: Helm Chart Generation

**Objective**: Create Helm charts for deploying both frontend and backend services to Kubernetes

**Tools Used**: Helm, kubectl-ai (for guidance), text editors (via AI agents)

**Inputs**:
- Containerized frontend and backend images
- Service requirements from specification
- Environment variable configurations
- Port mappings and resource requirements

**Outputs**:
- Helm chart directory structure with templates
- values.yaml with configurable parameters
- Chart.yaml with chart metadata
- Deployment and Service templates for both frontend and backend

**Validation Checks**:
- Helm chart installs without errors
- All required Kubernetes resources are created
- Services are accessible within the cluster
- Environment variables are properly injected
- Replica counts and resource limits are applied

### Phase IV-E: Minikube Deployment

**Objective**: Deploy the Todo Chatbot application to the local Minikube cluster using Helm charts

**Tools Used**: Minikube, Helm, kubectl, kubectl-ai

**Inputs**:
- Running Minikube cluster
- Built Docker images for frontend and backend
- Generated Helm charts
- Environment configuration values

**Outputs**:
- Deployed application with running pods
- Exposed services accessible through Minikube
- Properly configured ConfigMaps and Secrets

**Validation Checks**:
- All pods are in "Running" state
- Services are accessible via kubectl get services
- Application is reachable through Minikube ingress or port forwarding
- Health checks pass for all components
- Logs show no critical errors

### Phase IV-F: AI-Assisted Operations

**Objective**: Demonstrate the use of AI-assisted DevOps tools for managing the deployed application

**Tools Used**: kubectl-ai, Kagent, Gordon (Docker AI Agent)

**Inputs**:
- Running application in Minikube
- Deployed Helm charts
- Access to AI-assisted DevOps tools

**Outputs**:
- Successful execution of kubectl-ai commands for deployment operations
- Cluster analysis reports from Kagent
- Scaling operations performed via kubectl-ai
- Diagnostic information retrieved via kubectl-ai

**Validation Checks**:
- kubectl-ai commands execute successfully and produce expected results
- Kagent provides meaningful cluster health analysis
- Scaling operations complete without errors
- Diagnostic commands return useful troubleshooting information
- AI tools enhance rather than bypass Kubernetes best practices

### Phase IV-G: Validation and Demo Readiness

**Objective**: Verify that the deployed application meets all requirements and is ready for demonstration

**Tools Used**: kubectl, browser, testing frameworks, kubectl-ai, Kagent

**Inputs**:
- Fully deployed application in Minikube
- Test scenarios from specification
- Access to external Neon PostgreSQL database

**Outputs**:
- Verified end-to-end functionality of Todo Chatbot
- Documentation of demo flows
- Performance and health metrics
- Confirmation of judge evaluation criteria

**Validation Checks**:
- Todo Chatbot accepts natural language input and responds appropriately
- Task creation, reading, updating, deletion, and completion work correctly
- User authentication and isolation are maintained
- All pods are healthy and services are responsive
- Demo flows execute successfully without errors
- Performance meets acceptable response times

## Step-by-Step Task Flow

Each milestone will be broken down into specific tasks with clear inputs, outputs, and validation criteria. The tasks will be generated in a separate tasks.md file following this plan.

## AI DevOps Tool Usage Plan

### Gordon Usage Boundaries
- Primary use for Docker image optimization guidance
- Fallback to standard Docker CLI when Gordon is unavailable
- Integration with Claude Code agents for Dockerfile generation

### kubectl-ai Command Patterns
- Deployment: `kubectl-ai "deploy the todo backend with 2 replicas"`
- Scaling: `kubectl-ai "scale the frontend to 3 replicas"`
- Debugging: `kubectl-ai "diagnose why the backend pods are crashing"`
- Service exposure: `kubectl-ai "expose the frontend service on port 80"`

### Kagent Analysis Workflows
- Cluster health: `kagent "analyze cluster health"`
- Resource optimization: `kagent "suggest resource optimizations for the todo app"`
- Performance insights: `kagent "identify performance bottlenecks in the current deployment"`

## Configuration & Secrets Handling

### Environment Variable Injection
- Use Kubernetes ConfigMaps for non-sensitive configuration
- Use Kubernetes Secrets for sensitive data (API keys, database credentials)
- Environment variables passed through Helm values during deployment
- External database connection maintained through service discovery

### Non-Persistence of Secrets in Images
- No secrets baked into Docker images
- All sensitive data injected at runtime via Kubernetes Secrets
- Environment-specific configurations managed through Helm values
- Secure handling of BETTER_AUTH_SECRET, COHERE_API_KEY, and DATABASE_URL

## Failure Handling & Recovery

### Pod Failures
- Implement proper liveness and readiness probes
- Configure appropriate restart policies
- Use kubectl-ai for diagnosing failing pods
- Set up monitoring for crash loop backoff states

### Image Build Issues
- Multi-stage Dockerfiles to minimize build failures
- Gordon guidance for optimization and troubleshooting
- Fallback procedures when Gordon is unavailable
- Clear error messages and logging in build processes

### Misconfiguration Recovery
- Helm rollback capabilities for configuration errors
- Validation hooks in Helm charts
- Kagent analysis for identifying misconfigurations
- Documentation of common recovery procedures

## Testing & Validation Strategy

### Deployment Verification
- Automated checks for pod health and service availability
- Validation of environment variable injection
- Confirmation of proper resource allocation
- Verification of network connectivity between services

### Chatbot Functionality Verification
- End-to-end testing of natural language processing
- Validation of task CRUD operations through chat interface
- Testing of user authentication and isolation
- Performance testing for response times

### Judge Demo Flows
- Pre-scripted demonstration scenarios
- Clear success criteria for evaluation
- Backup plans for common failure scenarios
- Documentation of expected outcomes

## Completion Criteria

### What "Done" Means for Phase IV
- Todo Chatbot application successfully deployed to Minikube
- Both frontend and backend containerized and running
- All Kubernetes resources managed through Helm charts
- AI-assisted DevOps tools integrated and demonstrated
- Application fully functional with all Phase III capabilities preserved
- Validation completed and documented

### Required Observable Outcomes
- Running Minikube cluster with deployed application
- Healthy pods with proper resource allocation
- Accessible services with correct port mappings
- Functional chatbot accepting natural language input
- Successful demonstration of kubectl-ai and Kagent usage
- Clean installation, upgrade, and uninstallation via Helm

## Constraints

- Must strictly follow Phase IV constitution and specification
- Minikube only (no cloud clusters)
- Helm only (no raw kubectl apply)
- Docker Desktop required
- No CI/CD or production hardening
- No additional tools or frameworks

## Success Definition

A Claude Code agent reading this plan.md will be able to:
- Generate tasks.md immediately with clear, actionable items
- Deploy the AI Todo Chatbot on Minikube following step-by-step instructions
- Operate the cluster using AI tools with confidence
- Demonstrate cloud-native DevOps maturity during judging with concrete evidence