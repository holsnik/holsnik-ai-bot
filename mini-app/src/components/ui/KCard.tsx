import { cn } from '../../utils/cn';
import type { ReactNode } from 'react';

interface KCardProps {
  children: ReactNode;
  variant?: 'default' | 'elevated' | 'filled';
  padding?: 'none' | 'sm' | 'md' | 'lg';
  className?: string;
  onClick?: () => void;
}

export function KCard({ children, variant = 'default', padding = 'md', className, onClick }: KCardProps) {
  const variants = {
    default: 'bg-surface border border-stroke-soft',
    elevated: 'bg-surface shadow-sm border border-stroke-soft',
    filled: 'bg-bg',
  };
  const paddings = {
    none: '',
    sm: 'p-3',
    md: 'p-4',
    lg: 'p-5',
  };
  return (
    <div className={cn('rounded-2xl', variants[variant], paddings[padding], className)} onClick={onClick}>
      {children}
    </div>
  );
}
