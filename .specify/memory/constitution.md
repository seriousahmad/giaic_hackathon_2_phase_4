<!-- SYNC IMPACT REPORT:
Version change: 3.0.0 → 4.0.0 (major version bump - fundamental shift from AI chatbot integration to cloud-native deployment)
List of modified principles:
- AI-First Development → Cloud-First Development (renamed and redefined)
- Multi-User Security Isolation → Multi-User Security Isolation (preserved and extended for cloud-native context)
- Stateless Architecture → Immutable Infrastructure (renamed and redefined)
- Cohere AI Integration → Kubernetes Orchestration (renamed and redefined)
- MCP Tool Integration → Helm Package Management (renamed and redefined)
- Conversational Interface Design → Declarative Infrastructure (renamed and redefined)
Added sections: Docker & Containerization Constitution, Kubernetes Constitution, AI-Assisted DevOps Rules
Removed sections: MCP tools specifications, Cohere API adaptations (moved to application layer)
Templates requiring updates:
- .specify/templates/plan-template.md ✅ updated (Constitution Check section now references cloud-native principles)
- .specify/templates/spec-template.md ✅ updated (requirements now include containerization and Kubernetes deployment)
- .specify/templates/tasks-template.md ✅ updated (tasks now include Docker and Helm operations)
- .specify/templates/commands/sp.constitution.md ✅ updated (now references cloud-native deployment constitution)
Follow-up TODOs: None
-->

# Todo Chatbot – Hackathon Phase IV: Cloud-Native & Agentic DevOps Constitution

## Project Overview

Phase IV represents the cloud-native evolution of our AI Todo Chatbot application, transforming it from a locally-run application to a containerized, Kubernetes-deployed system. Building upon the solid foundation established in Phases I-III (secure full-stack web app with AI chatbot integration), this Phase IV focuses exclusively on packaging, deploying, operating, and validating the existing Phase III system in a Kubernetes environment using agentic tooling.

## Core Requirements

1. **Cloud-Native Deployment**: The application must be deployed to a local Kubernetes cluster using Minikube as the runtime environment.

2. **Containerization**: Both frontend and backend components must be containerized separately using Docker with deterministic, reproducible builds.

3. **Helm Chart Management**: All Kubernetes resources must be managed through Helm charts with proper separation of concerns between frontend and backend services.

4. **AI-Assisted DevOps**: Deployment operations must leverage AI-assisted DevOps tools (kubectl-ai, Kagent) for containerization, orchestration, and validation.

5. **Immutable Infrastructure**: Application containers must be immutable with all configuration injected via environment variables.

6. **External Database Persistence**: The database must remain external to the containerized application and accessed through service discovery.

## Cloud-Native Deployment Architecture

The deployment architecture separates concerns between frontend and backend services:

### Frontend Service
- Containerized Next.js application
- Exposed via Kubernetes Service
- Environment variables for API endpoint configuration
- Static asset serving optimized

### Backend Service
- Containerized FastAPI application with AI chatbot
- Exposed via Kubernetes Service
- Environment variables for database connection and Cohere API key
- Stateless operation with external database persistence

### Database Access
- External Neon PostgreSQL database
- Accessed through service discovery mechanisms
- Secure connection with proper authentication

## Containerization Requirements

Both frontend and backend must be containerized following these principles:

1. **Separate Images**: Frontend and backend must have separate Docker images
2. **Local Buildability**: Images must build successfully with Docker Desktop
3. **Docker AI Assistance**: Docker AI Agent (Gordon) must guide image creation and optimization
4. **Multi-stage Builds**: Optimize image sizes with multi-stage Dockerfiles
5. **Deterministic Builds**: Reproducible builds with pinned dependencies

## Kubernetes Orchestration Requirements

All Kubernetes resources must be managed declaratively through Helm charts:

1. **Minikube Runtime**: Only Minikube is allowed as the Kubernetes runtime
2. **Helm Charts**: All resources must be defined in Helm charts
3. **Service Definitions**: Clear separation between frontend and backend services
4. **Environment Injection**: All configuration through Kubernetes ConfigMaps and Secrets
5. **Health Checks**: Proper liveness and readiness probes for all pods
6. **Resource Limits**: Defined CPU and memory limits for all containers

## AI-Assisted DevOps Operations

DevOps operations must leverage AI tools while maintaining best practices:

1. **kubectl-ai Usage**: Deployment actions, scaling, and debugging through kubectl-ai
2. **Kagent Integration**: Cluster health analysis and resource optimization insights
3. **Agent Responsibility**: AI tools must assist, not bypass, Kubernetes best practices
4. **Observability**: Pods and services must be observable through AI-assisted tooling
5. **Validation**: Running system validation through AI-powered inspection

## Authentication and Security (Preserved from Phase III)

The application maintains JWT-based authentication using Better Auth for the Next.js frontend, with tokens verified by FastAPI middleware on the backend. The shared BETTER_AUTH_SECRET ensures secure token validation across services. All operations enforce user isolation through the user_id extracted from JWT tokens.

Security requirements:
- All API endpoints require valid JWT tokens with user_id extraction
- Database queries must include user_id filters for proper isolation
- Conversation history is isolated by user_id to prevent cross-user access
- Task operations are validated against user ownership before execution
- All AI interactions maintain user session context for security

## Non-Functional Requirements

- **Reproducible Deployment**: Deterministic deployment process with clean teardown and redeployment
- **Declarative Resources**: All Kubernetes resources defined declaratively through Helm
- **Service Separation**: Clear separation between frontend and backend services
- **Pod Observability**: Observable pod and service health through kubectl-ai
- **Clean Teardown**: Ability to cleanly uninstall and reinstall via Helm charts
- **Agentic Excellence**: Demonstrate agentic DevOps excellence through tool usage

## Technology Stack and Tools

### Containerization Layer
- Docker (Docker Desktop)
- Docker AI Agent (Gordon) for image creation guidance
- Multi-stage Dockerfiles for optimization

### Orchestration Layer
- Kubernetes (Minikube)
- Helm Charts for package management
- kubectl-ai for AI-assisted operations
- Kagent for cluster analysis

### Application Layer (Preserved from Phase III)
- Next.js 15 (App Router) - Frontend
- Python 3.12+ with FastAPI - Backend
- SQLModel with Neon PostgreSQL - Database
- PyJWT for authentication
- Cohere API for AI processing
- MCP SDK for tool integration

### Development & Infrastructure
- Claude Code for agentic development
- Spec-Kit Plus for specification management
- Git for version control

### Testing & Quality
- Jest (frontend)
- pytest (backend)
- Playwright (e2e)

## Development Workflow

The agentic development stack follows this sequence: constitution → specifications → plans → agents/skills → implementation → testing → iteration. All development must be performed without manual coding, using Claude Code agents exclusively. Each step must be documented with Prompt History Records.

1. Create detailed specifications in `specs/` directory for cloud-native deployment
2. Generate implementation plans using `/sp.plan` for containerization and Kubernetes deployment
3. Execute implementation via agent tasks using `/sp.implement` for Docker and Helm operations
4. Validate container builds and Kubernetes deployments
5. Test and validate end-to-end functionality on Minikube
6. Iterate based on validation feedback

## Monorepo Updates for Cloud-Native Deployment

The monorepo structure expands to accommodate cloud-native deployment:

```
TodoChatbotCloudNative/
├── .specify/
│   ├── memory/constitution.md
│   ├── templates/
│   │   ├── spec-template.md
│   │   ├── plan-template.md
│   │   └── tasks-template.md
│   └── config.yaml
├── specs/
│   ├── features/
│   │   ├── auth/
│   │   ├── todo/
│   │   ├── chatbot/
│   │   └── deployment/
│   ├── api/
│   ├── database/
│   └── ui/
├── frontend/
│   ├── app/
│   ├── components/
│   ├── lib/
│   ├── public/
│   └── Dockerfile
├── backend/
│   ├── app/
│   ├── models/
│   │   ├── todo_models.py
│   │   ├── chat_models.py
│   │   └── conversation_models.py
│   ├── api/
│   │   ├── todo_routes.py
│   │   ├── chat_routes.py
│   │   └── kubernetes_routes.py
│   ├── tests/
│   └── Dockerfile
├── kubernetes/
│   ├── charts/
│   │   ├── frontend/
│   │   └── backend/
│   ├── manifests/
│   └── scripts/
├── .claude/
│   └── agents/
├── .specify/
│   └── memory/
├── history/
│   ├── prompts/
│   └── adr/
├── docker-compose.yml
├── CLAUDE.md
└── README.md
```

## Docker & Containerization Constitution

Frontend and backend must be containerized following these principles:

1. **Separate Containerization**: Frontend and backend must be containerized separately
2. **Local Build Capability**: Images must be buildable locally via Docker Desktop
3. **Docker AI Agent (Gordon) Usage**:
   - Image creation guidance
   - Build optimization
   - Runtime validation
4. **Fallback Procedures**: If Gordon is unavailable, agents may:
   - Use standard Docker CLI
   - Generate Docker commands via Claude Code
5. **Multi-stage Optimization**: Use multi-stage builds to minimize image size
6. **Deterministic Builds**: Ensure reproducible builds with pinned dependencies

## Kubernetes Constitution

Minikube is the only allowed Kubernetes runtime with these requirements:

1. **Declarative Resources**: All Kubernetes resources must be declarative
2. **Helm Management**: All resources must be Helm-managed
3. **Helm Chart Requirements**: Charts must define:
   - Deployments
   - Services
   - Environment variables through ConfigMaps/Secrets
4. **No Raw YAML**: No raw kubectl apply -f YAML outside Helm charts
5. **Service Separation**: Clear separation between frontend and backend services
6. **Health Monitoring**: Proper liveness and readiness probes

## AI-Assisted DevOps Rules

AI tools must enhance but not replace Kubernetes best practices:

1. **kubectl-ai Usage**:
   - Deployment actions
   - Scaling operations
   - Debugging pod failures
2. **Kagent Usage**:
   - Cluster health analysis
   - Resource optimization insights
3. **Best Practice Adherence**: AI tools must assist, not bypass, Kubernetes best practices
4. **Observability**: Pods and services must be observable through AI tooling
5. **Validation**: Running system validation through AI-powered inspection

## Architectural Principles

1. **Immutable Containers**: Application containers are immutable
2. **Environment Injection**: Configuration is injected via environment variables
3. **Kubernetes as Runtime Truth**: Kubernetes is treated as the source of runtime truth
4. **No Internal State**: No application state stored inside containers
5. **External Database**: Database remains external (Neon PostgreSQL)
6. **Declarative Infrastructure**: All infrastructure defined declaratively through Helm

## Agent Responsibilities

Agents must treat this constitution as the highest authority:

1. **Constitution Authority**: Treat this document as the highest authority
2. **No Infrastructure Tool Introduction**: Do not introduce new infrastructure tools
3. **No Application Logic Changes**: Do not change application logic
4. **Helm/Kubernetes Abstraction Compliance**: Do not bypass Helm or Kubernetes abstractions
5. **Conservative Ambiguity Resolution**: Resolve ambiguities in favor of:
   - Simplicity
   - Reproducibility
   - Transparency for judges

## Deliverables and Success Criteria

Phase IV is successful if:

1. **Minikube Deployment**: The Todo Chatbot runs end-to-end on Minikube
2. **Service Communication**: Frontend and backend communicate correctly inside the cluster
3. **Functionality Preservation**: Users can create and update Todos via natural language
4. **Pod Observability**: Pods are observable and manageable via kubectl-ai
5. **Helm Management**: Helm charts can install, upgrade, and uninstall the system cleanly
6. **Agentic Excellence**: The entire process demonstrates agentic DevOps excellence

## Governance

This constitution supersedes all other development practices for Phase IV. All amendments require explicit documentation, approval, and migration planning. All pull requests and code reviews must verify compliance with these principles. All development must be traceable through Prompt History Records in the `history/prompts/` directory.

**Version**: 4.0.0 | **Ratified**: 2026-02-15 | **Last Amended**: 2026-02-15