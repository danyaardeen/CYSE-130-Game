import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from game_engine import run
from State import GameState, restore
import save_load
from inventory import add_item, use_item


class GameTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "savegame.json"
        slot = patch.object(save_load, "SAVE_PATH", self.path)
        slot.start()
        self.addCleanup(slot.stop)

    def game(self, commands):
        stream = io.StringIO()
        with patch("builtins.input", side_effect=commands.split()) as read:
            with redirect_stdout(stream):
                run()
        self.assertEqual(read.call_count, len(commands.split()))
        return stream.getvalue()

    def test_ferry(self):
        self.assertIn("ENDING | Last Ferry", self.game("1 1 2 3 n 3 y 4"))

    def test_rescue(self):
        result = self.game("1 2 3 4 4 x 10000 1 2 3 4 55 2 3 4 y 4")
        for message in ["whole number", "between 0 and 9999", "Access denied", "ENDING | Four Lights"]:
            self.assertIn(message, result)

    def test_archive(self):
        result = self.game("1 4 2 3 4 a 4 b 3 y 4")
        self.assertIn("Pass the archive security check first", result)
        self.assertIn("security challenge failed", result)
        self.assertIn("ENDING | On the Record", result)

    def test_resume_with_lamp(self):
        result = self.game("1 3 3 4 2 3 4 4 55 s q 2 i 2 4 y 4")
        self.assertIn("Unlock the tower radio terminal first", result)
        self.assertIn("lamp - Signal lamp", result)
        self.assertIn("Four Lights", result)

    def test_bonus(self):
        self.assertIn("rescue boat answers", self.game("1 2 3 4 4 55 1 4 3 b 2 3 y 4"))

    def test_bad_menu(self):
        self.assertIn("Invalid choice", self.game("abc 3 1 H ? I Q 4"))

    def test_invalid_files(self):
        self.assertIn("No save", self.game("2 q 4"))
        for content in [b"", b"{}", b"[]", b"null", b"\xff", b"{"]:
            self.path.write_bytes(content)
            self.assertIn("corrupted", self.game("2 q 4"))

    def test_tamper(self):
        self.game("1 1 s q 4")
        blob = json.loads(self.path.read_text())
        blob["data"]["current_scene"] = "archive"
        self.path.write_text(json.dumps(blob))
        self.assertIn("looks tampered", self.game("2 q 4"))

    def test_bad_state(self):
        for key, value in [("current_scene", []), ("inventory", [{}]),
                           ("inventory", ["cell", "cell"]), ("flags", {})]:
            data = GameState().to_dict()
            data[key] = value
            save_load.save_game(data)
            self.assertIn("Invalid game data", self.game("2 q 4"))

    def test_consumption(self):
        state = GameState()
        with redirect_stdout(io.StringIO()):
            add_item(state, "cell")
            add_item(state, "cell")
            self.assertFalse(use_item(state, "cell"))
            self.assertEqual(state.inventory, ["cell"])
            state.current_scene = "tower"
            self.assertTrue(use_item(state, "cell"))
            add_item(state, "cell")
            self.assertEqual(state.inventory, [])
            self.assertTrue(restore(state.to_dict()).flags["powered"])

    def test_write_error(self):
        with patch("game_engine.save_game", side_effect=OSError):
            self.assertIn("Save failed", self.game("1 s q 4"))

    def test_actual_save_failure(self):
        with patch("pathlib.Path.write_text", side_effect=OSError):
            result = self.game("1 s q 4")
        self.assertIn("Unable to save", result)
        self.assertNotIn("Game saved", result)