import os
import subprocess
import contextlib
import io
import simpleaudio as sa
from rich.console import Console

console = Console()

BINFO = f"\n[bold blue]INFO[/bold blue]"
ERROR = f"\n[bold red]ERROR[/bold red]"

def speak(text):

    model_path = os.path.join("TTS_Synthesis", "piper", "model", "en-us.onnx")
    output_path = os.path.join("TTS_Synthesis", "output.wav")
    
    try:
        console.print(f"{BINFO} Speech Synthesizer is Synthesizing the AI response...")
        with contextlib.redirect_stdout(io.StringIO()):
            
            command = f'echo "{text}" | /piper/piper --model {model_path} --output_file {output_path}'
            subprocess.run(command, shell=True, check=True)
            
            return output_path
    
    except Exception as e:
        console.print(f"{ERROR} Error during Synthesizing: {e}")
        return None
    
    finally:
        console.print(f"{BINFO} Synthesis is completed!")
        console.print(f"{BINFO} TTS is playing the response from another thread (You can Interrupt by speaking)...")

def speak_and_play(text, stop_event):
    output_path = speak(text)
    play_audio(output_path, stop_event)
    os.remove(output_path)

def play_audio(file_path, stop_event):
    wave_obj = sa.WaveObject.from_wave_file(file_path)
    play_obj = wave_obj.play()
    while play_obj.is_playing():
        if stop_event.is_set():
            play_obj.stop()
            break
    play_obj.wait_done()

