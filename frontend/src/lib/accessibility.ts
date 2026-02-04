/**
 * Utility functions for accessibility features
 */

/**
 * Focus trap for modal dialogs and dropdowns
 */
export const focusTrap = (containerRef: HTMLElement | null, isActive: boolean) => {
  if (!containerRef || !isActive) return;

  const focusableElements = containerRef.querySelectorAll(
    'button, [href], input, select, textarea, [tabindex]:not([tabindex="-1"])'
  ) as NodeListOf<HTMLElement>;

  if (focusableElements.length === 0) return;

  const firstElement = focusableElements[0];
  const lastElement = focusableElements[focusableElements.length - 1];

  const handleKeyDown = (e: KeyboardEvent) => {
    if (e.key !== 'Tab') return;

    if (e.shiftKey && document.activeElement === firstElement) {
      lastElement.focus();
      e.preventDefault();
    } else if (!e.shiftKey && document.activeElement === lastElement) {
      firstElement.focus();
      e.preventDefault();
    }
  };

  document.addEventListener('keydown', handleKeyDown);

  return () => {
    document.removeEventListener('keydown', handleKeyDown);
  };
};

/**
 * Announce text to screen readers
 */
export const announceToScreenReader = (message: string) => {
  const announcement = document.createElement('div');
  announcement.setAttribute('aria-live', 'polite');
  announcement.setAttribute('aria-atomic', 'true');
  announcement.className = 'sr-only';
  announcement.textContent = message;

  document.body.appendChild(announcement);

  // Remove the announcement after it's been read
  setTimeout(() => {
    document.body.removeChild(announcement);
  }, 1000);
};

/**
 * Check WCAG AA contrast compliance
 * Formula: https://www.w3.org/TR/WCAG20-TECHS/G18.html
 */
export const checkContrastRatio = (foregroundColor: string, backgroundColor: string): boolean => {
  const fgRgb = hexToRgb(foregroundColor);
  const bgRgb = hexToRgb(backgroundColor);

  if (!fgRgb || !bgRgb) return false;

  const fgLuminance = calculateLuminance(fgRgb);
  const bgLuminance = calculateLuminance(bgRgb);

  const ratio = fgLuminance > bgLuminance
    ? (bgLuminance + 0.05) / (fgLuminance + 0.05)
    : (fgLuminance + 0.05) / (bgLuminance + 0.05);

  // WCAG AA requires at least 4.5:1 for normal text
  return ratio >= 4.5;
};

const hexToRgb = (hex: string): { r: number; g: number; b: number } | null => {
  const result = /^#?([a-f\d]{2})([a-f\d]{2})([a-f\d]{2})$/i.exec(hex);
  return result
    ? {
        r: parseInt(result[1], 16),
        g: parseInt(result[2], 16),
        b: parseInt(result[3], 16)
      }
    : null;
};

const calculateLuminance = (rgb: { r: number; g: number; b: number }): number => {
  const a = [rgb.r, rgb.g, rgb.b].map(v => {
    v /= 255;
    return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4);
  });
  return a[0] * 0.2126 + a[1] * 0.7152 + a[2] * 0.0722;
};

/**
 * Add focus indicator styles for keyboard navigation
 */
export const addFocusIndicators = () => {
  const style = document.createElement('style');
  style.textContent = `
    .focus-indicator:focus {
      outline: 2px solid #3B82F6; /* Primary accent color */
      outline-offset: 2px;
    }
    
    .focus-indicator:focus:not(:focus-visible) {
      outline: none;
    }
    
    .focus-indicator:focus-visible {
      outline: 2px solid #3B82F6; /* Primary accent color */
      outline-offset: 2px;
    }
  `;
  
  document.head.appendChild(style);
  
  return () => {
    document.head.removeChild(style);
  };
};

/**
 * Initialize accessibility features
 */
export const initializeAccessibility = () => {
  // Add focus indicators
  addFocusIndicators();
  
  // Set up reduced motion detection
  const mediaQuery = window.matchMedia('(prefers-reduced-motion: reduce)');
  document.documentElement.style.setProperty(
    '--motion-safe',
    mediaQuery.matches ? 'none' : 'auto'
  );
  
  const handleMediaChange = (e: MediaQueryListEvent) => {
    document.documentElement.style.setProperty(
      '--motion-safe',
      e.matches ? 'none' : 'auto'
    );
  };
  
  mediaQuery.addEventListener('change', handleMediaChange);
  
  return () => {
    mediaQuery.removeEventListener('change', handleMediaChange);
  };
};