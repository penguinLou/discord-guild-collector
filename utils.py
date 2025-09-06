import json, os
from discord import Guild

def save_users(guild: Guild, data_file: str):
    members = guild.members
    usernames = [member.name for member in members]
    os.makedirs(os.path.dirname(data_file), exist_ok=True)
    with open(data_file, "w", encoding="utf-8") as f:
        json.dump(usernames, f)
    print("لیست کاربران ذخیره شد.")

def load_users(data_file: str):
    if os.path.exists(data_file):
        with open(data_file, "r", encoding="utf-8") as f:
            return json.load(f)
    return []
