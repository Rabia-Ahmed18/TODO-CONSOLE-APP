'use client';

import React, { createContext, useContext, useState, useEffect, ReactNode } from 'react';
import { useRouter } from 'next/navigation';
import { authApi } from '../app/lib/api';
const loginApi = authApi.login;
const registerApi = authApi.register;
const logoutApi = authApi.logout;

interface User {
  id: string;
  email: string;
  created_at: string;
}

interface AuthContextType {
  user: User | null;
  token: string | null;
  login: (email: string, password: string) => Promise<void>;
  register: (email: string, password: string) => Promise<void>;
  logout: () => Promise<void>;
  loading: boolean;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

interface AuthProviderProps {
  children: ReactNode;
}

export const AuthProvider: React.FC<AuthProviderProps> = ({ children }) => {
  const [user, setUser] = useState<User | null>(null);
  const [token, setToken] = useState<string | null>(null);
  const [loading, setLoading] = useState<boolean>(true);
  const router = useRouter();

  // Check for existing token on initial load
  useEffect(() => {
    const storedToken = localStorage.getItem('token');
    if (storedToken) {
      setToken(storedToken);
      // In a real app, you would decode the token or make a request to validate it
      // For now, we'll just assume the token is valid
      // You might want to call an API endpoint to validate the token
    }
    setLoading(false);
  }, []);

  const login = async (email: string, password: string) => {
    setLoading(true);
    try {
      const response = await loginApi(email, password);
      const { user: userData, access_token } = response.data;

      setToken(access_token);
      setUser(userData);
      localStorage.setItem('token', access_token);
      router.push('/dashboard'); // Redirect to dashboard after login
    } catch (error: any) {
      console.error('Login failed:', error);
      throw error;
    } finally {
      setLoading(false);
    }
  };

  const register = async (email: string, password: string) => {
    setLoading(true);
    try {
      const response = await registerApi(email, password);
      const { user: userData, access_token } = response.data;

      setToken(access_token);
      setUser(userData);
      localStorage.setItem('token', access_token);
      router.push('/dashboard'); // Redirect to dashboard after registration
    } catch (error: any) {
      console.error('Registration failed:', error);
      throw error;
    } finally {
      setLoading(false);
    }
  };

  const logout = async () => {
    setLoading(true);
    try {
      await logoutApi();
      setToken(null);
      setUser(null);
      localStorage.removeItem('token');
      router.push('/sign-in'); // Redirect to sign-in after logout
    } catch (error) {
      console.error('Logout failed:', error);
      // Even if logout API fails, we should clear local state
      setToken(null);
      setUser(null);
      localStorage.removeItem('token');
      router.push('/sign-in');
    } finally {
      setLoading(false);
    }
  };

  const value = {
    user,
    token,
    login,
    register,
    logout,
    loading
  };

  return (
    <AuthContext.Provider value={value}>
      {children}
    </AuthContext.Provider>
  );
};

export const useAuth = (): AuthContextType => {
  const context = useContext(AuthContext);
  if (context === undefined) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;
};