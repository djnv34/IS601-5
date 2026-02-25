import os
from dotenv import load_dotenv
from app.exceptions import ConfigurationError


class CalculatorConfig:
    def __init__(self):
        load_dotenv()

        auto_save = os.getenv("AUTO_SAVE", "False")

        if auto_save not in ["True", "False"]:
            raise ConfigurationError("AUTO_SAVE must be 'True' or 'False'")

        self.auto_save_enabled = auto_save == "True"