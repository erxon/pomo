import json
import os
from pathlib import Path
from typing import Dict, Any

class Config:
    def __init__(self):
        self.app_dir = Path.home() / ".pomo"
        self.config_file = self.app_dir / "config.json"
        self.settings = self._load_defaults()
        self._ensure_app_dir()

    def _ensure_app_dir(self):
        self.app_dir.mkdir(exist_ok=True)
    
    def _load_defaults(self) -> Dict[str, Any]:
        return {
            "app": {
                "name": "Pomo",
                "version": "1.0.0"
            },
            "ui": {
                "theme": "light",
                "language": "en"
            },
            "database": {
                "path": str(self.app_dir / "database.db")
            }
        }

    def load(self):
        if self.config_file.exists():
            with open(self.config_file, "r") as f:
                self.settings = json.load(f)
            
    def save(self):
        with open(self.config_file, "w") as f:
            json.dump(self.settings, f, indent=2)