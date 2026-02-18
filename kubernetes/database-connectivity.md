# External Neon PostgreSQL Database Connectivity

## Overview
The Todo Chatbot application connects to an external Neon PostgreSQL database hosted outside the Kubernetes cluster. This approach maintains data persistence separate from the containerized application.

## Connection Approach
1. **Database URL**: The DATABASE_URL environment variable will contain the connection string to the external Neon PostgreSQL database
2. **Network Access**: The external database must be accessible from the Kubernetes cluster nodes
3. **Firewall Rules**: Appropriate firewall rules must be configured to allow connections from the cluster to the database

## Kubernetes Implementation
1. **Secrets**: Database credentials will be stored as Kubernetes Secrets
2. **Environment Variables**: The DATABASE_URL will be injected as an environment variable via ConfigMaps/Secrets
3. **Connection Pooling**: The application handles connection pooling internally

## Security Considerations
1. **TLS Encryption**: All database connections should use TLS encryption
2. **Credential Rotation**: Database credentials should be rotated regularly
3. **Least Privilege**: Database user should have minimal required permissions

## Testing Connectivity
Once the Minikube cluster is properly configured, we can test connectivity by:
1. Creating a test pod with PostgreSQL client tools
2. Attempting to connect to the external database using the DATABASE_URL
3. Verifying that the connection is successful and secure