import os
import tweepy
from dotenv import load_dotenv
load_dotenv()

def init_tweeter():
    client = tweepy.Client(
        consumer_key = f"{os.getenv("X_API_KEY")}",
        consumer_secret = f"{os.getenv("X_API_KEY_SECRET")}",
        access_token = f"{os.getenv("X_ACCESS_TOKEN")}",
        access_token_secret = f"{os.getenv("X_ACCESS_TOKEN_SECRET")}"
    )
    return client