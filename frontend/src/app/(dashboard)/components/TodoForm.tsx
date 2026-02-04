'use client';

import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Textarea } from '@/components/ui/textarea';
import { Card, CardContent, CardFooter, CardHeader, CardTitle } from '@/components/ui/card';
import { Checkbox } from '@/components/ui/checkbox';
import { Select, SelectTrigger, SelectValue, SelectContent, SelectItem } from '@/components/ui/select';

interface TodoFormProps {
  onAddTodo: (title: string, description?: string, priority?: 'low' | 'medium' | 'high', completed?: boolean) => void;
}

export const TodoForm: React.FC<TodoFormProps> = ({ onAddTodo }) => {
  const [title, setTitle] = useState('');
  const [description, setDescription] = useState('');
  const [priority, setPriority] = useState<'low' | 'medium' | 'high'>('medium');
  const [completed, setCompleted] = useState(false);
  const [error, setError] = useState('');

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();

    if (!title.trim()) {
      setError('Title is required');
      return;
    }

    onAddTodo(title, description, priority, completed);
    setTitle('');
    setDescription('');
    setPriority('medium');
    setCompleted(false);
    setError('');
  };

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.3 }}
    >
      <Card className="mb-6 bg-[#1E293B] border-[#334155]">
        <CardHeader>
          <CardTitle className="text-[#F8FAFC]">Add New Task</CardTitle>
        </CardHeader>
        <form onSubmit={handleSubmit}>
          <CardContent>
            {error && (
              <motion.div
                className="text-red-400 mb-4"
                initial={{ opacity: 0, x: -10 }}
                animate={{ opacity: 1, x: 0 }}
              >
                {error}
              </motion.div>
            )}
            <div className="space-y-4">
              <div>
                <label htmlFor="title" className="block text-sm font-medium text-[#94A3B8] mb-1">
                  Title *
                </label>
                <Input
                  id="title"
                  type="text"
                  placeholder="Task title..."
                  value={title}
                  onChange={(e) => setTitle(e.target.value)}
                  className="w-full bg-[#0F172A] border-[#334155] text-[#F8FAFC] placeholder:text-[#94A3B8]"
                />
              </div>

              <div>
                <label htmlFor="description" className="block text-sm font-medium text-[#94A3B8] mb-1">
                  Description
                </label>
                <Textarea
                  id="description"
                  placeholder="Task description (optional)..."
                  value={description}
                  onChange={(e) => setDescription(e.target.value)}
                  className="w-full bg-[#0F172A] border-[#334155] text-[#F8FAFC] placeholder:text-[#94A3B8]"
                />
              </div>

              <div className="grid grid-cols-2 gap-4">
                <div>
                  <label className="block text-sm font-medium text-[#94A3B8] mb-1">
                    Priority
                  </label>
                  <Select value={priority} onValueChange={(value: 'low' | 'medium' | 'high') => setPriority(value)}>
                    <SelectTrigger className="bg-[#0F172A] border-[#334155] text-[#F8FAFC]">
                      <SelectValue placeholder="Select priority" />
                    </SelectTrigger>
                    <SelectContent className="bg-[#1E293B] border-[#334155] text-[#F8FAFC]">
                      <SelectItem value="low" className="focus:bg-[#334155]">Low</SelectItem>
                      <SelectItem value="medium" className="focus:bg-[#334155]">Medium</SelectItem>
                      <SelectItem value="high" className="focus:bg-[#334155]">High</SelectItem>
                    </SelectContent>
                  </Select>
                </div>

                <div>
                  <label className="block text-sm font-medium text-[#94A3B8] mb-1">
                    Completed
                  </label>
                  <div className="flex items-center mt-1">
                    <Checkbox
                      id="completed"
                      checked={completed}
                      onCheckedChange={(checked) => setCompleted(!!checked)}
                      className="data-[state=checked]:bg-[#10B981] data-[state=checked]:text-white"
                    />
                    <label
                      htmlFor="completed"
                      className="ml-2 text-sm font-medium leading-none peer-disabled:cursor-not-allowed peer-disabled:opacity-70 text-[#94A3B8]"
                    >
                      Mark as completed
                    </label>
                  </div>
                </div>
              </div>
            </div>
          </CardContent>
          <CardFooter>
            <Button
              type="submit"
              className="w-full bg-[#3B82F6] hover:bg-[#2563EB] text-white"
              whileHover={{ scale: 1.02 }}
              whileTap={{ scale: 0.98 }}
            >
              Add Task
            </Button>
          </CardFooter>
        </form>
      </Card>
    </motion.div>
  );
};