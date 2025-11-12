import time
import threading
from STT_Recognition import MainSpeechModule as sr
from STT_Recognition import Speech as stt
from AI.Text import ChatWithOllama as chat
from TTS_Synthesis.CoquiTTS import speak_and_play
from rich.markdown import Markdown
from rich.console import Console

console = Console()

YINFO = f"\n[bold yellow]INFO[/bold yellow]"
BINFO = f"\n[bold blue]INFO[/bold blue]"
ERROR = f"\n[bold red]ERROR[/bold red]"
USER = f"\n[bold cyan]USER[/bold cyan]"
AI = f"\n[bold purple]AI[/bold purple]"
SYS = f"\n[bold pink]SYSTEM[/bold pink]"

tts_thread = None
tts_stop_event = threading.Event()

def speak_in_thread(msg):
    global tts_thread, tts_stop_event
    tts_stop_event.clear()
    tts_thread = threading.Thread(target=speak_and_play, args=(msg, tts_stop_event))
    tts_thread.start()

def MainLoop(r):
    """
    Main loop function to handle continuous interaction.
    """
    with sr.Microphone() as source:
        while True:
            console.print(f"{BINFO} Listening for Human Call....")
            
            if stt.listen_for_wake_word(r, source):
                console.print(f"{BINFO} Human Call detected, start listening for command...")
                last_interaction_time = time.time()
                system_active = True

                while system_active:
                    if time.time() - last_interaction_time > stt.INACTIVITY_TIMEOUT:
                        console.print(f"{YINFO} No interaction detected for a long time. Returning to wake word detection.")
                        system_active = False
                        break
                    
                    with console.status(f"\n[bold green]Listening...[/bold green]") as status:
                        audio = stt.capture_audio(r, source)
                        if audio:
                            if stt.voice_activity_detection(r, audio):

                                if tts_thread and tts_thread.is_alive():
                                    tts_stop_event.set()
                                    tts_thread.join()
                                    console.print(f"{YINFO} TTS stopped due to new voice activity.")
                                
                                console.print(f"{BINFO} Voice Activity detected")
                                status.update(f"\n[bold green]Processing your speech to text...[/bold green]")
                                last_interaction_time = time.time()
                                text = stt.stt_convert(r, audio)
                                
                                if text:
                                    console.print(f"{USER}{text}")
                                    
                                    normalized_text = text.strip().lower()
                                    if normalized_text in ["stop", "stop.", "keep quiet", "quiet", "stop speaking.", "stop speaking"]:
                                        console.print(f"{SYS} Stoping.....")
                                        system_active = True
                                        continue
                                    
                                    status.update(f"\n[bold green]Processing your query...[/bold green]")
                                    msg = chat.TextAI(text)
                                    if msg:
                                        console.print(f"{AI} ", Markdown(msg), end="")
                                        # status.update(f"\n[bold green]Synthesizing your response...[/bold green]")
                                        speak_in_thread(msg)

                                    else:
                                        status.stop()
                                        console.print(f"{YINFO} Failed to generate response.")
                                else:
                                    status.stop()
                                    console.print(f"{YINFO} Failed to convert speech to text.")
                        else:
                            status.stop()
                            console.print(f"{YINFO} Failed to capture audio.")
                        
                        time.sleep(0.1)

if __name__ == "__main__":
    model_base_path = 'STT_Recognition'
    r = sr.Recognizer(model_base_path)
    try:
        MainLoop(r)
    except KeyboardInterrupt:
        console.print(f"{BINFO} Program interrupted by user.")
