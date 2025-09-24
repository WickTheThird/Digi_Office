import os
import sys
import webbrowser
from enum import Enum

import pygame

from net.auth import Auth
from util.button import Button
from util.label import Label
from util.text_area import TextArea
from util.preferences import Preferences
from util.character_selector import CharacterSelector


class ScreenState(Enum):
    LOGIN = 1
    MAIN_MENU = 2
    ACCOUNT = 3
    SETTINGS = 4


class MainScreenUI:
    def __init__(self, screen, screen_width, screen_height):
        self.screen = screen
        self.width = screen_width
        self.height = screen_height
        self.auth = Auth()
        self.preferences = Preferences()
        self.state = (
            ScreenState.LOGIN if not self.auth.has_token() else ScreenState.MAIN_MENU
        )

        # Character selector for settings
        self.character_selector = None

        # Load background
        self.background_path = os.path.join(
            os.path.dirname(os.path.dirname(__file__)),
            "res",
            "main_page.png",
        )
        self.background = pygame.image.load(self.background_path)
        self.background = pygame.transform.scale(
            self.background, (screen_width, screen_height)
        )

        # Initialize UI components
        self.components = {
            ScreenState.LOGIN: [],
            ScreenState.MAIN_MENU: [],
            ScreenState.ACCOUNT: [],
            ScreenState.SETTINGS: [],
        }

        self._init_login_screen()
        self._init_main_menu()
        self._init_account_screen()
        self._init_settings_screen()

    def _init_login_screen(self):
        title_label = Label(
            self.width // 2 - 150,
            100,
            "Digital Office",
            text_color=(255, 255, 255),
            font_size=40,
        )

        info_label = Label(
            self.width // 2 - 200,
            200,
            "Please log in through the web interface",
            text_color=(255, 255, 255),
            font_size=20,
        )

        web_login_button = Button(
            self.width // 2 - 125,
            280,
            250,
            60,
            "Open Web Login",
            color=(0, 100, 200),
            hover_color=(0, 130, 230),
            action=self._open_web_login,
        )

        web_signup_button = Button(
            self.width // 2 - 125,
            360,
            250,
            60,
            "Open Web Sign Up",
            color=(0, 150, 100),
            hover_color=(0, 180, 120),
            action=self._open_signup_page,
        )

        settings_button = Button(
            self.width // 2 - 125,
            440,
            250,
            50,
            "Settings",
            color=(150, 150, 150),
            hover_color=(180, 180, 180),
            action=lambda: self._change_state(ScreenState.SETTINGS),
        )

        # Check for existing token periodically
        check_token_button = Button(
            self.width // 2 - 125,
            520,
            250,
            50,
            "Check Login Status",
            color=(100, 100, 200),
            hover_color=(130, 130, 230),
            action=self._check_login_status,
        )

        status_label = Label(
            self.width // 2 - 150, 600, "", text_color=(255, 200, 100), font_size=16
        )
        status_label.visible = False

        self.components[ScreenState.LOGIN] = [
            title_label,
            info_label,
            web_login_button,
            web_signup_button,
            settings_button,
            check_token_button,
            status_label,
        ]

        self.status_label = status_label

    def _init_main_menu(self):
        user_info = self.auth.get_user_info()
        username = user_info.get("username", "User") if user_info else "User"

        welcome_label = Label(
            self.width // 2 - 150,
            100,
            f"Welcome, {username}!",
            text_color=(255, 255, 255),
            font_size=30,
        )
        rooms_button = Button(
            self.width // 2 - 125,
            200,
            250,
            60,
            "Rooms",
            color=(0, 100, 200),
            hover_color=(0, 130, 230),
            action=self._handle_rooms,
        )

        account_button = Button(
            self.width // 2 - 125,
            280,
            250,
            60,
            "Account",
            color=(0, 150, 100),
            hover_color=(0, 180, 120),
            action=lambda: self._change_state(ScreenState.ACCOUNT),
        )

        settings_button = Button(
            self.width // 2 - 125,
            360,
            250,
            60,
            "Game Settings",
            color=(150, 150, 150),
            hover_color=(180, 180, 180),
            action=lambda: self._change_state(ScreenState.SETTINGS),
        )

        logout_button = Button(
            self.width // 2 - 125,
            440,
            250,
            60,
            "Logout",
            color=(200, 100, 100),
            hover_color=(230, 130, 130),
            action=self._handle_logout,
        )

        self.components[ScreenState.MAIN_MENU] = [
            welcome_label,
            rooms_button,
            account_button,
            settings_button,
            logout_button,
        ]

    def _init_account_screen(self):
        title_label = Label(
            self.width // 2 - 100,
            100,
            "Account",
            text_color=(255, 255, 255),
            font_size=40,
        )

        user_info = self.auth.get_user_info()

        if user_info:
            username_label = Label(
                self.width // 2 - 125,
                200,
                f"Username: {user_info.get('username', '')}",
                text_color=(255, 255, 255),
                font_size=20,
            )
            user_id_label = Label(
                self.width // 2 - 125,
                240,
                f"User ID: {user_info.get('id', '')}",
                text_color=(255, 255, 255),
                font_size=20,
            )
            name_label = Label(
                self.width // 2 - 125,
                280,
                f"Name: {user_info.get('name', '')}",
                text_color=(255, 255, 255),
                font_size=20,
            )
        else:
            username_label = Label(
                self.width // 2 - 125,
                200,
                "Not logged in",
                text_color=(255, 255, 255),
                font_size=20,
            )
            user_id_label = Label(
                self.width // 2 - 125, 240, "", text_color=(255, 255, 255), font_size=20
            )
            name_label = Label(
                self.width // 2 - 125, 280, "", text_color=(255, 255, 255), font_size=20
            )

        back_button = Button(
            self.width // 2 - 125,
            400,
            250,
            50,
            "Back",
            color=(150, 150, 150),
            hover_color=(180, 180, 180),
            action=lambda: self._change_state(ScreenState.MAIN_MENU),
        )

        self.components[ScreenState.ACCOUNT] = [
            title_label,
            username_label,
            user_id_label,
            name_label,
            back_button,
        ]

    def _init_settings_screen(self):
        title_label = Label(
            self.width // 2 - 100,
            100,
            "Settings",
            text_color=(255, 255, 255),
            font_size=40,
        )

        # Character selection section
        character_label = Label(
            self.width // 2 - 100,
            140,
            "Character",
            text_color=(255, 255, 255),
            font_size=24,
        )

        # Selection confirmation message
        self.selection_confirmation = Label(
            self.width // 2 - 150,
            370,
            "",
            text_color=(100, 255, 100),
            font_size=18,
        )
        self.selection_confirmation.visible = False
        self.selection_timer = 0

        # Create character selector (moved higher)
        self.character_selector = CharacterSelector(
            self.width // 2 - 150,
            180,
            300,
            180,
            on_character_changed=None
        )

        current_character = self.preferences.get_character_type()
        self.character_selector.set_selected_character(current_character)

        select_character_button = Button(
            self.width // 2 - 125,
            390,
            250,
            50,
            "Select Character",
            color=(0, 150, 100),
            hover_color=(0, 180, 120),
            action=self._select_current_character,
        )

        back_button = Button(
            self.width // 2 - 125,
            450,
            250,
            50,
            "Back",
            color=(150, 150, 150),
            hover_color=(180, 180, 180),
            action=self._handle_settings_back,
        )

        self.components[ScreenState.SETTINGS] = [
            title_label,
            character_label,
            self.selection_confirmation,
            select_character_button,
            back_button,
        ]

    def _open_web_login(self):
        print("Opening web login page in web browser...")
        webbrowser.open("http://localhost:3000/")
        self.status_label.update_text("Web login opened. Complete login and click 'Check Login Status'.")
        self.status_label.visible = True

    def _check_login_status(self):
        print("Checking for authentication token...")

        # First check existing token
        if self.auth.has_token():
            user_info = self.auth.get_user_info()
            print(f"Token found! User: {user_info}")
            self._change_state(ScreenState.MAIN_MENU)
            self._init_main_menu()
            return

        # Try to fetch token from browser localStorage
        print("No local token found, checking browser...")
        browser_token = self.auth.fetch_browser_token()

        if browser_token:
            user_info = self.auth.get_user_info()
            print(f"Browser token retrieved! User: {user_info}")
            self.status_label.update_text("Login detected from browser! Redirecting...")
            self.status_label.visible = True
            pygame.time.set_timer(pygame.USEREVENT + 1, 1500)  # 1.5 second delay
        else:
            print("No token found in browser")
            self.status_label.update_text("No login detected. Please complete web login first.")
            self.status_label.visible = True

    def _handle_logout(self):
        self.auth.clear_token()
        self._change_state(ScreenState.LOGIN)

    def _open_signup_page(self):
        print("Opening signup page in web browser...")
        webbrowser.open("http://localhost:3000/")

    def _handle_rooms(self):
        print("Accessing rooms...")

    def _handle_settings_back(self):
        if self.auth.has_token():
            self._change_state(ScreenState.MAIN_MENU)
        else:
            self._change_state(ScreenState.LOGIN)

    def _on_character_changed(self, character_type):
        """Handle character selection change"""
        self.preferences.set_character_type(character_type)
        print(f"Character changed to: {character_type}")

    def get_selected_character(self):
        """Get the currently selected character type"""
        return self.preferences.get_character_type()

    def _select_current_character(self):
        """Select the currently highlighted character"""
        if self.character_selector:
            selected_character = self.character_selector.get_selected_character()
            self.preferences.set_character_type(selected_character)

            # Show confirmation message
            character_names = {
                "boy_brown_red": "Brown Hair (Red Shirt)",
                "boy_black_glasses": "Glasses (Black Hair)",
                "boy_brown_dark": "Brown Hair (Dark Shirt)",
                "girl_red_jacket": "Girl (Red Jacket)",
                "girl_black_jacket": "Girl (Black Jacket)"
            }
            character_name = character_names.get(selected_character, selected_character)
            self.selection_confirmation.update_text(f"Selected: {character_name}")
            self.selection_confirmation.visible = True
            self.selection_timer = pygame.time.get_ticks() + 2000  # Show for 2 seconds

            print(f"Character selected and saved: {selected_character}")

    def _change_state(self, new_state):
        self.state = new_state

        if new_state == ScreenState.ACCOUNT:
            self._init_account_screen()
        elif new_state == ScreenState.MAIN_MENU and self.auth.has_token():
            self._init_main_menu()

    def register_external_token(self, token):
        """Register token from external signup process"""
        success, _ = self.auth.register_external_token(token)
        if success:
            self._change_state(ScreenState.MAIN_MENU)
            self._init_main_menu()
            return True
        return False

    def draw(self):
        self.screen.blit(self.background, (0, 0))

        # Handle selection confirmation timer
        if (self.state == ScreenState.SETTINGS and
            hasattr(self, 'selection_timer') and
            self.selection_timer > 0):
            current_time = pygame.time.get_ticks()
            if current_time >= self.selection_timer:
                self.selection_confirmation.visible = False
                self.selection_timer = 0

        for component in self.components[self.state]:
            component.draw(self.screen)

        # Draw character selector if on settings screen
        if self.state == ScreenState.SETTINGS and self.character_selector:
            self.character_selector.draw(self.screen)

    def handle_event(self, event):
        # Handle character selector events on settings screen
        if self.state == ScreenState.SETTINGS and self.character_selector:
            if self.character_selector.handle_event(event):
                return

        for component in self.components[self.state]:
            if hasattr(component, "handle_event"):
                if component.handle_event(event):
                    break
