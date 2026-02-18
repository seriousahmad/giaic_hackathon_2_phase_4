interface ChatIconProps {
  size?: number;
  className?: string;
}

export const ChatIcon = ({ size = 24, className = '' }: ChatIconProps) => {
  return (
    <svg
      width={size}
      height={size}
      viewBox="0 0 24 24"
      fill="none"
      xmlns="http://www.w3.org/2000/svg"
      className={className}
    >
      <path
        d="M8 12H16M8 8H12M10.5 16H13.5C14.6046 16 15.5 15.1046 15.5 14V8C15.5 6.89543 14.6046 6 13.5 6H10.5C9.39543 6 8.5 6.89543 8.5 8V14C8.5 15.1046 9.39543 16 10.5 16Z"
        stroke="currentColor"
        strokeWidth="2"
        strokeLinecap="round"
        strokeLinejoin="round"
      />
      <path
        d="M6 20L10 16H14L18 20"
        stroke="currentColor"
        strokeWidth="2"
        strokeLinecap="round"
        strokeLinejoin="round"
      />
    </svg>
  );
};