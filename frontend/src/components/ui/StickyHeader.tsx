'use client';

import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { Search, Filter, SortAsc } from 'lucide-react';

interface StickyHeaderProps {
  searchTerm: string;
  onSearchChange: (term: string) => void;
  onFilterClick?: () => void;
  onSortClick?: () => void;
}

export const StickyHeader: React.FC<StickyHeaderProps> = ({
  searchTerm,
  onSearchChange,
  onFilterClick,
  onSortClick
}) => {
  const [isFocused, setIsFocused] = useState(false);

  return (
    <motion.header
      className={`sticky top-0 z-10 bg-[#1E293B] border-b border-[#334155] py-4 px-6 backdrop-blur-md ${
        isFocused ? 'shadow-[0_0_15px_rgba(59,130,246,0.3)]' : ''
      }`}
      initial={{ y: -100 }}
      animate={{ y: 0 }}
      transition={{ type: 'spring', damping: 15 }}
    >
      <div className="flex items-center justify-between">
        <h1 className="text-xl font-semibold text-[#F8FAFC]">Executive Clarity Todo</h1>
        
        <div className="flex items-center space-x-4">
          <div className="relative">
            <div className="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none">
              <Search className="h-5 w-5 text-[#94A3B8]" />
            </div>
            <input
              type="text"
              value={searchTerm}
              onChange={(e) => onSearchChange(e.target.value)}
              onFocus={() => setIsFocused(true)}
              onBlur={() => setIsFocused(false)}
              placeholder="Search tasks..."
              className={`pl-10 pr-4 py-2 bg-[#0F172A] text-[#F8FAFC] rounded-lg border ${
                isFocused 
                  ? 'border-[#3B82F6] shadow-[0_0_8px_rgba(59,130,246,0.5)]' 
                  : 'border-[#334155]'
              } focus:outline-none focus:ring-0 w-64`}
            />
          </div>
          
          <button
            onClick={onFilterClick}
            className="p-2 rounded-lg bg-[#0F172A] text-[#94A3B8] hover:text-[#F8FAFC] border border-[#334155] hover:border-[#3B82F6]"
            aria-label="Filter tasks"
          >
            <Filter size={20} />
          </button>
          
          <button
            onClick={onSortClick}
            className="p-2 rounded-lg bg-[#0F172A] text-[#94A3B8] hover:text-[#F8FAFC] border border-[#334155] hover:border-[#3B82F6]"
            aria-label="Sort tasks"
          >
            <SortAsc size={20} />
          </button>
        </div>
      </div>
    </motion.header>
  );
};