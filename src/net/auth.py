import json
import os
from pathlib import Path
from typing import Optional, Tuple

import requests
from cryptography.fernet import Fernet


DEFAULT_SERVER_URL = "http://localhost:3001"
TOKEN_FILENAME = ".digi_office_token"
KEY_FILENAME = ".digi_office_key"


class Auth:
    """Handle authentication, token encryption, and persistence."""

    def __init__(self, server_url: str = DEFAULT_SERVER_URL) -> None:
        self.server_url = server_url
        home = Path.home()
        self.token_file = home / TOKEN_FILENAME
        self.key_file = home / KEY_FILENAME
        self._init_encryption()

    def _init_encryption(self) -> None:
        """Initialize or load encryption key."""
        if self.key_file.exists():
            self.key = self.key_file.read_bytes()
        else:
            self.key = Fernet.generate_key()
            self.key_file.write_bytes(self.key)

        self.cipher = Fernet(self.key)

    def save_token(self, token: str) -> None:
        """Encrypt and save a token to file."""
        encrypted = self.cipher.encrypt(token.encode())
        self.token_file.write_bytes(encrypted)

    def get_token(self) -> Optional[str]:
        """Retrieve and decrypt a saved token if available."""
        print(f"[Auth] Checking encrypted token file: {self.token_file}")
        if not self.token_file.exists():
            print("[Auth] No encrypted token file found")
            return None

        try:
            encrypted = self.token_file.read_bytes()
            decrypted = self.cipher.decrypt(encrypted).decode()
            preview = f"{decrypted[:50]}..." if len(decrypted) > 50 else decrypted
            print(f"[Auth] Decrypted token: {preview}")
            return decrypted
        except Exception as exc:
            print(f"[Auth] Error decrypting token: {exc}")
            return None

    def fetch_browser_token(self) -> Optional[str]:
        """Fetch token from the backend token bridge endpoint."""
        url = f"{self.server_url}/api/get-token"
        print(f"[Auth] Fetching token from backend: {url}")

        try:
            response = requests.get(url, timeout=10)
            if response.status_code != 200:
                print(f"[Auth] Backend returned: {response.status_code}")
                return None

            data = response.json()
            token = data.get("raw_token")

            if token and data.get("success"):
                preview = f"{token[:50]}..." if len(token) > 50 else token
                print(f"[Auth] Found backend token: {preview}")
                self.save_token(token)
                return token

            print("[Auth] No token found on backend")
            return None

        except (requests.RequestException, json.JSONDecodeError) as exc:
            print(f"[Auth] Failed to fetch backend token: {exc}")
            return None

    def has_token(self) -> bool:
        """Return True if a valid token exists."""
        return self.get_token() is not None

    def clear_token(self) -> None:
        """Delete the saved token file if it exists."""
        if self.token_file.exists():
            self.token_file.unlink()

    def login(self, username: str, password: str) -> Tuple[bool, str]:
        """Authenticate user with the backend server."""
        url = f"{self.server_url}/login"
        try:
            response = requests.post(url, json={"username": username, "password": password})
            if response.status_code == 200:
                data = response.json()
                self.save_token(json.dumps(data["user"]))
                return True, "Login successful"
            return False, response.json().get("error", "Login failed")
        except Exception as exc:
            return False, f"Connection error: {exc}"

    def register_external_token(self, token: str) -> Tuple[bool, str]:
        """Register a token obtained from an external signup process."""
        try:
            self.save_token(token)
            return True, "Token registered successfully"
        except Exception as exc:
            return False, f"Failed to register token: {exc}"

    def get_user_info(self) -> Optional[dict]:
        """Return user info decoded from the saved token, if possible."""
        token = self.get_token()
        if not token:
            return None

        try:
            return json.loads(token)
        except json.JSONDecodeError:
            return None
