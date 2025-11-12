import json
import requests
import configparser
from datetime import datetime
from pydantic import BaseModel
from langchain.tools import Tool

config = configparser.ConfigParser()
config.read('config.cfg')

class CalendarInput(BaseModel):
    event_name: str
    event_date: str  # Format: YYYY-MM-DD
    description: str = None
    location: str = None

def add_calendar_event(event_name: str, event_date: str, description: str = None, location: str = None) -> str:
    api_key = config.get('api_keys', 'google_calendar_api_key')
    base_url = config.get('calendar', 'google_calendar_url')
    
    url = f"{base_url}?key={api_key}"
    
    event_data = {
        'summary': event_name,
        'description': description,
        'start': {'date': event_date},
        'end': {'date': event_date},
        'location': location
    }
    
    headers = {'Content-Type': 'application/json'}
    
    response = requests.post(url, headers=headers, data=json.dumps(event_data))
    
    if response.status_code == 200:
        return f"Event '{event_name}' successfully added on {event_date}."
    else:
        return f"Failed to add event. Error: {response.text}"

def get_calendar_tool():
    return Tool(
        name="calendar_tool",
        func=add_calendar_event,
        description="Adds an event to the Google Calendar.",
        args_schema=CalendarInput
    )
