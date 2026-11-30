# Jarvis Level 1

A beginner-level, voice-enabled assistant for the command line, written in Python. You type a command and Jarvis responds out loud using text-to-speech.

## Commands
| Command | Action |
|---|---|
| `open chrome` | Launches Google Chrome (macOS) |
| `open youtube` | Opens YouTube in your default browser |
| `time` | Prints and speaks the current time |
| `exit` | Quits the assistant |

## Tech stack
Python 3, [pyttsx3](https://pypi.org/project/pyttsx3/), `webbrowser`, `datetime`

## Run locally
```bash
git clone https://github.com/PiyushKumarSingh2789/jarvis-level-1.git
cd jarvis-level-1
pip install -r requirements.txt
python3 main.py
```
Note: the `open chrome` command uses the macOS `open -a` command, so it works on macOS only.

## Roadmap
- Voice input (speech recognition) instead of typed commands
- Cross-platform app launching
- More commands (weather, web search, reminders)
