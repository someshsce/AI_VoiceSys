import requests
from pydantic import BaseModel
from langchain.tools import Tool
import configparser

# Load config
config = configparser.ConfigParser()
config.read('config.cfg')

class CodingInput(BaseModel):
    code: str  # The code to execute
    language: str = "python"  # 'python' or 'jdoodle' (multiple languages)

def solve_coding_problem_locally(code: str) -> str:
    try:
        exec_globals = {}
        exec(code, exec_globals)
        return str(exec_globals.get('result', 'No result found'))
    except Exception as e:
        return f"Error executing code: {e}"

def solve_coding_problem_with_jdoodle(code: str, language: str = "python") -> str:
    api_key = config.get('api_keys', 'jdoodle_client_key')
    client_secret = config.get('api_keys', 'jdoodle_client_secret')
    jdoodle_url = config.get('jdoodle', 'jdoodle_url')

    data = {
        "clientId": api_key,
        "clientSecret": client_secret,
        "script": code,
        "language": language,
        "versionIndex": "0"
    }

    response = requests.post(jdoodle_url, json=data)
    
    if response.status_code == 200:
        result = response.json().get('output', 'No output returned')
        return result
    else:
        return f"Error: {response.status_code}, {response.text}"

def solve_coding_problem(code: str, language: str = "python") -> str:
    if language.lower() == 'python':
        return solve_coding_problem_locally(code)
    else:
        return solve_coding_problem_with_jdoodle(code, language)

def get_coding_solution_tool():
    return Tool(
        name="coding_solution_tool",
        func=solve_coding_problem,
        description="Solves coding problems either locally (Python) or using JDoodle API (multiple languages).",
        args_schema=CodingInput
    )
