# Quick Start Guide: Cloud-Native AI Todo Chatbot Deployment

## Prerequisites

Before you begin, ensure you have the following tools installed:

1. **Docker Desktop** - For building and running container images
2. **Minikube** - Local Kubernetes cluster for deployment
3. **Helm** - Package manager for Kubernetes
4. **kubectl** - Kubernetes command-line tool
5. **kubectl-ai** - AI-assisted Kubernetes operations
6. **Kagent** - Cluster analysis and optimization tool
7. **Gordon (Docker AI Agent)** - Docker image optimization (optional but recommended)

## Environment Setup

1. **Start Minikube cluster**:
   ```bash
   minikube start
   ```

2. **Verify cluster status**:
   ```bash
   kubectl cluster-info
   ```

3. **Set up Docker environment**:
   ```bash
   eval $(minikube docker-env)
   ```

## Phase IV-A: Local Environment Preparation

1. **Verify tool installations**:
   ```bash
   docker --version
   minikube status
   helm version
   kubectl-ai --help
   kagent --help
   ```

2. **Test Gordon (Docker AI Agent) availability**:
   ```bash
   # If Gordon is available
   gordon --version

   # If not available, ensure fallback procedures are documented
   ```

## Phase IV-B: Backend Containerization

1. **Navigate to backend directory**:
   ```bash
   cd backend
   ```

2. **Build backend Docker image with Gordon guidance**:
   ```bash
   # With Gordon
   gordon build -t todo-backend:latest .

   # Without Gordon (fallback)
   docker build -t todo-backend:latest .
   ```

3. **Test backend container locally**:
   ```bash
   docker run -p 8000:8000 \
     -e COHERE_API_KEY="your-key" \
     -e DATABASE_URL="your-db-url" \
     -e BETTER_AUTH_SECRET="your-secret" \
     todo-backend:latest
   ```

## Phase IV-C: Frontend Containerization

1. **Navigate to frontend directory**:
   ```bash
   cd frontend
   ```

2. **Build frontend Docker image with Gordon guidance**:
   ```bash
   # With Gordon
   gordon build -t todo-frontend:latest .

   # Without Gordon (fallback)
   docker build -t todo-frontend:latest .
   ```

3. **Test frontend container locally**:
   ```bash
   docker run -p 3000:3000 \
     -e NEXT_PUBLIC_API_URL="http://localhost:8000" \
     todo-frontend:latest
   ```

## Phase IV-D: Helm Chart Generation

1. **Navigate to kubernetes directory**:
   ```bash
   cd kubernetes
   ```

2. **Create Helm chart structure**:
   ```bash
   helm create charts/todo-chatbot
   ```

3. **Customize chart templates**:
   - Update `values.yaml` with appropriate defaults
   - Modify `templates/deployment.yaml` for frontend and backend
   - Create `templates/service.yaml` for frontend and backend services

## Phase IV-E: Minikube Deployment

1. **Build images in Minikube Docker environment**:
   ```bash
   eval $(minikube docker-env)
   docker build -t todo-backend:latest ../backend
   docker build -t todo-frontend:latest ../frontend
   ```

2. **Deploy using Helm**:
   ```bash
   helm install todo-chatbot ./charts/todo-chatbot \
     --set backend.image.tag=latest \
     --set frontend.image.tag=latest
   ```

3. **Verify deployment**:
   ```bash
   kubectl get pods
   kubectl get services
   ```

## Phase IV-F: AI-Assisted Operations

1. **Use kubectl-ai for deployment operations**:
   ```bash
   kubectl-ai "deploy the todo backend with 2 replicas"
   kubectl-ai "scale the frontend to 3 replicas"
   kubectl-ai "diagnose why the backend pods are crashing"
   ```

2. **Use Kagent for cluster analysis**:
   ```bash
   kagent "analyze cluster health"
   kagent "suggest resource optimizations for the todo app"
   ```

## Phase IV-G: Validation and Demo

1. **Access the application**:
   ```bash
   minikube service todo-frontend-svc
   ```

2. **Verify end-to-end functionality**:
   - Open browser to the provided URL
   - Log in with BetterAuth credentials
   - Interact with the AI chatbot to manage todos
   - Verify all CRUD operations work correctly

3. **Run validation checks**:
   ```bash
   kubectl get pods -o wide
   kubectl logs -l app=todo-backend
   kubectl logs -l app=todo-frontend
   ```

## Common Commands for Judges

1. **View application status**:
   ```bash
   kubectl-ai "show me the status of the todo app"
   ```

2. **Scale the application**:
   ```bash
   kubectl-ai "scale the todo app to 5 backend replicas"
   ```

3. **Diagnose issues**:
   ```bash
   kubectl-ai "diagnose performance issues with the todo app"
   ```

4. **Analyze cluster**:
   ```bash
   kagent "analyze the todo app deployment"
   ```

## Cleanup

To remove the deployment:
```bash
helm uninstall todo-chatbot
```

To stop Minikube:
```bash
minikube stop
```

## Troubleshooting

1. **If pods fail to start**:
   ```bash
   kubectl-ai "diagnose failing pods in todo-chatbot deployment"
   ```

2. **If services are unreachable**:
   ```bash
   kubectl-ai "check service connectivity for todo-frontend-svc"
   ```

3. **If Gordon is unavailable**:
   - Follow documented fallback procedures for Docker optimization
   - Use standard Docker best practices

4. **If Helm deployment fails**:
   ```bash
   helm history todo-chatbot
   helm rollback todo-chatbot [REVISION]
   ```