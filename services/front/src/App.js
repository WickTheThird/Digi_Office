import ASCIIText from './components/ASCIIText';
import React, { useState, useEffect } from 'react';

// Custom animated input component with glow effects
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

// Animated button with cyber aesthetic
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

// Stepper indicator component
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

// Login/Signup Component
const AuthForm = () => {
  const [isLogin, setIsLogin] = useState(true);
  const [currentStep, setCurrentStep] = useState(0);
  const [formData, setFormData] = useState({
    username: '',
    password: '',
    name: '',
    confirmPassword: ''
  });
  const [errors, setErrors] = useState({});
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [submitError, setSubmitError] = useState('');
  const [submitSuccess, setSubmitSuccess] = useState('');

  const steps = ["Account", "Details", "Complete"];

  const handleChange = (field, value) => {
    setFormData({ ...formData, [field]: value });
    if (errors[field]) {
      setErrors({ ...errors, [field]: '' });
    }
  };

  const validateStep = () => {
    const newErrors = {};

    if (isLogin) {
      // Login validation - only username and password required
      if (!formData.username) newErrors.username = 'Username is required';
      if (!formData.password) newErrors.password = 'Password is required';
    } else {
      // Signup validation
      if (currentStep === 0) {
        if (!formData.username) newErrors.username = 'Username is required';
        if (!formData.password) newErrors.password = 'Password is required';
        if (formData.password && formData.password.length < 6)
          newErrors.password = 'Password must be at least 6 characters';
      }

      if (currentStep === 1) {
        if (!formData.name) newErrors.name = 'Name is required';
        if (!formData.confirmPassword) newErrors.confirmPassword = 'Please confirm your password';
        if (formData.confirmPassword !== formData.password)
          newErrors.confirmPassword = 'Passwords do not match';
      }
    }

    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };

  const nextStep = () => {
    if (validateStep()) {
      if (isLogin) {
        // For login, go directly to submit
        handleSubmit();
      } else if (currentStep < steps.length - 1) {
        setCurrentStep(currentStep + 1);
      } else {
        handleSubmit();
      }
    }
  };

  const prevStep = () => {
    if (currentStep > 0) {
      setCurrentStep(currentStep - 1);
    }
  };

  const handleSubmit = async () => {
    if (validateStep()) {
      setIsSubmitting(true);
      setSubmitError('');
      setSubmitSuccess('');
      
      try {
        const endpoint = isLogin ? '/login' : '/register';
        const payload = isLogin 
          ? { username: formData.username, password: formData.password }
          : { username: formData.username, password: formData.password, name: formData.name };
        
        // Real API call to your backend
        const response = await fetch(`http://localhost:3001${endpoint}`, {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
          },
          body: JSON.stringify(payload),
        });

        const data = await response.json();

        if (response.ok) {
          if (isLogin) {
            setSubmitSuccess('Login successful! You can now return to the Digital Office app.');
            localStorage.setItem('user', JSON.stringify(data.user));

            // Save token for Python app
            const userToken = JSON.stringify(data.user);
            fetch('http://localhost:3001/save-token', {
              method: 'POST',
              headers: { 'Content-Type': 'application/json' },
              body: JSON.stringify({ token: userToken })
            }).catch(err => console.log('Failed to save token for desktop app:', err));
          } else {
            setSubmitSuccess('Account created successfully! You can now log in.');
            setTimeout(() => {
              setIsLogin(true);
              setCurrentStep(0);
              setFormData({
                username: '',
                password: '',
                name: '',
                confirmPassword: ''
              });
              setSubmitSuccess('');
            }, 2000);
          }
        } else {
          setSubmitError(data.error || 'An error occurred. Please try again.');
        }
      } catch (error) {
        setSubmitError('Connection error. Please check if the server is running.');
        console.error('API Error:', error);
      } finally {
        setIsSubmitting(false);
      }
    }
  };

  // Simulated ASCII animation effect for submit success
  const [asciiChars, setAsciiChars] = useState([]);
  
  useEffect(() => {
    if (submitSuccess) {
      const chars = " .:-=+*#%@".split("");
      let frame = 0;
      
      const interval = setInterval(() => {
        frame++;
        const newChars = Array(10).fill().map(() => {
          const randomChar = chars[Math.floor(Math.random() * chars.length)];
          return randomChar;
        });
        setAsciiChars(newChars);
        
        if (frame > 20) {
          clearInterval(interval);
        }
      }, 100);
      
      return () => clearInterval(interval);
    }
  }, [submitSuccess]);

  const renderFormStep = () => {
    if (submitSuccess) {
      return (
        <div style={{ textAlign: 'center', padding: '20px' }}>
          <div style={{
            fontFamily: 'IBM Plex Mono, monospace',
            fontSize: '18px',
            marginBottom: '20px',
            color: '#00ff00'
          }}>
            {submitSuccess}
          </div>
          <div style={{
            fontFamily: 'IBM Plex Mono, monospace',
            color: '#00ff00',
            fontSize: '24px',
            lineHeight: '1.2',
            marginTop: '20px'
          }}>
            {asciiChars.join('')}
          </div>
        </div>
      );
    }

    // For login, always show step 0 (username/password)
    if (isLogin) {
      return (
        <>
          <GlowInput
            type="text"
            label="Username"
            value={formData.username}
            onChange={(value) => handleChange('username', value)}
            error={errors.username}
          />
          <GlowInput
            type="password"
            label="Password"
            value={formData.password}
            onChange={(value) => handleChange('password', value)}
            error={errors.password}
          />
          <div style={{ display: 'flex', justifyContent: 'space-between', marginTop: '20px' }}>
            <GlowButton onClick={nextStep}>
              Login
            </GlowButton>
          </div>
        </>
      );
    }

    // For signup, use the step system
    switch (currentStep) {
      case 0:
        return (
          <>
            <GlowInput
              type="text"
              label="Username"
              value={formData.username}
              onChange={(value) => handleChange('username', value)}
              error={errors.username}
            />
            <GlowInput
              type="password"
              label="Password"
              value={formData.password}
              onChange={(value) => handleChange('password', value)}
              error={errors.password}
            />
            <div style={{ display: 'flex', justifyContent: 'space-between', marginTop: '20px' }}>
              {isLogin ? (
                <GlowButton onClick={nextStep}>
                  Login
                </GlowButton>
              ) : (
                <GlowButton onClick={nextStep}>
                  Next Step
                </GlowButton>
              )}
            </div>
          </>
        );
      case 1:
        return (
          <>
            <GlowInput
              type="text"
              label="Full Name"
              value={formData.name}
              onChange={(value) => handleChange('name', value)}
              error={errors.name}
            />
            <GlowInput
              type="password"
              label="Confirm Password"
              value={formData.confirmPassword}
              onChange={(value) => handleChange('confirmPassword', value)}
              error={errors.confirmPassword}
            />
            <div style={{ display: 'flex', justifyContent: 'space-between', gap: '10px', marginTop: '20px' }}>
              <GlowButton onClick={prevStep} color="#aaa">
                Back
              </GlowButton>
              <GlowButton onClick={nextStep}>
                Next Step
              </GlowButton>
            </div>
          </>
        );
      case 2:
        return (
          <>
            <div style={{ 
              backgroundColor: 'rgba(0,0,0,0.3)',
              borderRadius: '4px',
              padding: '15px',
              marginBottom: '20px'
            }}>
              <div style={{
                display: 'flex',
                justifyContent: 'space-between',
                marginBottom: '10px',
                fontFamily: 'IBM Plex Mono, monospace',
              }}>
                <span style={{ color: '#aaa' }}>Username:</span>
                <span style={{ color: '#fff' }}>{formData.username}</span>
              </div>
              <div style={{
                display: 'flex',
                justifyContent: 'space-between',
                marginBottom: '10px',
                fontFamily: 'IBM Plex Mono, monospace',
              }}>
                <span style={{ color: '#aaa' }}>Name:</span>
                <span style={{ color: '#fff' }}>{formData.name}</span>
              </div>
              <div style={{
                display: 'flex',
                justifyContent: 'space-between',
                fontFamily: 'IBM Plex Mono, monospace',
              }}>
                <span style={{ color: '#aaa' }}>Password:</span>
                <span style={{ color: '#fff' }}>{'•'.repeat(formData.password.length)}</span>
              </div>
            </div>
            <div style={{ display: 'flex', justifyContent: 'space-between', gap: '10px', marginTop: '20px' }}>
              <GlowButton onClick={prevStep} color="#aaa">
                Back
              </GlowButton>
              <GlowButton onClick={handleSubmit}>
                {isSubmitting ? 'Processing...' : 'Create Account'}
              </GlowButton>
            </div>
          </>
        );
      default:
        return null;
    }
  };

  return (
    <div style={{
      width: '100%',
      maxWidth: '400px',
    }}>
      <h1 style={{ 
        color: '#fff', 
        marginBottom: '20px', 
        textAlign: 'center',
        fontFamily: 'IBM Plex Mono, monospace',
      }}>
        {isLogin ? 'Welcome Back' : 'Create Account'}
      </h1>
      
      {!isLogin && !submitSuccess && (
        <StepIndicator
          steps={steps}
          currentStep={currentStep}
        />
      )}
      
      <div style={{
        backgroundColor: 'rgba(255,255,255,0.05)',
        borderRadius: '8px',
        padding: '30px',
        boxShadow: '0 4px 30px rgba(0, 0, 0, 0.1)',
        border: '1px solid rgba(255,255,255,0.1)',
      }}>
        {renderFormStep()}
        
        {submitError && (
          <div style={{ 
            color: '#ff6188', 
            marginTop: '20px', 
            textAlign: 'center',
            fontFamily: 'IBM Plex Mono, monospace',
            padding: '10px',
            border: '1px solid rgba(255,97,136,0.3)',
            borderRadius: '4px',
            backgroundColor: 'rgba(255,97,136,0.1)',
          }}>
            {submitError}
          </div>
        )}
      </div>
      
      <div style={{ 
        marginTop: '20px', 
        textAlign: 'center', 
        color: '#aaa',
        fontFamily: 'IBM Plex Mono, monospace',
        fontSize: '14px'
      }}>
        {isLogin ? "Don't have an account?" : "Already have an account?"}
        <span 
          style={{ 
            color: '#00ff00', 
            marginLeft: '5px', 
            cursor: 'pointer',
            textDecoration: 'underline'
          }} 
          onClick={() => {
            setIsLogin(!isLogin);
            setCurrentStep(0);
            setFormData({
              username: '',
              password: '',
              name: '',
              confirmPassword: ''
            });
            setErrors({});
            setSubmitError('');
            setSubmitSuccess('');
          }}
        >
          {isLogin ? 'Sign Up' : 'Login'}
        </span>
      </div>
    </div>
  );
};

function App() {
  return (
    <div style={{ 
      width: '100vw', 
      height: '100vh',
      backgroundColor: '#000',
      margin: 0,
      padding: 0,
      overflow: 'hidden',
      display: 'flex',
      alignItems: 'stretch'
    }}>
      <div style={{
        width: '60%', 
        height: '100%', 
        position: 'relative',
        display: 'flex',
        justifyContent: 'center',
        alignItems: 'center',
      }}>
        <div style={{
          width: '90%',
          height: '90%', 
          position: 'relative'
        }}>
          <ASCIIText 
            text="Digi Office" 
            asciiFontSize={9}
            textFontSize={15}
            textColor="#00ff00"
            planeBaseHeight={7}
            enableWaves={true}
          />
        </div>

        <div style={{
          position: 'absolute',
          bottom: '10px',
          left: '10px',
          color: '#ffffff',
          fontFamily: 'monospace',
          fontSize: '10px',
          opacity: 0.7
        }}>
          Move your mouse to change perspective & color
        </div>
      </div>

      <div style={{
        width: '60%',
        height: '100%',
        display: 'flex',
        flexDirection: 'column',
        justifyContent: 'center',
        alignItems: 'center',
      }}>
        <AuthForm />
      </div>
    </div>
  );
}

export default App;
