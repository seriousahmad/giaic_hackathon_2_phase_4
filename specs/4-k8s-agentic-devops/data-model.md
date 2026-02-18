# Data Model: Cloud-Native AI Todo Chatbot Deployment

## Key Entities for Cloud-Native Deployment

### Docker Images

**Description**: Containerized versions of the frontend and backend applications

**Fields**:
- `image_name`: String identifier for the Docker image (e.g., "todo-frontend", "todo-backend")
- `tag`: Version identifier for the image (e.g., "latest", "v1.0.0")
- `build_context`: Path to the directory containing the Dockerfile
- `dockerfile_path`: Path to the Dockerfile used for building
- `base_image`: Underlying base image (e.g., "node:18-alpine", "python:3.12-slim")
- `exposed_ports`: List of ports the container exposes
- `environment_variables`: List of required environment variables
- `entrypoint`: Command executed when container starts
- `created_at`: Timestamp of image creation
- `size`: Size of the built image in bytes

**Relationships**:
- Belongs to a specific service (frontend or backend)
- Referenced in Helm chart deployments
- Used in Minikube deployment manifests

### Helm Charts

**Description**: Declarative definitions of Kubernetes resources for application deployment

**Fields**:
- `chart_name`: Name of the Helm chart (e.g., "todo-chatbot")
- `version`: Semantic version of the chart (e.g., "1.0.0")
- `app_version`: Version of the application being deployed
- `description`: Brief description of the chart's purpose
- `keywords`: Tags for chart categorization
- `sources`: URLs to source code repositories
- `maintainers`: List of chart maintainers with contact information
- `icon`: URL to chart icon (optional)

**Relationships**:
- Contains templates for Deployments, Services, ConfigMaps, and Secrets
- References Docker Images for container specifications
- Configured through values.yaml files

### Kubernetes Deployments

**Description**: Pod specifications defining how frontend and backend services should run

**Fields**:
- `deployment_name`: Unique name for the deployment (e.g., "todo-frontend", "todo-backend")
- `replicas`: Number of pod instances to maintain
- `strategy`: Update strategy (e.g., RollingUpdate, Recreate)
- `selector`: Label selectors for identifying pods
- `template`: Pod template specification
- `containers`: List of container specifications
- `volumes`: Volume specifications for persistent storage
- `resource_limits`: CPU and memory limits for containers
- `resource_requests`: CPU and memory requests for containers

**Relationships**:
- Managed by Helm charts
- Controls Pod lifecycle
- Connected to Services for network exposure

### Kubernetes Services

**Description**: Network access points enabling communication with deployed applications

**Fields**:
- `service_name`: Name of the service (e.g., "todo-frontend-svc", "todo-backend-svc")
- `type`: Service type (ClusterIP, NodePort, LoadBalancer)
- `ports`: List of port mappings
- `selector`: Labels used to select pods
- `cluster_ip`: Internal cluster IP address (assigned by Kubernetes)
- `external_ips`: External IP addresses (for LoadBalancer services)

**Relationships**:
- Associated with specific Deployments
- Exposes applications to internal or external networks
- Referenced in ConfigMaps for service discovery

### ConfigMaps

**Description**: Configuration data injected into applications as environment variables

**Fields**:
- `configmap_name`: Unique identifier for the ConfigMap
- `data`: Key-value pairs of configuration data
- `immutable`: Whether the ConfigMap should be immutable
- `labels`: Metadata labels for organization
- `annotations`: Additional metadata annotations

**Relationships**:
- Mounted as volumes or environment variables in Pods
- Referenced in Deployment specifications
- Updated through Helm values

### Secrets

**Description**: Sensitive data securely injected into applications

**Fields**:
- `secret_name`: Unique identifier for the Secret
- `type`: Type of secret (Opaque, kubernetes.io/service-account-token, etc.)
- `data`: Base64-encoded key-value pairs of sensitive data
- `string_data`: Non-base64 encoded key-value pairs (automatically encoded)
- `immutable`: Whether the Secret should be immutable

**Relationships**:
- Mounted as volumes or environment variables in Pods
- Referenced in Deployment specifications
- Managed through Helm charts with secure handling

## External Entities (Preserved from Phase III)

### Todo Items (from Phase III)

**Description**: User task items managed through the AI chatbot

**Fields**:
- `id`: Unique identifier for the todo item
- `user_id`: Foreign key to user who owns the todo
- `title`: Title or description of the task
- `description`: Detailed description of the task (optional)
- `completed`: Boolean indicating task completion status
- `created_at`: Timestamp of todo creation
- `updated_at`: Timestamp of last update
- `due_date`: Optional deadline for the task

**Relationships**:
- Owned by a specific user
- Stored in external Neon PostgreSQL database
- Accessed through backend API endpoints

### Users (from Phase III)

**Description**: Authenticated users of the Todo Chatbot application

**Fields**:
- `id`: Unique identifier for the user
- `email`: User's email address (unique)
- `password_hash`: Hashed password for authentication
- `created_at`: Timestamp of user registration
- `last_login`: Timestamp of last successful login

**Relationships**:
- Own multiple Todo items
- Authenticated through BetterAuth
- Identified through JWT tokens in API requests

### Conversations (from Phase III)

**Description**: Chat conversation history between users and the AI assistant

**Fields**:
- `id`: Unique identifier for the conversation
- `user_id`: Foreign key to user who owns the conversation
- `created_at`: Timestamp of conversation creation
- `updated_at`: Timestamp of last activity

**Relationships**:
- Contain multiple Messages
- Owned by a specific user
- Persisted in external Neon PostgreSQL database

### Messages (from Phase III)

**Description**: Individual messages within chat conversations

**Fields**:
- `id`: Unique identifier for the message
- `conversation_id`: Foreign key to parent conversation
- `role`: Sender role ("user" or "assistant")
- `content`: Text content of the message
- `timestamp`: Timestamp of message creation
- `tool_calls`: JSON representation of AI tool invocations (optional)

**Relationships**:
- Belong to a specific Conversation
- May contain tool call information for AI operations
- Stored in external Neon PostgreSQL database