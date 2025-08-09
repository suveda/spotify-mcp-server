import requests
import json
import base64
import os
from dotenv import load_dotenv

load_dotenv()

CLIENT_ID = os.getenv("SPOTIFY_CLIENT_ID")
CLIENT_SECRET = os.getenv("SPOTIFY_CLIENT_SECRET")

def get_token():
   auth_string = CLIENT_ID + ":" + CLIENT_SECRET 
   auth_bytes = auth_string.encode("utf-8")
   auth_base64 = str(base64.b64encode(auth_bytes),"utf-8" )
   url= "https://accounts.spotify.com/api/token"
  
   headers = {
    "Authorization": "Basic " + auth_base64,
    "Content-Type": "application/x-www-form-urlencoded" 
    }
   data = {"grant_type": "client_credentials"}
   result = requests.post(url, headers=headers,data=data)
   json_result = json.loads(result.content) 
   token= json_result["access_token"]
   print(f"Got token: {token}")
   return token


def get_auth_token(token):
    return {"Authorization": "Bearer " + token}
  
token = get_token()

def get_songs(token):
   
   url= "https://api.spotify.com/v1/search"
  
   headers = {"Authorization": f"Bearer {token}"}
   result = requests.get(url, headers=headers,params={
        "q": "The Beatles",
        "type": "track",
        "limit": 10
    })
   tracks = result.json()['tracks']['items']
    
    # Print just the song names
   for track in tracks:
        
        print(track['name'])
   
   print(result.json())


def get_artists(token):
   
   url= "https://api.spotify.com/v1/search"
  
   headers = {"Authorization": f"Bearer {token}"}
   result = requests.get(url, headers=headers,params={
        "q": "The Beatles",
        "type": "artist",
        "limit": 10
    })
   artist = result.json()['artists']['items']
   
   print(artist)


#songs = get_songs(token)
arists = get_artists(token)

