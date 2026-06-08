from binance.client import Client
from dotenv import load_dotenv
import os
import time

load_dotenv()

API_KEY = os.getenv("API_KEY")
API_SECRET = os.getenv("API_SECRET")

client = Client(API_KEY, API_SECRET)

server_time = client.get_server_time()
client.timestamp_offset = server_time["serverTime"] - int(time.time() * 1000)

client.FUTURES_URL = "https://demo-fapi.binance.com/fapi"