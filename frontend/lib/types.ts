// TypeScript types based on the data model specification

export enum Priority {
  HIGH = 'High',
  MEDIUM = 'Medium',
  LOW = 'Low',
}

export enum Recurrence {
  DAILY = 'daily',
  WEEKLY = 'weekly',
  MONTHLY = 'monthly',
}

export type RecurrencePattern = Recurrence | null;

export interface Task {
  id: string; // Using string to accommodate UUIDs from backend
  title: string;
  description?: string | null;
  completed: boolean;
  priority: Priority;
  tags: string[];
  dueDate?: Date | null;
  recurrence: RecurrencePattern;
  createdAt: Date;
  updatedAt: Date;
}

// Task creation DTO (without auto-generated fields)
export interface CreateTaskData {
  title: string;
  description?: string;
  priority?: Priority;
  tags?: string[];
  dueDate?: Date;
  recurrence?: RecurrencePattern;
}

// Task ID type for consistency
export type TaskId = string;

// Task update DTO (partial fields)
export interface UpdateTaskData {
  title?: string;
  description?: string;
  completed?: boolean;
  priority?: Priority;
  tags?: string[];
  dueDate?: Date | null;
  recurrence?: RecurrencePattern;
}

// Task filter options
export interface TaskFilter {
  completed?: boolean;
  priority?: Priority;
  tags?: string[];
  search?: string; // For searching in title/description
}

// Task sort options
export interface TaskSort {
  field: 'createdAt' | 'updatedAt' | 'dueDate' | 'priority' | 'title';
  direction: 'asc' | 'desc';
}


// API response structure
export interface ApiResponse<T> {
  success: boolean;
  data?: T;
  error?: string;
  message?: string;
}