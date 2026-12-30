import type { ReactNode } from "react";

type BadgeColor = "blue" | "green" | "purple";

interface BadgeProps {
  children: ReactNode;
  color?: BadgeColor;
}

const BADGE_COLORS: Record<BadgeColor, string> = {
  blue: "bg-blue-100 text-blue-700",
  green: "bg-green-100 text-green-700",
  purple: "bg-purple-100 text-purple-700",
};

export default function Badge({ children, color = "blue" }: BadgeProps) {
  return (
    <span
      className={`text-xs font-semibold px-2 py-0.5 rounded-full ${BADGE_COLORS[color]}`}
    >
      {children}
    </span>
  );
}
