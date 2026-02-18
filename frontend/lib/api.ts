// HTTP API service for connecting to backend
import { ApiResponse, Task, CreateTaskData, UpdateTaskData } from './types';
import { httpApiService } from './httpApiService';

// Export the HTTP API service as the main apiService
export const apiService = httpApiService;

export default apiService;