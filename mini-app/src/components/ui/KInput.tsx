import { cn } from '../../utils/cn';
import type { ReactNode, InputHTMLAttributes, TextareaHTMLAttributes } from 'react';

interface KInputProps extends InputHTMLAttributes<HTMLInputElement> {
  label?: string;
  hint?: string;
  leftIcon?: ReactNode;
}

export function KInput({ label, hint, leftIcon, className, ...props }: KInputProps) {
  return (
    <div className="space-y-1.5">
      {label && <label className="block text-xs font-medium text-text-s">{label}</label>}
      <div className="relative">
        {leftIcon && <span className="absolute left-3.5 top-1/2 -translate-y-1/2 text-text-t">{leftIcon}</span>}
        <input
          className={cn(
            'w-full h-11 rounded-xl border border-stroke-soft bg-surface px-4 text-sm text-text placeholder:text-text-t focus:border-primary focus:ring-2 focus:ring-primary/20 transition-all outline-none',
            leftIcon && 'pl-10',
            className,
          )}
          {...props}
        />
      </div>
      {hint && <p className="text-[10px] text-text-t">{hint}</p>}
    </div>
  );
}

interface KTextareaProps extends TextareaHTMLAttributes<HTMLTextAreaElement> {
  label?: string;
}

export function KTextarea({ label, className, ...props }: KTextareaProps) {
  return (
    <div className="space-y-1.5">
      {label && <label className="block text-xs font-medium text-text-s">{label}</label>}
      <textarea
        className={cn(
          'w-full rounded-xl border border-stroke-soft bg-surface px-4 py-3 text-sm text-text placeholder:text-text-t focus:border-primary focus:ring-2 focus:ring-primary/20 transition-all outline-none resize-none',
          className,
        )}
        rows={3}
        {...props}
      />
    </div>
  );
}
