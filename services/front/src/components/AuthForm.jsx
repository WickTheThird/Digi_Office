import React, { useState, useEffect } from 'react';
import GlowInput from './GlowInput';
import GlowButton from './GlowButton';
import StepIndicator from './StepIndicator';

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
      if (!formData.username) newErrors.username = 'Username is required';
      if (!formData.password) newErrors.password = 'Password is required';
    } else {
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

            const userToken = JSON.stringify(data.user);
            localStorage.setItem('digi_office_token', userToken);
            console.log('Token saved to localStorage for Digital Office app');

            // Also store token on backend for Python client access
            try {
              await fetch('http://localhost:3001/api/store-token', {
                method: 'POST',
                headers: {
                  'Content-Type': 'application/json',
                },
                body: JSON.stringify({ token: userToken }),
              });
              console.log('Token also stored on backend for Python client');
            } catch (error) {
              console.warn('Failed to store token on backend:', error);
            }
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

export default AuthForm;