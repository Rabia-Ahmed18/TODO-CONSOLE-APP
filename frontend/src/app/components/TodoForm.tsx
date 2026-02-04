"use client";

// src/app/components/TodoForm.tsx
import React, { useState, useEffect } from 'react';
import { useTodos } from '../hooks/useTodos';
import { todoApi } from '../lib/api';
import { TagRead } from '../types/todo';

export const TodoForm: React.FC = () => {
  const { addTodo } = useTodos();
  const [title, setTitle] = useState('');
  const [description, setDescription] = useState('');
  const [priority, setPriority] = useState<'low' | 'medium' | 'high'>('medium');
  const [dueDate, setDueDate] = useState<string>('');
  const [selectedTagIds, setSelectedTagIds] = useState<number[]>([]);
  const [allTags, setAllTags] = useState<TagRead[]>([]);
  const [newTag, setNewTag] = useState('');
  const [showTagInput, setShowTagInput] = useState(false);

  // Load all tags on component mount
  useEffect(() => {
    const fetchTags = async () => {
      try {
        const response: any = await todoApi.getTags();
        // The API response format might be different than expected
        // Adjust based on actual API response
        setAllTags(response.data || []);
      } catch (error) {
        console.error('Error fetching tags:', error);
        // Optionally show a user-friendly message
        alert(`Failed to load tags: ${(error as Error).message}`);
      }
    };

    fetchTags();
  }, []);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();

    // Create a new todo object
    const newTodo = {
      title,
      description: description || undefined,
      completed: false,
      priority,
      due_date: dueDate || undefined,
      tag_ids: selectedTagIds
    };

    // Add the todo
    await addTodo(newTodo);

    // Reset the form
    setTitle('');
    setDescription('');
    setPriority('medium');
    setDueDate('');
    setSelectedTagIds([]);
  };

  const handleTagToggle = (tagId: number) => {
    if (selectedTagIds.includes(tagId)) {
      setSelectedTagIds(selectedTagIds.filter(id => id !== tagId));
    } else {
      setSelectedTagIds([...selectedTagIds, tagId]);
    }
  };

  const handleCreateTag = async () => {
    if (newTag.trim() === '') return;

    try {
      const createdTag: any = await todoApi.createTag(newTag.trim());
      // The API response format might be different than expected
      // Adjust based on actual API response
      setAllTags([...allTags, createdTag.data]);
      setNewTag('');
      setShowTagInput(false);
    } catch (error) {
      console.error('Error creating tag:', error);
    }
  };

  return (
    <form onSubmit={handleSubmit} className="space-y-4">
      <div>
        <label htmlFor="title" className="block text-sm font-medium text-gray-700">
          Title *
        </label>
        <input
          type="text"
          id="title"
          value={title}
          onChange={(e) => setTitle(e.target.value)}
          required
          className="mt-1 block w-full border border-gray-300 rounded-md px-3 py-2 shadow-sm focus:outline-none focus:ring-blue-500 focus:border-blue-500"
        />
      </div>

      <div>
        <label htmlFor="description" className="block text-sm font-medium text-gray-700">
          Description
        </label>
        <textarea
          id="description"
          value={description}
          onChange={(e) => setDescription(e.target.value)}
          className="mt-1 block w-full border border-gray-300 rounded-md px-3 py-2 shadow-sm focus:outline-none focus:ring-blue-500 focus:border-blue-500"
          rows={3}
        />
      </div>

      <div className="grid grid-cols-2 gap-4">
        <div>
          <label htmlFor="priority" className="block text-sm font-medium text-gray-700">
            Priority
          </label>
          <select
            id="priority"
            value={priority}
            onChange={(e) => setPriority(e.target.value as 'low' | 'medium' | 'high')}
            className="mt-1 block w-full border border-gray-300 rounded-md px-3 py-2 shadow-sm focus:outline-none focus:ring-blue-500 focus:border-blue-500"
          >
            <option value="low">Low</option>
            <option value="medium">Medium</option>
            <option value="high">High</option>
          </select>
        </div>

        <div>
          <label htmlFor="dueDate" className="block text-sm font-medium text-gray-700">
            Due Date
          </label>
          <input
            type="date"
            id="dueDate"
            value={dueDate}
            onChange={(e) => setDueDate(e.target.value)}
            className="mt-1 block w-full border border-gray-300 rounded-md px-3 py-2 shadow-sm focus:outline-none focus:ring-blue-500 focus:border-blue-500"
          />
        </div>
      </div>

      <div>
        <div className="flex justify-between items-center">
          <label className="block text-sm font-medium text-gray-700">
            Tags
          </label>
          <button
            type="button"
            onClick={() => setShowTagInput(!showTagInput)}
            className="text-sm text-blue-600 hover:text-blue-800"
          >
            {showTagInput ? 'Cancel' : '+ Add Tag'}
          </button>
        </div>

        {showTagInput && (
          <div className="mt-2 flex">
            <input
              type="text"
              value={newTag}
              onChange={(e) => setNewTag(e.target.value)}
              placeholder="New tag name"
              className="flex-1 border border-gray-300 rounded-l-md px-3 py-1 focus:outline-none focus:ring-blue-500 focus:border-blue-500"
            />
            <button
              type="button"
              onClick={handleCreateTag}
              className="bg-blue-600 text-white px-3 py-1 rounded-r-md hover:bg-blue-700"
            >
              Add
            </button>
          </div>
        )}

        <div className="mt-2 flex flex-wrap gap-2">
          {allTags.map(tag => (
            <button
              key={tag.id}
              type="button"
              onClick={() => handleTagToggle(tag.id)}
              className={`px-3 py-1 rounded-full text-sm ${
                selectedTagIds.includes(tag.id)
                  ? 'bg-blue-600 text-white'
                  : 'bg-gray-200 text-gray-800 hover:bg-gray-300'
              }`}
            >
              {tag.name}
            </button>
          ))}
        </div>
      </div>

      <button
        type="submit"
        className="w-full bg-blue-600 text-white py-2 px-4 rounded-md hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500"
      >
        Add Todo
      </button>
    </form>
  );
};

