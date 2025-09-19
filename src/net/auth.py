import json
import os

import requests
from cryptography.fernet import Fernet


class Auth:
    def __init__(self, server_url="http://localhost:3000"):
        self.server_url = server_url
        self.token_file = os.path.join(os.path.expanduser("~"), ".digi_office_token")
        self.key_file = os.path.join(os.path.expanduser("~"), ".digi_office_key")
        self._init_encryption()

    def _init_encryption(self):
        """Initialize encryption key or load existing one"""
        if os.path.exists(self.key_file):
            with open(self.key_file, "rb") as f:
                self.key = f.read()
        else:
            self.key = Fernet.generate_key()
            with open(self.key_file, "wb") as f:
                f.write(self.key)

        self.cipher = Fernet(self.key)

    def save_token(self, token):
        """Encrypt and save token to file"""
        encrypted_token = self.cipher.encrypt(token.encode())
        with open(self.token_file, "wb") as f:
            f.write(encrypted_token)

    def get_token(self):
        """Get token if exists and valid"""
        # First check for web token (from existing frontend)
        web_token_file = os.path.join(os.path.expanduser("~"), ".digi_office_web_token")
        print(f"[Auth] Checking web token file: {web_token_file}")
        print(f"[Auth] Web token file exists: {os.path.exists(web_token_file)}")

        if os.path.exists(web_token_file):
            try:
                with open(web_token_file, "r") as f:
                    token = f.read().strip()
                print(f"[Auth] Read web token: {token[:50]}..." if len(token) > 50 else f"[Auth] Read web token: {token}")

                # Save it as encrypted token for future use
                if token:
                    print("[Auth] Saving web token to encrypted storage")
                    self.save_token(token)
                    os.remove(web_token_file)  # Clean up web token file
                    print("[Auth] Web token saved and cleaned up")
                    return token
            except Exception as e:
                print(f"[Auth] Error reading web token: {e}")

        # Then check for encrypted token
        print(f"[Auth] Checking encrypted token file: {self.token_file}")
        print(f"[Auth] Encrypted token file exists: {os.path.exists(self.token_file)}")

        if not os.path.exists(self.token_file):
            print("[Auth] No encrypted token file found")
            return None

        try:
            with open(self.token_file, "rb") as f:
                encrypted_token = f.read()

            decrypted_token = self.cipher.decrypt(encrypted_token)
            token = decrypted_token.decode()
            print(f"[Auth] Decrypted token: {token[:50]}..." if len(token) > 50 else f"[Auth] Decrypted token: {token}")
            return token
        except Exception as e:
            print(f"[Auth] Error decrypting token: {e}")
            return None

    def has_token(self):
        """Check if user has a valid token"""
        return self.get_token() is not None

    def clear_token(self):
        """Remove the token file"""
        if os.path.exists(self.token_file):
            os.remove(self.token_file)

    def login(self, username, password):
        """Authenticate user with server"""
        try:
            response = requests.post(
                f"{self.server_url}/login",
                json={"username": username, "password": password},
            )

            if response.status_code == 200:
                data = response.json()
                self.save_token(json.dumps(data["user"]))
                return True, "Login successful"
            else:
                return False, response.json().get("error", "Login failed")
        except Exception as e:
            return False, f"Connection error: {str(e)}"

    def register_external_token(self, token):
        """Register token received from external signup process"""
        try:
            self.save_token(token)
            return True, "Token registered successfully"
        except Exception as e:
            return False, f"Failed to register token: {str(e)}"

    def get_user_info(self):
        """Get user info from the token"""
        token = self.get_token()
        if not token:
            return None

        try:
            return json.loads(token)
        except:
            return None
