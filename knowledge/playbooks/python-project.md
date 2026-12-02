title: Write and run a Python program
keywords: python, script, program yaz, kod yaz, python script, otomasyon, automation, bot, scraper
1. Put the program in its own folder with a clear name; write the code to a file, do not cram it into a long python3 -c.
2. Dependencies: prefer apt packages (python3-NAME). If pip is needed, make a venv: python3 -m venv env, then env/bin/pip install.
3. Run it once with a small input and read the full output; fix errors from the traceback (last lines first).
4. Add timeouts to network calls and try/except around file and network work so one failure does not crash everything.
5. Long running: run with python3 -u and log to a file, or make a systemd service.
6. Show the user how to run it again (one command) in the summary.
Pitfalls: pip install into the system Python is refused on Bookworm; relative paths that break when started from another folder (use paths based on the script file).
