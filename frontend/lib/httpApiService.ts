// HTTP API service for connecting to the backend
import { ApiResponse, Task, CreateTaskData, UpdateTaskData } from './types';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000/api/v1';

// Helper function to get auth token from localStorage or cookies
const getAuthToken = (): string | null => {
  if (typeof window !== 'undefined') {
    return localStorage.getItem('access_token');
  }
  return null;
};

// Helper function to add auth headers to requests
const getAuthHeaders = (): HeadersInit => {
  const token = getAuthToken();
  const headers: HeadersInit = {
    'Content-Type': 'application/json',
  };

  if (token) {
    headers['Authorization'] = `Bearer ${token}`;
  }

  return headers;
};

// Helper function to handle API responses
const handleResponse = async <T>(response: Response): Promise<ApiResponse<T>> => {
  if (!response.ok) {
    const errorData = await response.json().catch(() => ({}));
    return {
      success: false,
      error: errorData.detail || `HTTP error! status: ${response.status}`,
      message: errorData.message || 'An error occurred'
    };
  }

  if (response.status === 204) {
    // No content response
    return { success: true } as ApiResponse<T>;
  }

  try {
    const data = await response.json();
    return { success: true, data };
  } catch (e) {
    // Some successful responses might not have JSON body
    return { success: true } as ApiResponse<T>;
  }
};

// HTTP API service functions
export const httpApiService = {
  // Authentication endpoints
  auth: {
    async login(email: string, password: string): Promise<ApiResponse<{user: any, token: string}>> {
      try {
        console.log(`Sending login request to: ${API_BASE_URL}/auth/login`);
        console.log(`Request payload:`, { email }); // Don't log password for security

        const response = await fetch(`${API_BASE_URL}/auth/login`, {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
          },
          body: JSON.stringify({ email, password }),
        });

        console.log(`Login response status: ${response.status}`);

        const responseText = await response.text();
        console.log(`Raw login response:`, responseText);

        let responseData;
        try {
          responseData = JSON.parse(responseText);
        } catch (e) {
          console.error('Failed to parse login response as JSON:', e);
          return {
            success: false,
            error: `Invalid JSON response: ${responseText.substring(0, 100)}`,
            message: 'Login failed - invalid response format'
          };
        }

        if (!response.ok) {
          console.error('Login request failed:', responseData);
          return {
            success: false,
            error: responseData.detail || `HTTP error! status: ${response.status}`,
            message: responseData.message || 'Login failed'
          };
        }

        if (responseData.success && responseData.data) {
          // Extract user and token from the nested data structure
          const userData = responseData.data.user || {};
          const token = responseData.data.token;

          console.log('Login successful, received user data:', userData);

          // Store the token for future requests
          if (typeof window !== 'undefined' && token) {
            localStorage.setItem('access_token', token);
          }

          return {
            success: true,
            data: {
              user: userData,
              token: token
            }
          };
        } else {
          console.error('Login response format invalid:', responseData);
          return {
            success: false,
            error: 'Invalid response format',
            message: 'Login failed'
          };
        }
      } catch (error: any) {
        console.error('Login error:', error);
        return {
          success: false,
          error: error.message || 'Network error during login',
          message: 'Login failed'
        };
      }
    },

    async register(email: string, password: string, name: string): Promise<ApiResponse<{user: any, token: string}>> {
      try {
        console.log(`Sending registration request to: ${API_BASE_URL}/auth/register`);
        console.log(`Request payload:`, { email, name }); // Don't log password for security

        const response = await fetch(`${API_BASE_URL}/auth/register`, {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
          },
          body: JSON.stringify({ email, password, name }),
        });

        console.log(`Response status: ${response.status}`);

        const responseText = await response.text();
        console.log(`Raw response:`, responseText);

        let responseData;
        try {
          responseData = JSON.parse(responseText);
        } catch (e) {
          console.error('Failed to parse response as JSON:', e);
          return {
            success: false,
            error: `Invalid JSON response: ${responseText.substring(0, 100)}`,
            message: 'Registration failed - invalid response format'
          };
        }

        if (!response.ok) {
          console.error('Registration request failed:', responseData);
          return {
            success: false,
            error: responseData.detail || `HTTP error! status: ${response.status}`,
            message: responseData.message || 'Registration failed'
          };
        }

        if (responseData.success && responseData.data) {
          // Extract user and token from the nested data structure
          const userData = responseData.data.user || {};
          const token = responseData.data.token;

          console.log('Registration successful, received user data:', userData);

          // Store the token for future requests
          if (typeof window !== 'undefined' && token) {
            localStorage.setItem('access_token', token);
          }

          return {
            success: true,
            data: {
              user: userData,
              token: token
            }
          };
        } else {
          console.error('Registration response format invalid:', responseData);
          return {
            success: false,
            error: 'Invalid response format',
            message: 'Registration failed'
          };
        }
      } catch (error: any) {
        console.error('Registration error:', error);
        return {
          success: false,
          error: error.message || 'Network error during registration',
          message: 'Registration failed'
        };
      }
    },

    async logout(): Promise<ApiResponse<void>> {
      try {
        // Clear the stored token
        if (typeof window !== 'undefined') {
          localStorage.removeItem('access_token');
        }
        return { success: true };
      } catch (error: any) {
        return {
          success: false,
          error: error.message || 'Error during logout',
          message: 'Logout failed'
        };
      }
    },

    async getProfile(): Promise<ApiResponse<any>> {
      try {
        const response = await fetch(`${API_BASE_URL}/users/me`, {
          method: 'GET',
          headers: getAuthHeaders(),
        });

        return await handleResponse<any>(response);
      } catch (error: any) {
        return {
          success: false,
          error: error.message || 'Network error during profile fetch',
          message: 'Failed to fetch profile'
        };
      }
    },
  },

  // Task endpoints using HTTP calls to backend
  tasks: {
    async getAll(): Promise<ApiResponse<Task[]>> {
      try {
        const response = await fetch(`${API_BASE_URL}/todos`, {
          method: 'GET',
          headers: getAuthHeaders(),
        });

        if (!response.ok) {
          const errorData = await response.json().catch(() => ({}));
          return {
            success: false,
            error: errorData.detail || `HTTP error! status: ${response.status}`,
            message: errorData.message || 'Failed to load tasks'
          };
        }

        const responseData = await response.json();

        // The backend returns todos wrapped in a data object with a 'todos' array
        if (responseData.success && responseData.data && Array.isArray(responseData.data.todos)) {
          // Transform backend todo objects to match frontend Task interface
          const transformedTodos = responseData.data.todos.map((todo: any) => ({
            id: todo.id.toString(), // Convert to string to handle UUIDs
            title: todo.title,
            description: todo.description || '',
            completed: todo.completed,
            priority: todo.priority || 'Medium', // Default priority
            tags: todo.tags || [],
            dueDate: todo.due_date ? new Date(todo.due_date) : undefined,
            recurrence: todo.recurrence_pattern || null,
            createdAt: new Date(todo.created_at),
            updatedAt: new Date(todo.updated_at),
          }));

          return { success: true, data: transformedTodos };
        } else {
          return { success: false, error: 'Invalid response format', message: 'Failed to load tasks' };
        }
      } catch (error: any) {
        return {
          success: false,
          error: error.message || 'Network error during fetch',
          message: 'Failed to load tasks'
        };
      }
    },

    async getById(id: string): Promise<ApiResponse<Task>> {
      try {
        const response = await fetch(`${API_BASE_URL}/todos/${id}`, {
          method: 'GET',
          headers: getAuthHeaders(),
        });

        if (!response.ok) {
          const errorData = await response.json().catch(() => ({}));
          return {
            success: false,
            error: errorData.detail || `HTTP error! status: ${response.status}`,
            message: errorData.message || 'Failed to load task'
          };
        }

        const responseData = await response.json();

        // The backend returns a single todo object in the data property
        if (responseData.success && responseData.data && responseData.data.todo) {
          const todo = responseData.data.todo;

          // Transform backend todo object to match frontend Task interface
          const transformedTodo = {
            id: todo.id.toString(), // Convert to string to handle UUIDs
            title: todo.title,
            description: todo.description || '',
            completed: todo.completed,
            priority: todo.priority || 'Medium',
            tags: todo.tags || [],
            dueDate: todo.due_date ? new Date(todo.due_date) : undefined,
            recurrence: todo.recurrence_pattern || null,
            createdAt: new Date(todo.created_at),
            updatedAt: new Date(todo.updated_at),
          };

          return { success: true, data: transformedTodo };
        } else {
          return { success: false, error: 'Invalid response format', message: 'Failed to load task' };
        }
      } catch (error: any) {
        return {
          success: false,
          error: error.message || 'Network error during fetch',
          message: 'Failed to load task'
        };
      }
    },

    async create(taskData: CreateTaskData): Promise<ApiResponse<Task>> {
      try {
        const response = await fetch(`${API_BASE_URL}/todos`, {
          method: 'POST',
          headers: getAuthHeaders(),
          body: JSON.stringify({
            title: taskData.title,
            description: taskData.description,
            completed: false, // New tasks are not completed by default
            priority: taskData.priority || 'Medium',
            tags: taskData.tags || [],
            due_date: taskData.dueDate ? new Date(taskData.dueDate).toISOString() : null,
            recurrence_pattern: taskData.recurrence || null
          }),
        });

        if (!response.ok) {
          const errorData = await response.json().catch(() => ({}));
          return {
            success: false,
            error: errorData.detail || `HTTP error! status: ${response.status}`,
            message: errorData.message || 'Failed to create task'
          };
        }

        const responseData = await response.json();

        // The backend returns a single todo object in the data property
        if (responseData.success && responseData.data && responseData.data.todo) {
          const todo = responseData.data.todo;

          // Transform backend todo object to match frontend Task interface
          const transformedTodo = {
            id: todo.id.toString(), // Convert to string to handle UUIDs
            title: todo.title,
            description: todo.description || '',
            completed: todo.completed,
            priority: todo.priority || 'Medium',
            tags: todo.tags || [],
            dueDate: todo.due_date ? new Date(todo.due_date) : undefined,
            recurrence: todo.recurrence_pattern || null,
            createdAt: new Date(todo.created_at),
            updatedAt: new Date(todo.updated_at),
          };

          return { success: true, data: transformedTodo };
        } else {
          return { success: false, error: 'Invalid response format', message: 'Failed to create task' };
        }
      } catch (error: any) {
        return {
          success: false,
          error: error.message || 'Network error during create',
          message: 'Failed to create task'
        };
      }
    },

    async update(id: string, taskData: UpdateTaskData): Promise<ApiResponse<Task>> {
      try {
        const response = await fetch(`${API_BASE_URL}/todos/${id}`, {
          method: 'PUT',
          headers: getAuthHeaders(),
          body: JSON.stringify({
            title: taskData.title,
            description: taskData.description,
            completed: taskData.completed
          }),
        });

        if (!response.ok) {
          const errorData = await response.json().catch(() => ({}));
          return {
            success: false,
            error: errorData.detail || `HTTP error! status: ${response.status}`,
            message: errorData.message || 'Failed to update task'
          };
        }

        const responseData = await response.json();

        // The backend returns a single todo object in the data property
        if (responseData.success && responseData.data && responseData.data.todo) {
          const todo = responseData.data.todo;

          // Transform backend todo object to match frontend Task interface
          const transformedTodo = {
            id: todo.id.toString(), // Convert to string to handle UUIDs
            title: todo.title,
            description: todo.description || '',
            completed: todo.completed,
            priority: todo.priority || 'Medium',
            tags: todo.tags || [],
            dueDate: todo.due_date ? new Date(todo.due_date) : undefined,
            recurrence: todo.recurrence_pattern || null,
            createdAt: new Date(todo.created_at),
            updatedAt: new Date(todo.updated_at),
          };

          return { success: true, data: transformedTodo };
        } else {
          return { success: false, error: 'Invalid response format', message: 'Failed to update task' };
        }
      } catch (error: any) {
        return {
          success: false,
          error: error.message || 'Network error during update',
          message: 'Failed to update task'
        };
      }
    },

    async delete(id: string): Promise<ApiResponse<void>> {
      try {
        const response = await fetch(`${API_BASE_URL}/todos/${id}`, {
          method: 'DELETE',
          headers: getAuthHeaders(),
        });

        if (!response.ok) {
          const errorData = await response.json().catch(() => ({}));
          return {
            success: false,
            error: errorData.detail || `HTTP error! status: ${response.status}`,
            message: errorData.message || 'Failed to delete task'
          };
        }

        // For DELETE, the backend may return a success response or just status 204
        const responseText = await response.text();
        try {
          const responseData = JSON.parse(responseText);

          if (responseData.success) {
            return { success: true };
          } else {
            return { success: false, error: 'Delete operation failed', message: 'Failed to delete task' };
          }
        } catch (e) {
          // If response is empty (status 204), consider it successful
          if (response.status === 204 || response.status === 200) {
            return { success: true };
          } else {
            return { success: false, error: 'Invalid response format', message: 'Failed to delete task' };
          }
        }
      } catch (error: any) {
        return {
          success: false,
          error: error.message || 'Network error during delete',
          message: 'Failed to delete task'
        };
      }
    },

    async toggleComplete(id: string, completed: boolean): Promise<ApiResponse<Task>> {
      try {
        const response = await fetch(`${API_BASE_URL}/todos/${id}`, {
          method: 'PUT',
          headers: getAuthHeaders(),
          body: JSON.stringify({
            completed: completed
          }),
        });

        if (!response.ok) {
          const errorData = await response.json().catch(() => ({}));
          return {
            success: false,
            error: errorData.detail || `HTTP error! status: ${response.status}`,
            message: errorData.message || 'Failed to update task status'
          };
        }

        const responseData = await response.json();

        // The backend returns a single todo object in the data property
        if (responseData.success && responseData.data && responseData.data.todo) {
          const todo = responseData.data.todo;

          // Transform backend todo object to match frontend Task interface
          const transformedTodo = {
            id: todo.id.toString(), // Convert to string to handle UUIDs
            title: todo.title,
            description: todo.description || '',
            completed: todo.completed,
            priority: todo.priority || 'Medium',
            tags: todo.tags || [],
            dueDate: todo.due_date ? new Date(todo.due_date) : undefined,
            recurrence: todo.recurrence_pattern || null,
            createdAt: new Date(todo.created_at),
            updatedAt: new Date(todo.updated_at),
          };

          return { success: true, data: transformedTodo };
        } else {
          return { success: false, error: 'Invalid response format', message: 'Failed to update task status' };
        }
      } catch (error: any) {
        return {
          success: false,
          error: error.message || 'Network error during toggle',
          message: 'Failed to update task status'
        };
      }
    },
  },
};

export default httpApiService;