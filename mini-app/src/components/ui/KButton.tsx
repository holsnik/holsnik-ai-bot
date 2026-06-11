import { cn } from '../../utils/cn';
import type { ReactNode, ButtonHTMLAttributes } from 'react';

interface KButtonProps extends ButtonHTMLAttributes<HTMLButtonElement> {
  variant?: 'primary' | 'secondary' | 'outline';
  fullWidth?: boolean;
  loading?: boolean;
  icon?: ReactNode;
  children: ReactNode;
}

export function KButton({ variant = 'primary', fullWidth, loading, icon, children, className, disabled, ...props }: KButtonProps) {
  const variants = {
    primary: 'bg-primary text-white hover:bg-primary/90 active:bg-primary/80',
    secondary: 'bg-bg text-text border border-stroke-soft hover:bg-stroke-soft',
    outline: 'border-2 border-stroke text-text hover:bg-bg',
  };
  return (
    <button
      className={cn(
        'h-11 rounded-xl text-sm font-semibold flex items-center justify-center gap-2 transition-all disabled:opacity-40 disabled:cursor-not-allowed',
        variants[variant],
        fullWidth && 'w-full',
        className,
      )}
      disabled={disabled || loading}
      {...props}
    >
      {loading ? (
        <svg className="animate-spin h-4 w-4" viewBox="0 0 24 24"><circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" fill="none" /><path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4z" /></svg>
      ) : icon}
      {children}
    </button>
  );
}
