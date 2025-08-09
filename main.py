import os
import spotipy
from mcp.server.fastmcp import FastMCP
from spotipy.oauth2 import SpotifyClientCredentials
from dotenv import load_dotenv
from typing import Dict, Any

load_dotenv()

# Initialize MCP server
mcp = FastMCP("spotify-server")

def get_spotipy():

    SPOTIFY_CLIENT_ID = os.getenv('SPOTIFY_CLIENT_ID')
    SPOTIFY_CLIENT_SECRET = os.getenv('SPOTIFY_CLIENT_SECRET')

    if not SPOTIFY_CLIENT_ID or not SPOTIFY_CLIENT_SECRET:
        raise ValueError("Missing Spotify credentials in environment variables")

    # Set up authentication
    client_credentials_manager = SpotifyClientCredentials(
        client_id=SPOTIFY_CLIENT_ID,
        client_secret=SPOTIFY_CLIENT_SECRET
    )

    sp = spotipy.Spotify(client_credentials_manager=client_credentials_manager)
    return sp

@mcp.tool()
def search_tracks(query:str, limit: int = 10) -> Dict[str, Any]:

    try: 
        sp = get_spotipy()

        result = sp.search(q=query, type="track", limit=limit)
    
        tracks = result['tracks']['items']

        track_list = []
        for track in tracks:
            track_list.append({
                'name': track['name'],
                'artist':track['artists'][0]['name'],
                'album':track['album']['name'],
                'spotify_id':track['id'],
                'popularity': track['popularity']

            })
        
        return {'tracks': track_list}
    
    except Exception as e:
        return {'error': f" Track Search failed: {str(e)}"}



@mcp.tool()
def search_artists(query:str, limit: int = 10) -> Dict[str, Any]:

    try: 
        sp = get_spotipy()

        result = sp.search(q=query, type="artist", limit=limit)
    
        artists = result['artists']['items']

        artist_list = []
        for artist in artists:
            artist_list.append({
                'name': artist['name'],
                'genres':artist['genres'],
                'popularity':artist['popularity'],
                'spotify_id':artist['id'],
                'followers': artist['followers']['total']

            })

        return {'artists': artist_list}
    
    except Exception as e:
        return {'error': f"Artist Search failed: {str(e)}"}





















def test_search_tracks():
    # Test the function directly
    result = search_tracks("The Beatles", 5)
    print("Test result:", result)
    
    # Test error handling
    error_result = search_tracks("", 5)  # Empty query
    print("Error test:", error_result)

def test_search_artists():
    # Test the function directly
    result = search_artists("The Beatles", 5)
    print("Test result:", result)
    
    # Test error handling
    error_result = search_artists("", 5)  # Empty query
    print("Error test:", error_result)

if __name__== "__main__":

    #mcp.run()
    #test_search_tracks()
    test_search_artists()

