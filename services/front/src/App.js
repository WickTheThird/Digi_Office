import ASCIIText from './components/ASCIIText';
import TokenAPI from './components/TokenAPI';
import AuthForm from './components/AuthForm';
import React from 'react';

function App() {
  const path = window.location.pathname;
  if (path === '/api/get-token') {

    console.log("THIS IS HIT");

    return <TokenAPI />;
  }

  // let token = JSON.parse(localStorage.getItem('digi_office_token'));
  // console.log(token);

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
