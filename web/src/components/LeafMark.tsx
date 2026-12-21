import React from 'react';

/** The leaf of the site as the assistant's sign. It draws itself while the assistant works. */
export const LeafMark = ({ working = false, className = 'w-5 h-5' }: { working?: boolean; className?: string }) => (
  <svg
    viewBox="0 0 24 24"
    fill="none"
    stroke="currentColor"
    strokeWidth="2"
    strokeLinecap="round"
    strokeLinejoin="round"
    aria-hidden="true"
    data-working={working || undefined}
    className={`leaf-mark shrink-0 text-[var(--fact-border)] ${className}`}
  >
    <path pathLength="1" d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.48 19 2c1 2 2 4.18 2 8 0 5.5-4.78 10-10 10Z" />
    <path pathLength="1" d="M2 21c0-3 1.85-5.36 5.08-6C9.5 14.52 12 13 13 12" />
  </svg>
);
