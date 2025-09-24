import React from 'react';

const StepIndicator = ({ steps, currentStep }) => {
  return (
    <div style={{
      display: 'flex',
      justifyContent: 'center',
      marginBottom: '30px'
    }}>
      {steps.map((step, index) => (
        <React.Fragment key={index}>
          <div style={{
            display: 'flex',
            flexDirection: 'column',
            alignItems: 'center'
          }}>
            <div style={{
              width: '30px',
              height: '30px',
              borderRadius: '50%',
              backgroundColor: index <= currentStep ? '#00ff00' : 'rgba(255,255,255,0.1)',
              display: 'flex',
              justifyContent: 'center',
              alignItems: 'center',
              boxShadow: index === currentStep ? '0 0 10px rgba(0,255,0,0.7)' : 'none',
              transition: 'all 0.3s ease'
            }}>
              {index < currentStep ? (
                <span style={{ color: '#000', fontWeight: 'bold' }}>✓</span>
              ) : (
                <span style={{ color: index === currentStep ? '#000' : '#aaa' }}>{index + 1}</span>
              )}
            </div>
            <div style={{
              color: index <= currentStep ? '#00ff00' : '#aaa',
              fontSize: '12px',
              marginTop: '5px',
              fontFamily: 'IBM Plex Mono, monospace',
              transition: 'color 0.3s ease'
            }}>
              {step}
            </div>
          </div>
          {index < steps.length - 1 && (
            <div style={{
              flex: 1,
              height: '2px',
              backgroundColor: index < currentStep ? '#00ff00' : 'rgba(255,255,255,0.1)',
              margin: '15px 10px 0 10px',
              transition: 'background-color 0.3s ease'
            }} />
          )}
        </React.Fragment>
      ))}
    </div>
  );
};

export default StepIndicator;