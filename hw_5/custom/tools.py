import json
import os
from pathlib import Path


CHARACTERS_DIR = Path(os.getenv("LSS_CHARACTERS_DIR", Path(__file__).with_name("data")))


def load_character(path):
    character = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(character.get("data"), str):
        document = character
        character = json.loads(document["data"])
        character["preparedSpells"] = document.get("spells", {}).get("prepared", [])
    return character


def list_characters() -> str:
    """Показать имена персонажей из JSON-файлов в папке data."""
    names = []
    for path in sorted(CHARACTERS_DIR.glob("*.json")):
        character = load_character(path)
        names.append(character.get("name", {}).get("value", path.stem))
    if not names:
        return "В папке нет листов персонажей"
    return "\n".join(names)


def get_character(character_name: str) -> str:
    """Вернуть основные данные листа персонажа по точному имени."""
    for path in sorted(CHARACTERS_DIR.glob("*.json")):
        character = load_character(path)
        name = character.get("name", {}).get("value", path.stem)
        if name == character_name:
            info = character.get("info", {})
            vitality = character.get("vitality", {})
            stats = character.get("stats", {})
            weapons = character.get("weaponsList", [])
            spells = character.get("preparedSpells", [])
            result = {
                "name": name,
                "class": info.get("charClass", {}).get("value"),
                "subclass": info.get("charSubclass", {}).get("value"),
                "level": info.get("level", {}).get("value"),
                "race": info.get("race", {}).get("value"),
                "hp": vitality.get("hp-current", {}).get("value"),
                "hp_max": vitality.get("hp-max", {}).get("value"),
                "armor_class": vitality.get("ac", {}).get("value"),
                "stats": {key: value.get("score") for key, value in stats.items()},
                "weapons": [weapon.get("name", {}).get("value") for weapon in weapons],
                "prepared_spells": spells,
            }
            return json.dumps(result, ensure_ascii=False, indent=2)
    return "Персонаж не найден"
