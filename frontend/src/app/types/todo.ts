// src/app/types/todo.ts
export interface TagRead {
  id: number;
  name: string;
  created_at: string;
}

export interface TodoBase {
  title: string;
  description?: string;
  completed: boolean;
  priority: 'low' | 'medium' | 'high';
  due_date?: string; // ISO date string
}

export interface TodoRead extends TodoBase {
  id: number;
  created_at: string; // ISO date string
  updated_at: string; // ISO date string
  tags: TagRead[];
}

export interface TodoCreate extends TodoBase {
  tag_ids?: number[];
}

export interface TodoUpdate {
  title?: string;
  description?: string;
  completed?: boolean;
  priority?: 'low' | 'medium' | 'high';
  due_date?: string; // ISO date string
  tag_ids?: number[];
}