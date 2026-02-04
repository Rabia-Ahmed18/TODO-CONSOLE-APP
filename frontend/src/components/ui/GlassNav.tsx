'use client';

import React from 'react';
import { motion } from 'framer-motion';
import { Home, Plus, Settings, Bell } from 'lucide-react';

interface GlassNavProps {
  className?: string;
}

export const GlassNav: React.FC<GlassNavProps> = ({ className = '' }) => {
  return (
    <motion.nav
      className={`fixed bottom-4 left-1/2 transform -translate-x-1/2 backdrop-blur-md bg-white/10 border border-white/20 rounded-full px-6 py-3 shadow-lg ${className}`}
      initial={{ y: 50, opacity: 0 }}
      animate={{ y: 0, opacity: 1 }}
      transition={{ delay: 0.2, type: 'spring', damping: 15 }}
    >
      <div className="flex space-x-8">
        <NavItem icon={<Home size={20} />} label="Home" active />
        <NavItem icon={<Plus size={20} />} label="Add Task" />
        <NavItem icon={<Bell size={20} />} label="Notifications" />
        <NavItem icon={<Settings size={20} />} label="Settings" />
      </div>
    </motion.nav>
  );
};

interface NavItemProps {
  icon: React.ReactNode;
  label: string;
  active?: boolean;
}

const NavItem: React.FC<NavItemProps> = ({ icon, label, active = false }) => {
  return (
    <motion.a
      href="#"
      className={`flex flex-col items-center justify-center p-2 rounded-full transition-colors ${
        active 
          ? 'text-[#3B82F6] bg-white/20' // Primary accent color
          : 'text-white/80 hover:text-white hover:bg-white/10'
      }`}
      whileTap={{ scale: 0.9 }}
      title={label}
    >
      {icon}
      <span className="text-xs mt-1 hidden md:block">{label}</span>
    </motion.a>
  );
};