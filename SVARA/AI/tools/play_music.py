import os
import requests
import webbrowser
import subprocess
import configparser
from pydantic import BaseModel
from langchain.tools import Tool

config = configparser.ConfigParser()
config.read('config.cfg')

class MusicInput(BaseModel):
    song_name: str
    source: str  # 'youtube' or 'local'

def search_and_play_youtube(song_name: str) -> str:
    api_key = config.get('api_keys', 'youtube_api_key')
    youtube_search_url = config.get('music', 'youtube_search_url')

    params = {
        'part': 'snippet',
        'q': song_name,
        'key': api_key,
        'maxResults': 1,
        'type': 'video'
    }

    response = requests.get(youtube_search_url, params=params)
    data = response.json()

    if response.status_code == 200 and 'items' in data and len(data['items']) > 0:
        video_id = data['items'][0]['id']['videoId']
        video_url = f"https://www.youtube.com/watch?v={video_id}"
        webbrowser.open(video_url)
        return f"Playing '{song_name}' on YouTube."
    else:
        return f"No results found for '{song_name}' on YouTube."

def play_local_music(song_name: str) -> str:
    music_dir = config.get('music', 'music_directory')
    player = config.get('music', 'default_music_player')

    song_path = os.path.join(music_dir, song_name)
    
    if os.path.exists(song_path):
        subprocess.run([player, song_path])
        return f"Playing '{song_name}' from local files."
    else:
        return f"Song '{song_name}' not found in local directory."

def play_music(song_name: str, source: str) -> str:
    if source.lower() == 'youtube':
        return search_and_play_youtube(song_name)
    elif source.lower() == 'local':
        return play_local_music(song_name)
    else:
        return "Invalid source! Use 'youtube' or 'local'."

def get_music_tool():
    return Tool(
        name="music_tool",
        func=play_music,
        description="Plays music by name either from YouTube or from local files using VLC.",
        args_schema=MusicInput
    )
