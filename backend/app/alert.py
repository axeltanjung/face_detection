# alert.py
import requests

def alert(msg):
    requests.post("https://api.telegram.org/bot<TOKEN>/sendMessage",
        json={"chat_id":"<CHATID>","text":msg})
