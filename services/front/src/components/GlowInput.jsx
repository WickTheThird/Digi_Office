import React, { useState } from 'react';

const GlowInput = ({ type, label, value, onChange, error }) => {
  const [focused, setFocused] = useState(false);

  return (
    <div style={{ marginBottom: '20px', position: 'relative' }}>
      <label
        style={{
          display: 'block',
          color: '#aaa',
          marginBottom: '5px',
          fontFamily: 'IBM Plex Mono, monospace',
          fontSize: '14px',
          transition: 'color 0.3s ease',
          color: focused ? '#00ff00' : '#aaa'
        }}
      >
        {label}
      </label>
      <input
        type={type}
        value={value}
        onChange={(e) => onChange(e.target.value)}
        onFocus={() => setFocused(true)}
        onBlur={() => setFocused(false)}
        style={{
          width: '100%',
          padding: '10px',
          backgroundColor: 'rgba(0,0,0,0.3)',
          border: focused ? '1px solid #00ff00' : '1px solid rgba(255,255,255,0.2)',
          borderRadius: '4px',
          color: '#fff',
          fontFamily: 'IBM Plex Mono, monospace',
          outline: 'none',
          boxSizing: 'border-box',
          boxShadow: focused ? '0 0 8px rgba(0,255,0,0.5)' : 'none',
          transition: 'all 0.3s ease'
        }}
      />
      {error && (
        <div style={{
          color: '#ff6188',
          fontSize: '12px',
          marginTop: '5px',
          fontFamily: 'IBM Plex Mono, monospace'
        }}>
          {error}
        </div>
      )}
    </div>
  );
};

export default GlowInput;