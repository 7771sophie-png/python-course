import os
from dotenv import load_dotenv

load_dotenv()

api_keys=os.getenv("MY API_KEYS")
name=os.getenv("NAME")

print(api_keys)
print(name)