import os

API_ID = int(os.getenv("API_ID", "22519605"))
API_HASH = os.getenv("API_HASH", "7793ba8b18b46901364e363344af0963")
BOT_TOKEN = os.getenv("BOT_TOKEN", "8315475964:AAG5-7DYVK5UiDXjdtFxT4O-kh0OAot8-SE")
OWNER_ID = int(os.getenv("OWNER_ID", "7827681835"))
LOGS_MAKER_UBOT = int(os.getenv("LOGS_MAKER_UBOT", "-1001574669983"))
BLACKLIST_CHAT = list(map(int, os.getenv("BLACKLIST_CHAT", "").split()))
MAX_BOT = int(os.getenv("MAX_BOT", "100"))
RMBG_API = os.getenv("RMBG_API", "V7XV5MNv2FToogU7TR8XKWYk")
AI_GOOGLE_API = os.getenv("AI_GOOGLE_API", "")
MONGO_URL = os.getenv(
    "MONGO_URL",
    "mongodb+srv://kikoes122:uJZwCxZ3fks35Avp@cluster1.tjjybly.mongodb.net/?retryWrites=true&w=majority&appName=Cluster1",
)

DEVS = [
    7827681835,
    7827681835,
]
