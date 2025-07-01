import ASCIIText from './components/ASCIIText';
import React from 'react';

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
            asciiFontSize={10}
            textFontSize={20}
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
        width: '40%',
        height: '100%',
        display: 'flex',
        flexDirection: 'column',
        justifyContent: 'center',
        alignItems: 'center',
      }}>
        <div style={{
          width: '100%',
          maxWidth: '400px',
          backgroundColor: 'rgba(255,255,255,0.05)',
          borderRadius: '8px',
          padding: '30px',
          boxShadow: '0 4px 30px rgba(0, 0, 0, 0.1)'
        }}>
          <h1 style={{ color: '#fff', marginBottom: '20px', textAlign: 'center' }}>
            Welcome
          </h1>
          <p style={{ color: '#aaa', marginBottom: '30px', textAlign: 'center' }}>
            Login or sign up to continue to Digital Office
          </p>
          
          {/* Placeholder for actual login/signup form */}
          <div style={{ 
            color: '#ccc', 
            textAlign: 'center',
            padding: '20px',
            border: '1px dashed rgba(255,255,255,0.3)',
            borderRadius: '4px'
          }}>
            Login/Signup component will go here
          </div>
        </div>
      </div>
    </div>
  );
}

export default App;
