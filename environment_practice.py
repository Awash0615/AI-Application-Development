import os
from dotenv import load_dotenv

load_dotenv()

app_name = os.getenv("APP_NAME")
environment = os.getenv("ENVIRONMENT")

print(f"App name: {app_name}")
print(f"Environment: {environment}")