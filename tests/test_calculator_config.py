import os
import pytest
from app.calculator_config import CalculatorConfig
from app.exceptions import ConfigurationError


def test_valid_config(monkeypatch):
    monkeypatch.setenv("AUTO_SAVE", "True")
    config = CalculatorConfig()
    assert config.auto_save_enabled is True


def test_invalid_auto_save(monkeypatch):
    monkeypatch.setenv("AUTO_SAVE", "InvalidValue")
    with pytest.raises(ConfigurationError):
        CalculatorConfig()