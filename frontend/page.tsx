// src/app/page.tsx
import { TodoList } from './components/TodoList';
import { TodoForm } from './components/TodoForm';

export default function Home() {
  return (
    <div className="min-h-screen bg-gray-50 py-8">
      <div className="max-w-4xl mx-auto px-4">
        <h1 className="text-3xl font-bold text-gray-900 mb-8 text-center">Todo App</h1>
        <div className="bg-white rounded-lg shadow-md p-6 mb-8">
          <TodoForm />
        </div>
        <div className="bg-white rounded-lg shadow-md p-6">
          <TodoList />
        </div>
      </div>
    </div>
  );
}