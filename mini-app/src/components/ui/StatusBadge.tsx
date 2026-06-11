import type { OrderStatus } from '../../types';
import { STATUS_MAP } from '../../types';

export function StatusBadge({ status, size = 'sm' }: { status: OrderStatus; size?: 'sm' | 'md' }) {
  const config = STATUS_MAP[status];
  const sizeClass = size === 'sm' ? 'text-[10px] px-2 py-0.5' : 'text-xs px-2.5 py-1';
  return (
    <span
      className={`inline-flex items-center gap-1 rounded-full font-medium ${sizeClass}`}
      style={{ backgroundColor: config.bgColor, color: config.color }}
    >
      <span>{config.icon}</span>
      <span>{config.label}</span>
    </span>
  );
}

export function StatusProgress({ status }: { status: OrderStatus }) {
  const config = STATUS_MAP[status];
  const progress = config.step >= 0 ? (config.step / 6) * 100 : 0;
  const isProblem = status === 'problem';

  return (
    <div className="mt-2">
      <div className="h-1.5 bg-stroke-soft rounded-full overflow-hidden">
        <div
          className="h-full rounded-full transition-all duration-500"
          style={{
            width: `${progress}%`,
            backgroundColor: isProblem ? '#EA4335' : '#2563EB',
          }}
        />
      </div>
    </div>
  );
}
