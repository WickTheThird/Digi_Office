import React, { useState, useEffect } from 'react';

const TokenAPI = () => {
  const [tokenData, setTokenData] = useState(null);

  useEffect(() => {
    const tokenString = localStorage.getItem('digi_office_token');
    let token = null;

    if (tokenString) {
      try {
        token = JSON.parse(tokenString);
      } catch (e) {
        console.log('Token is not valid JSON, using as string:', tokenString);
        token = tokenString;
      }
    }

    const response = {
      token: token,
      raw_token: tokenString,
      timestamp: new Date().toISOString(),
      success: token ? true : false
    };
    setTokenData(response);
  }, []);

  useEffect(() => {
    if (tokenData) {
      document.body.style.fontFamily = 'monospace';
      document.title = 'Token API';
    }
  }, [tokenData]);

  if (!tokenData) return <div>Loading...</div>;

  return (
    <pre style={{
      margin: 0,
      padding: '20px',
      backgroundColor: '#f5f5f5',
      whiteSpace: 'pre-wrap'
    }}>
      {JSON.stringify(tokenData, null, 2)}
    </pre>
  );
};

export default TokenAPI;