// src/app/components/TodoList.tsx
import React from 'react';
import { TodoRead } from '../../types/todo';
import { TodoItem } from './TodoItem';
import { useTodos } from '../../hooks/useTodos';
import { TodoFilter } from './TodoFilter';
import { TodoSort } from './TodoSort';

export const TodoList: React.FC = () => {
  const { 
    todos, 
    toggleTodo, 
    deleteTodo, 
    updateTodo,
    filter,
    setFilter,
    sort,
    setSort,
    searchTerm,
    setSearchTerm,
    pagination,
    setPagination,
    loading
  } = useTodos();

  const handleEdit = (todo: TodoRead) => {
    // For now, just update the todo with the same values
    // In a real implementation, this would open an edit form
    updateTodo(todo.id, todo);
  };

  const handlePageChange = (newPage: number) => {
    if (newPage >= 1 && newPage <= pagination.total_pages) {
      setPagination(prev => ({ ...prev, page: newPage }));
    }
  };

  const handleLimitChange = (newLimit: number) => {
    setPagination(prev => ({ ...prev, limit: newLimit, page: 1 }));
  };

  return (
    <div>
      <div className="mb-6">
        <h2 className="text-xl font-semibold text-gray-800 mb-4">Your Todos</h2>
        
        {/* Search bar */}
        <div className="mb-4">
          <input
            type="text"
            placeholder="Search todos..."
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
            className="w-full px-4 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500"
          />
        </div>
        
        {/* Filter and sort controls */}
        <div className="flex flex-wrap gap-4 items-center">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Filter</label>
            <TodoFilter filter={filter} setFilter={setFilter} />
          </div>
          
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Sort</label>
            <TodoSort sort={sort} setSort={setSort} />
          </div>
        </div>
      </div>
      
      {loading ? (
        <div className="text-center py-8 text-gray-500">
          Loading todos...
        </div>
      ) : (
        <>
          <div className="divide-y divide-gray-200">
            {todos.map(todo => (
              <TodoItem
                key={todo.id}
                todo={todo}
                onToggle={toggleTodo}
                onDelete={deleteTodo}
                onEdit={handleEdit}
              />
            ))}
          </div>
          
          {todos.length === 0 && (
            <div className="text-center py-8 text-gray-500">
              No todos yet. Add one above!
            </div>
          )}
          
          {/* Pagination controls */}
          {pagination.total_pages > 1 && (
            <div className="mt-6 flex flex-col items-center">
              <div className="flex items-center space-x-2">
                <button
                  onClick={() => handlePageChange(pagination.page - 1)}
                  disabled={!pagination.has_prev}
                  className={`px-3 py-1 rounded-md ${
                    pagination.has_prev 
                      ? 'bg-blue-600 text-white hover:bg-blue-700' 
                      : 'bg-gray-200 text-gray-500 cursor-not-allowed'
                  }`}
                >
                  Previous
                </button>
                
                <span className="text-gray-700">
                  Page {pagination.page} of {pagination.total_pages}
                </span>
                
                <button
                  onClick={() => handlePageChange(pagination.page + 1)}
                  disabled={!pagination.has_next}
                  className={`px-3 py-1 rounded-md ${
                    pagination.has_next 
                      ? 'bg-blue-600 text-white hover:bg-blue-700' 
                      : 'bg-gray-200 text-gray-500 cursor-not-allowed'
                  }`}
                >
                  Next
                </button>
              </div>
              
              <div className="mt-4 flex items-center">
                <span className="text-gray-700 mr-2">Items per page:</span>
                <select
                  value={pagination.limit}
                  onChange={(e) => handleLimitChange(Number(e.target.value))}
                  className="border border-gray-300 rounded-md px-2 py-1"
                >
                  <option value={5}>5</option>
                  <option value={10}>10</option>
                  <option value={20}>20</option>
                  <option value={50}>50</option>
                </select>
              </div>
              
              <div className="mt-2 text-gray-600">
                Showing {Math.min((pagination.page - 1) * pagination.limit + 1, pagination.total)} - {Math.min(pagination.page * pagination.limit, pagination.total)} of {pagination.total} todos
              </div>
            </div>
          )}
        </>
      )}
    </div>
  );
};