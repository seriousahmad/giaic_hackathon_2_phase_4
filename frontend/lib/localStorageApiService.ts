// Local storage API service utilities
import { ApiResponse, Task, CreateTaskData, UpdateTaskData } from './types';
import {
  getAllTasks,
  getTaskById,
  createTask,
  updateTask,
  deleteTask,
  toggleTaskCompletion,
  clearAllTasks,
  loadTasks
} from './localStorageUtils';

// Local API service functions
export const localStorageApiService = {
  // Task endpoints using local storage
  tasks: {
    async getAll(): Promise<ApiResponse<Task[]>> {
      try {
        const tasks = getAllTasks();
        return { success: true, data: tasks };
      } catch (error) {
        return { success: false, error: 'Failed to load tasks' };
      }
    },

    async getById(id: string): Promise<ApiResponse<Task>> {
      try {
        const task = getTaskById(id);
        if (!task) {
          return { success: false, error: 'Task not found' };
        }
        return { success: true, data: task };
      } catch (error) {
        return { success: false, error: 'Failed to load task' };
      }
    },

    async create(taskData: CreateTaskData): Promise<ApiResponse<Task>> {
      try {
        const newTask = createTask(taskData);
        return { success: true, data: newTask };
      } catch (error) {
        return { success: false, error: 'Failed to create task' };
      }
    },

    async update(id: string, taskData: UpdateTaskData): Promise<ApiResponse<Task>> {
      try {
        const updatedTask = updateTask(id, taskData);
        if (!updatedTask) {
          return { success: false, error: 'Task not found' };
        }
        return { success: true, data: updatedTask };
      } catch (error) {
        return { success: false, error: 'Failed to update task' };
      }
    },

    async delete(id: string): Promise<ApiResponse<void>> {
      try {
        const success = deleteTask(id);
        if (!success) {
          return { success: false, error: 'Task not found' };
        }
        return { success: true };
      } catch (error) {
        return { success: false, error: 'Failed to delete task' };
      }
    },

    async toggleComplete(id: string, completed: boolean): Promise<ApiResponse<Task>> {
      try {
        const updatedTask = toggleTaskCompletion(id, completed);
        if (!updatedTask) {
          return { success: false, error: 'Task not found' };
        }
        return { success: true, data: updatedTask };
      } catch (error) {
        return { success: false, error: 'Failed to toggle task completion' };
      }
    },
  },
};

export default localStorageApiService;