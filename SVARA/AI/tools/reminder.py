import os
import json
import configparser
from pydantic import BaseModel
from langchain.tools import Tool

config = configparser.ConfigParser()
config.read('config.cfg')

class ReminderInput(BaseModel):
    reminder_name: str
    due_date: str  # Format: YYYY-MM-DD
    description: str = None

def set_reminder(reminder_name: str, due_date: str, description: str = None) -> str:
    reminder_file = config.get('reminder', 'reminder_storage_file')
    if not os.path.exists(reminder_file):
        reminders = []
    else:
        with open(reminder_file, 'r') as file:
            reminders = json.load(file)

    reminder = {"name": reminder_name, "due_date": due_date, "description": description}
    reminders.append(reminder)

    with open(reminder_file, 'w') as file:
        json.dump(reminders, file)

    return f"Reminder '{reminder_name}' set for {due_date}."

def get_reminder_tool():
    return Tool(
        name="reminder_tool",
        func=set_reminder,
        description="Sets a reminder with a due date and stores it locally.",
        args_schema=ReminderInput
    )
