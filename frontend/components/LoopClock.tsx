interface LoopClockProps {
  /** Heure décimale sur le cadran (ex: 16 = 16h00, 12.5 = 12h30). */
  hour?: number;
  /** Progression de la boucle entre 0 (09:00) et 1 (16:00). */
  progress?: number;
  className?: string;
  showArc?: boolean;
  showDialFill?: boolean;
}

const TICKS = Array.from({ length: 12 }, (_, i) => {
  const angle = (i * 30 * Math.PI) / 180;
  const r1 = 42 - 3 - (i % 3 === 0 ? 9 : 5);
  const r2 = 37;
  return {
    x1: Number((60 + r1 * Math.sin(angle)).toFixed(2)),
    y1: Number((60 - r1 * Math.cos(angle)).toFixed(2)),
    x2: Number((60 + r2 * Math.sin(angle)).toFixed(2)),
    y2: Number((60 - r2 * Math.cos(angle)).toFixed(2)),
  };
});

const ARC_CIRCUMFERENCE = 2 * Math.PI * 54;

export function LoopClock({
  hour = 16,
  progress,
  className = "h-20 w-20",
  showArc = true,
  showDialFill = true,
}: LoopClockProps) {
  const clampedProgress =
    progress !== undefined
      ? Math.max(0, Math.min(1, progress))
      : Math.max(0, Math.min(1, (hour - 9) / 7));

  const minuteAngle = ((hour % 1) * 360 * Math.PI) / 180;
  const hourAngle = (((hour % 12) * 30) * Math.PI) / 180;

  const hx = Number((60 + 22 * Math.sin(hourAngle)).toFixed(2));
  const hy = Number((60 - 22 * Math.cos(hourAngle)).toFixed(2));
  const mx = Number((60 + 33 * Math.sin(minuteAngle)).toFixed(2));
  const my = Number((60 - 33 * Math.cos(minuteAngle)).toFixed(2));

  const dashOffset = ARC_CIRCUMFERENCE * (1 - clampedProgress);
  const isNearEnd = clampedProgress >= 0.92;

  return (
    <svg
      viewBox="0 0 120 120"
      className={`overflow-visible ${className}`}
      aria-hidden="true"
    >
      {showArc && (
        <>
          <circle
            cx="60"
            cy="60"
            r="54"
            fill="none"
            stroke="rgba(239, 233, 220, 0.16)"
            strokeWidth="2"
          />
          <circle
            cx="60"
            cy="60"
            r="54"
            fill="none"
            stroke={isNearEnd ? "#FFB46A" : "#E0662E"}
            strokeWidth="2.5"
            strokeDasharray={ARC_CIRCUMFERENCE}
            strokeDashoffset={dashOffset}
            transform="rotate(-90 60 60)"
          />
        </>
      )}
      <circle
        cx="60"
        cy="60"
        r="42"
        fill={showDialFill ? "rgba(9, 13, 24, 0.55)" : "none"}
        stroke="#EFE9DC"
        strokeWidth="6"
      />
      {TICKS.map((t, idx) => (
        <line
          key={idx}
          x1={t.x1}
          y1={t.y1}
          x2={t.x2}
          y2={t.y2}
          stroke="#EFE9DC"
          strokeWidth="2"
          strokeLinecap="round"
        />
      ))}
      <line
        x1="60"
        y1="60"
        x2={hx}
        y2={hy}
        stroke="#E0662E"
        strokeWidth="5"
        strokeLinecap="round"
      />
      <line
        x1="60"
        y1="60"
        x2={mx}
        y2={my}
        stroke="#EFE9DC"
        strokeWidth="2.5"
        strokeLinecap="round"
      />
      <circle cx="60" cy="60" r="4" fill="#E0662E" />
    </svg>
  );
}
