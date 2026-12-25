import json
import tempfile
import unittest
from pathlib import Path

import tools
from tools import get_character, list_characters


class CharacterTests(unittest.TestCase):
    def test_list_characters(self):
        self.assertIn("Сестра Иоланда", list_characters())

    def test_get_character(self):
        result = get_character("Сестра Иоланда")
        self.assertIn('"class": "Cleric"', result)
        self.assertIn('"hp": 24', result)
        self.assertIn("Булава", result)

    def test_unknown_character(self):
        self.assertEqual(get_character("Неизвестный"), "Персонаж не найден")

    def test_exported_character_file(self):
        data = {
            "name": {"value": "Тестовый персонаж"},
            "info": {"charClass": {"value": "Fighter"}},
            "vitality": {"hp-current": {"value": 8}},
        }
        document = {"data": json.dumps(data, ensure_ascii=False), "spells": {"prepared": ["shield"]}}
        with tempfile.TemporaryDirectory() as folder:
            Path(folder, "fighter.json").write_text(json.dumps(document), encoding="utf-8")
            old_directory = tools.CHARACTERS_DIR
            tools.CHARACTERS_DIR = Path(folder)
            try:
                result = get_character("Тестовый персонаж")
            finally:
                tools.CHARACTERS_DIR = old_directory
        self.assertIn('"class": "Fighter"', result)
        self.assertIn('"prepared_spells": [\n    "shield"', result)


if __name__ == "__main__":
    unittest.main()
