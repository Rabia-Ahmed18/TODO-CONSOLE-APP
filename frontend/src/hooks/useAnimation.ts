import { useState, useEffect } from 'react';

/**
 * Custom hook for managing animation states
 */
export const useAnimation = () => {
  const [isAnimating, setIsAnimating] = useState(false);
  const [animationType, setAnimationType] = useState<string | null>(null);

  const triggerAnimation = (type: string, duration: number = 300) => {
    setAnimationType(type);
    setIsAnimating(true);
    
    // Reset animation state after duration
    setTimeout(() => {
      setIsAnimating(false);
      setAnimationType(null);
    }, duration);
  };

  return {
    isAnimating,
    animationType,
    triggerAnimation
  };
};

/**
 * Hook for detecting reduced motion preference
 */
export const useReducedMotion = () => {
  const [matches, setMatches] = useState(false);

  useEffect(() => {
    if (typeof window !== 'undefined') {
      const mediaQuery = window.matchMedia('(prefers-reduced-motion: reduce)');
      setMatches(mediaQuery.matches);

      const handler = (event: MediaQueryListEvent) => {
        setMatches(event.matches);
      };

      mediaQuery.addEventListener('change', handler);

      return () => mediaQuery.removeEventListener('change', handler);
    }
  }, []);

  return matches;
};

/**
 * Hook for managing focus states with enhanced accessibility
 */
export const useFocusManagement = () => {
  const [focusedElement, setFocusedElement] = useState<HTMLElement | null>(null);

  useEffect(() => {
    const handleFocus = (event: FocusEvent) => {
      if (event.target instanceof HTMLElement) {
        setFocusedElement(event.target);
      }
    };

    const handleBlur = () => {
      setFocusedElement(null);
    };

    document.addEventListener('focusin', handleFocus);
    document.addEventListener('focusout', handleBlur);

    return () => {
      document.removeEventListener('focusin', handleFocus);
      document.removeEventListener('focusout', handleBlur);
    };
  }, []);

  return focusedElement;
};