import React from "react";

interface IconProps {
  className?: string;
}

/** Custom brass diya / oil lamp SVG icon */
export const DiyaIcon: React.FC<IconProps> = ({ className = "w-4 h-4" }) => (
  <svg viewBox="0 0 24 24" fill="none" className={className} aria-hidden="true">
    <path
      d="M12 3.2C12 3.2 9.4 6.2 9.4 8.3C9.4 9.7 10.55 10.8 12 10.8C13.45 10.8 14.6 9.7 14.6 8.3C14.6 6.2 12 3.2 12 3.2Z"
      fill="currentColor"
      opacity="0.9"
    />
    <path
      d="M4.5 13.5C4.5 17.2 7.85 19.8 12 19.8C16.15 19.8 19.5 17.2 19.5 13.5H4.5Z"
      stroke="currentColor"
      strokeWidth="1.7"
      strokeLinejoin="round"
    />
    <path d="M8 19.8H16" stroke="currentColor" strokeWidth="1.7" strokeLinecap="round" />
  </svg>
);

/** Custom marigold flower rosette SVG icon */
export const MarigoldIcon: React.FC<IconProps> = ({ className = "w-4 h-4" }) => (
  <svg viewBox="0 0 24 24" fill="none" className={className} aria-hidden="true">
    <circle cx="12" cy="12" r="3" fill="currentColor" />
    <path
      d="M12 2.5C13.4 4.2 14 5.7 12 7.5C10 5.7 10.6 4.2 12 2.5ZM12 21.5C10.6 19.8 10 18.3 12 16.5C14 18.3 13.4 19.8 12 21.5ZM2.5 12C4.2 10.6 5.7 10 7.5 12C5.7 14 4.2 13.4 2.5 12ZM21.5 12C19.8 13.4 18.3 14 16.5 12C18.3 10 19.8 10.6 21.5 12ZM5.3 5.3C7.4 5.6 8.6 6.5 8.8 8.8C6.5 8.6 5.6 7.4 5.3 5.3ZM18.7 18.7C16.6 18.4 15.4 17.5 15.2 15.2C17.5 15.4 18.4 16.6 18.7 18.7ZM18.7 5.3C18.4 7.4 17.5 8.6 15.2 8.8C15.4 6.5 16.6 5.6 18.7 5.3ZM5.3 18.7C5.6 16.6 6.5 15.4 8.8 15.2C8.6 17.5 7.4 18.4 5.3 18.7Z"
      stroke="currentColor"
      strokeWidth="1.35"
      strokeLinejoin="round"
    />
  </svg>
);

/** Custom mandap canopy arch icon */
export const MandapIcon: React.FC<IconProps> = ({ className = "w-4 h-4" }) => (
  <svg viewBox="0 0 24 24" fill="none" className={className} aria-hidden="true">
    <path
      d="M4 9.5C6.5 6 9.5 4.2 12 3C14.5 4.2 17.5 6 20 9.5"
      stroke="currentColor"
      strokeWidth="1.7"
      strokeLinecap="round"
    />
    <path d="M5.5 9.5V20M18.5 9.5V20M3 20H21" stroke="currentColor" strokeWidth="1.7" strokeLinecap="round" />
    <path
      d="M8.5 20V14C8.5 12.1 10.1 10.5 12 10.5C13.9 10.5 15.5 12.1 15.5 14V20"
      stroke="currentColor"
      strokeWidth="1.5"
    />
  </svg>
);

/** Clean accessibility / wheelchair symbol */
export const WheelchairIcon: React.FC<IconProps> = ({ className = "w-3.5 h-3.5" }) => (
  <svg viewBox="0 0 24 24" fill="none" className={className} aria-hidden="true">
    <circle cx="12" cy="4.5" r="1.8" fill="currentColor" />
    <path
      d="M11 8.5V13.5H16.5L18.5 18.5M11 10.5H14.8"
      stroke="currentColor"
      strokeWidth="1.9"
      strokeLinecap="round"
      strokeLinejoin="round"
    />
    <path
      d="M9.5 11.8A4.8 4.8 0 1 0 14.5 18.6"
      stroke="currentColor"
      strokeWidth="1.9"
      strokeLinecap="round"
    />
  </svg>
);
