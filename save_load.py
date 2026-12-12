import json
import hashlib
from pathlib import Path

SAVE_PATH = Path('savegame.json')


def save_game(state: dict) -> None:
    try:
        payload = json.dumps(state, indent=2, sort_keys=True)
        digest = hashlib.sha256(payload.encode('utf-8')).hexdigest()
        blob = {'data': state, 'hash': digest}
        SAVE_PATH.write_text(json.dumps(blob, indent=2))
        print('Game saved successfully!')
    except (OSError, TypeError, ValueError):
        print('Unable to save the game.')


def load_game() -> dict | None:
    try:
        if not SAVE_PATH.exists():
            print('No saved game found.')
            return None
        blob = json.loads(SAVE_PATH.read_text())
        expected = blob['hash']
        data = blob['data']
        if not isinstance(data, dict):
            print('Invalid save data. Starting fresh.')
            return None
        payload = json.dumps(data, indent=2, sort_keys=True)
        actual = hashlib.sha256(payload.encode('utf-8')).hexdigest()
        if actual != expected:
            print('WARNING: Save file looks tampered.')
            print('Starting fresh.')
            return None
        print('Game loaded successfully!')
        return data
    except (OSError, ValueError, KeyError, TypeError):
        print('Save file is corrupted. Starting fresh.')
        return None
