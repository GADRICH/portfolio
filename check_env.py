import os
from dotenv import load_dotenv
print("Found .env:", load_dotenv())
print("MAIL_USERNAME:", os.environ.get("MAIL_USERNAME"))
print("MAIL_TO:", os.environ.get("MAIL_TO"))
print("Password length:", len(os.environ.get("MAIL_PASSWORD", "")))
