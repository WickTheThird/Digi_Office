import React, { useState } from 'react';

const GlowButton = ({ onClick, children, color = '#00ff00', type = 'button' }) => {
  const [hover, setHover] = useState(false);
  const [click, setClick] = useState(false);

  return (
    <button
      type={type}
      onClick={onClick}
      onMouseEnter={() => setHover(true)}
      onMouseLeave={() => {
        setHover(false);
        setClick(false);
      }}
      onMouseDown={() => setClick(true)}
      onMouseUp={() => setClick(false)}
      style={{
        backgroundColor: 'transparent',
        border: `1px solid ${color}`,
        borderRadius: '4px',
        color: color,
        padding: '12px 20px',
        cursor: 'pointer',
        fontFamily: 'IBM Plex Mono, monospace',
        fontSize: '16px',
        fontWeight: 'bold',
        transition: 'all 0.3s ease',
        position: 'relative',
        overflow: 'hidden',
        width: '100%',
        boxSizing: 'border-box',
        marginTop: '10px',
        boxShadow: hover ? `0 0 10px ${color}` : 'none',
        transform: click ? 'scale(0.98)' : 'scale(1)',
      }}
    >
      {hover && (
        <div
          style={{
            position: 'absolute',
            top: '0',
            left: click ? '0' : '-100%',
            width: '100%',
            height: '100%',
            background: `linear-gradient(90deg, transparent, ${color}33, transparent)`,
            animation: 'glowSweep 1s ease-in-out infinite',
            zIndex: '1',
            transition: 'left 0.3s ease'
          }}
        />
      )}
      <span style={{ position: 'relative', zIndex: '2' }}>{children}</span>
      <style jsx>{`
        @keyframes glowSweep {
          0% { left: -100%; }
          50% { left: 100%; }
          100% { left: 100%; }
        }
      `}</style>
    </button>
  );
};

export default GlowButton;