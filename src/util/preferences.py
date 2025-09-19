import json
import os


class Preferences:
    def __init__(self):
        self.prefs_file = os.path.join(
            os.path.expanduser("~"), ".digi_office_preferences.json"
        )
        self.prefs = self._load_preferences()

    def _load_preferences(self):
        """Load preferences from file or create default ones"""
        if os.path.exists(self.prefs_file):
            try:
                with open(self.prefs_file, "r") as f:
                    return json.load(f)
            except Exception as e:
                print(f"Error loading preferences: {e}")

        return {
            "character_type": "boy_brown_red",
            "volume": 0.7,
            "fullscreen": False,
        }

    def _save_preferences(self):
        """Save preferences to file"""
        try:
            with open(self.prefs_file, "w") as f:
                json.dump(self.prefs, f, indent=2)
        except Exception as e:
            print(f"Error saving preferences: {e}")

    def get(self, key, default=None):
        """Get a preference value"""
        return self.prefs.get(key, default)

    def set(self, key, value):
        """Set a preference value and save"""
        self.prefs[key] = value
        self._save_preferences()

    def get_character_type(self):
        """Get the selected character type"""
        return self.get("character_type", "boy_brown_red")

    def set_character_type(self, character_type):
        """Set the selected character type"""
        self.set("character_type", character_type)
