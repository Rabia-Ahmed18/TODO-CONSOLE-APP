'use client';

import React, { createContext, useContext, useState, useEffect, ReactNode } from 'react';

// Temporary log to verify API_BASE_URL visibility
console.log('API_BASE_URL:', process.env.NEXT_PUBLIC_API_URL);

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api/v1';

// Define the shape of our auth context
interface AuthContextType {
  user: any;
  token: string | null;
  login: (email: string, password: string) => Promise<void>;
  logout: () => void;
  register: (email: string, password: string, name: string) => Promise<void>;
  isAuthenticated: boolean;
  isLoading: boolean;
}

// Create the auth context
const AuthContext = createContext<AuthContextType | undefined>(undefined);

// AuthProvider component
export const AuthProvider = ({ children }: { children: ReactNode }) => {
  const [user, setUser] = useState<any>(null);
  const [isLoading, setIsLoading] = useState<boolean>(true);

  // Get token from localStorage on initial load
  const [token, setToken] = useState<string | null>(() => {
    if (typeof window !== 'undefined') {
      return localStorage.getItem('token');
    }
    return null;
  });

  // Check if user is authenticated on initial load
  useEffect(() => {
    // Check for stored user session only in browser environment
    if (typeof window !== 'undefined') {
      const storedUser = localStorage.getItem('todoAppUser');
      const storedToken = localStorage.getItem('token');

      if (storedUser) {
        try {
          setUser(JSON.parse(storedUser));
        } catch (error) {
          console.error('Failed to parse stored user:', error);
        }
      }

      if (storedToken) {
        setToken(storedToken);
      }
    }

    setIsLoading(false);
  }, []);

  // Login function
  const login = async (email: string, password: string) => {
    setIsLoading(true);
    try {
      // Make API call to authenticate the user
      const response = await fetch(`${API_BASE_URL}/auth/login`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ email, password }),
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || 'Login failed');
      }

      const data = await response.json();
      const { user: userData, access_token } = data.data;

      // Store token and user in localStorage only in browser
      if (typeof window !== 'undefined') {
        localStorage.setItem('token', access_token);
        localStorage.setItem('todoAppUser', JSON.stringify(userData));
      }

      // Update state
      setToken(access_token);
      setUser(userData);
    } catch (error) {
      console.error('Login failed:', error);
      if (error instanceof TypeError) {
        // Handle network errors specifically
        console.error('Network error during login:', error.message);
        console.log('Attempted URL:', `${API_BASE_URL}/auth/login`);
        throw new Error('Network error: Unable to connect to the server. Please check your connection.');
      }
      throw error;
    } finally {
      setIsLoading(false);
    }
  };

  // Logout function
  const logout = async () => {
    try {
      setIsLoading(true);

      // Get the token before clearing it (only in browser)
      let token = null;
      if (typeof window !== 'undefined') {
        token = localStorage.getItem('token');
      }

      // Call the backend logout endpoint if token exists
      if (token) {
        await fetch(`${API_BASE_URL}/auth/logout`, {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${token}`
          }
        });
      }
    } catch (error) {
      console.error('Logout API call failed:', error);
      if (error instanceof TypeError) {
        // Handle network errors specifically
        console.error('Network error during logout:', error.message);
        console.log('Attempted URL:', `${API_BASE_URL}/auth/logout`);
      }
      // Continue with local logout even if API call fails
    } finally {
      // Remove user and token from localStorage only in browser
      if (typeof window !== 'undefined') {
        localStorage.removeItem('token');
        localStorage.removeItem('todoAppUser');
      }
      // Update state
      setToken(null);
      setUser(null);
      setIsLoading(false);
    }
  };

  // Register function
  const register = async (email: string, password: string, name: string) => {
    setIsLoading(true);
    try {
      // Verify API_BASE_URL is not undefined before making the request
      if (!API_BASE_URL) {
        throw new Error('API_BASE_URL is not defined. Please check your environment configuration.');
      }

      // Make API call to register the user
      console.log('Attempting to register user at:', `${API_BASE_URL}/auth/register`);
      const response = await fetch(`${API_BASE_URL}/auth/register`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ email, password, name }),
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || 'Registration failed');
      }

      const data = await response.json();
      const { user: userData, access_token } = data.data;

      // Store token and user in localStorage only in browser
      if (typeof window !== 'undefined') {
        localStorage.setItem('token', access_token);
        localStorage.setItem('todoAppUser', JSON.stringify(userData));
      }

      // Update state
      setToken(access_token);
      setUser(userData);
    } catch (error) {
      console.error('Registration failed:', error);
      if (error instanceof TypeError) {
        // Handle network errors specifically
        console.error('Network error during registration:', error.message);
        console.log('Attempted URL:', `${API_BASE_URL}/auth/register`);
        throw new Error('Network error: Unable to connect to the server. Please check your connection.');
      }
      throw error;
    } finally {
      setIsLoading(false);
    }
  };

  const value: AuthContextType = {
    user,
    token,
    login,
    logout,
    register,
    isAuthenticated: !!user,
    isLoading,
  };

  return (
    <AuthContext.Provider value={value}>
      {children}
    </AuthContext.Provider>
  );
};

// Custom hook to use the auth context
export const useAuth = () => {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;
};