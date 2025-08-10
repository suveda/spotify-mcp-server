import os
import spotipy
from mcp.server.fastmcp import FastMCP
from spotipy.oauth2 import SpotifyClientCredentials
from dotenv import load_dotenv
from typing import Dict, Any
import asyncio
import logging


load_dotenv()

# Initialize MCP server
mcp = FastMCP("spotify-server")

# Initialize logging
logging.basicConfig(level=logging.INFO)

def get_spotipy():
    """
    Initialize and return a Spotipy client instance.
    """
    try:
        SPOTIFY_CLIENT_ID = os.getenv('SPOTIFY_CLIENT_ID')
        SPOTIFY_CLIENT_SECRET = os.getenv('SPOTIFY_CLIENT_SECRET')

        if not SPOTIFY_CLIENT_ID or not SPOTIFY_CLIENT_SECRET:
            logging.error("Missing Spotify credentials in environment variables")
            raise ValueError("Missing Spotify credentials in environment variables")

        # Set up authentication
        client_credentials_manager = SpotifyClientCredentials(
            client_id=SPOTIFY_CLIENT_ID,
            client_secret=SPOTIFY_CLIENT_SECRET
        )

        sp = spotipy.Spotify(client_credentials_manager=client_credentials_manager)
        logging.info("Successfully initialized Spotipy client")
        return sp

    except Exception as e:
        logging.error(f"Error initializing Spotipy client: {e}")
        raise

@mcp.tool()
async def search_tracks(query:str, limit: int = 10) -> Dict[str, Any]:
    """
    Search for tracks on Spotify.

    Args:
        query (str): The search query.
        limit (int): The number of results to return.

    Returns:
        Dict[str, Any]: A dictionary containing track details or an error message.
    """
    try: 
        sp = get_spotipy()

        loop = asyncio.get_event_loop()
        result = await loop.run_in_executor(None, sp.search, query, "track", limit)
    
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
        
        logging.info(f"Successfully retrieved {len(track_list)} tracks")
        return {'tracks': track_list}
    
    except spotipy.exceptions.SpotifyException as se:
        logging.error(f"Spotify API error during track search: {se}")
        return {'error': "Spotify API error occurred. Please try again later."}
    
    except Exception as e:
        logging.error(f"Unexpected error during track search: {e}")
        return {'error': f" Track Search failed: {str(e)}"}



@mcp.tool()
async def search_artists(query:str, limit: int = 10) -> Dict[str, Any]:
    """
    Search for artists on Spotify.

    Args:
        query (str): The search query.
        limit (int): The number of results to return.

    Returns:
        Dict[str, Any]: A dictionary containing artist details or an error message.
    """

    try: 
        sp = get_spotipy()

        loop = asyncio.get_event_loop()
        result = await loop.run_in_executor(None, sp.search, query, "artist", limit)
    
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
           
        logging.info(f"Successfully retrieved {len(artist_list)} artists")
        return {'artists': artist_list}
    
    except spotipy.exceptions.SpotifyException as se:
        logging.error(f"Spotify API error during artist search: {se}")
        return {'error': "Spotify API error occurred. Please try again later."}
    
    except Exception as e:
        logging.error(f"Unexpected error during artist search: {e}")
        return {'error': f"Artist Search failed: {str(e)}"}

@mcp.tool()
async def get_track_details(spotify_id: str) -> Dict[str, Any]:
    """
    Get details of a specific track on Spotify.

    Args:
        track_id (str): The Spotify ID of the track.

    Returns:
        Dict[str, Any]: A dictionary containing track details or an error message.
    """

    try: 

        sp = get_spotipy()

        loop = asyncio.get_event_loop()
        track = await loop.run_in_executor(None, sp.track, spotify_id)

        track_details = {
            'name': track['name'],
            'artist':track['artists'][0]['name'],
            'album':track['album']['name'],
            'spotify_id':track['id'],
            'popularity': track['popularity'],
            'duration_ms': track['duration_ms'],
            'release_date': track['album']['release_date'],
            'external_urls': track['external_urls']
        }

        return {'track_details': track_details}

    except spotipy.exceptions.SpotifyException as se:
        logging.error(f"Spotify API error while fetching track details: {se}")
        return {'error': "Spotify API error occurred. Please try again later."}

    except Exception as e:
        logging.error(f"Unexpected error while fetching track details: {e}")
        return {'error': f"Get Track Details failed: {str(e)}"}


















def test_search_tracks():
    # Test the function directly
    result = asyncio.run(search_tracks("The Beatles", 5))
    print("Test result:", result)
    
    # Test error handling
    error_result = search_tracks("", 5)  # Empty query
    print("Error test:", error_result)

def test_search_artists():
    # Test the function directly
    result = asyncio.run(search_artists("The Beatles", 5))
    print("Test result:", result)
    
    # Test error handling
    error_result = search_artists("", 5)  # Empty query
    print("Error test:", error_result)

def test_get_track_details():
    # Test the function directly
    result = asyncio.run(get_track_details("3KkXRkHbMCARz0aVfEt68P"))  # Example Spotify track ID
    print("Test result:", result)
    
    # Test error handling
    error_result = get_track_details("invalid_id")  # Invalid ID
    print("Error test:", error_result)

if __name__== "__main__":

    #mcp.run()
    #test_search_tracks()
    #test_search_artists()
    test_get_track_details()

