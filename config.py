import os

API_TOKEN = os.getenv("DATS_TOKEN", "")
BASE_URL = os.getenv("DATS_URL", "https://games-test.datsteam.dev")
DEBUG = False
SAFE_BUFFER_SEC = 0.35
