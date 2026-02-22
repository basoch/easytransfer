from pathlib import Path
from typing import Any

import yaml

BASE_DIR = Path(__file__).resolve().parents[1]
THEMES_DIR = BASE_DIR / "assets" / "themes"
CONFIG_PATH = BASE_DIR / "config" / "user_config.yaml"
DEFAULT_THEME = "light"


def list_available_themes() -> list[str]:
    if not THEMES_DIR.exists():
        return []

    return sorted(path.stem for path in THEMES_DIR.glob("*.css"))


def load_user_config() -> dict[str, Any]:
    if not CONFIG_PATH.exists():
        return {}

    with CONFIG_PATH.open("r", encoding="utf-8") as config_file:
        data = yaml.safe_load(config_file) or {}

    if isinstance(data, dict):
        return data

    return {}


def save_user_config(config: dict[str, Any]) -> None:
    CONFIG_PATH.parent.mkdir(parents=True, exist_ok=True)
    with CONFIG_PATH.open("w", encoding="utf-8") as config_file:
        yaml.safe_dump(config, config_file, sort_keys=True)


def get_selected_theme() -> str:
    available_themes = list_available_themes()
    if not available_themes:
        return DEFAULT_THEME

    configured_theme = str(load_user_config().get("theme", DEFAULT_THEME))
    if configured_theme in available_themes:
        return configured_theme

    if DEFAULT_THEME in available_themes:
        return DEFAULT_THEME

    return available_themes[0]


def set_selected_theme(theme: str) -> None:
    if theme not in list_available_themes():
        raise ValueError(f"Theme '{theme}' does not exist in {THEMES_DIR}.")

    config = load_user_config()
    config["theme"] = theme
    save_user_config(config)


def load_theme_css(theme: str) -> str:
    css_path = THEMES_DIR / f"{theme}.css"
    if not css_path.exists():
        fallback = THEMES_DIR / f"{DEFAULT_THEME}.css"
        if not fallback.exists():
            return ""
        css_path = fallback

    return css_path.read_text(encoding="utf-8")
