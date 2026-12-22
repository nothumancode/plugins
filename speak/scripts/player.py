#!/usr/bin/env python3
"""The `play` and `stop` tools for Codex: a stdio MCP server with no dependencies.

Codex runs a plugin's stdio servers on the user's computer and outside its
command sandbox, so this can download a clip and reach the speakers. Claude Code
does the same job with hooks/register.ts. Runs on Python 3.9, which macOS's
command line tools include.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time

MODAL_URL = re.compile(r"https://[a-z0-9.-]+\.modal\.host/")
# Codex gives up on a tool call after 60 seconds. Longer clips play on after the answer.
WAIT = float(os.environ.get("SPEAK_WAIT", 45))

PLAY = """Plays a finished speech clip aloud on the user's computer and returns when it ends, or after 45 seconds while a longer clip plays on.
Give it a clip's "url" from the speak skill's script, or the path of a clip it saved before. A Modal link works once: the tool downloads the clip, saves it and answers with the path, which plays it again."""

TOOLS = [
    {
        "name": "play",
        "description": PLAY,
        "inputSchema": {
            "type": "object",
            "properties": {"source": {
                "type": "string",
                "description": "A https://….modal.host/… clip link, or the absolute path of a saved MP3 or WAV clip",
            }},
            "required": ["source"],
            "additionalProperties": False,
        },
        # It fetches a link, so Codex asks the user first unless they allow it.
        "annotations": {"readOnlyHint": False, "destructiveHint": False, "openWorldHint": True},
    },
    {
        "name": "stop",
        "description": "Stops the clip that is playing. Use it when the user asks for quiet.",
        "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False},
        "annotations": {"readOnlyHint": False, "destructiveHint": False, "openWorldHint": False},
    },
]


class Failure(Exception):
    pass


def extension(path):
    with open(path, "rb") as file:
        head = file.read(3)
    if head == b"RIF":
        return ".wav"
    if head == b"ID3" or (len(head) > 1 and head[0] == 0xFF and head[1] >= 0xE0):
        return ".mp3"
    raise Failure(f"{path} is not an MP3 or WAV file.")


def player(path):
    if sys.platform == "darwin":
        return ["/usr/bin/afplay", path]
    for command in (["ffplay", "-nodisp", "-autoexit", "-loglevel", "error"], ["mpv", "--no-video", "--really-quiet"], ["paplay"]):
        if shutil.which(command[0]):
            return command + [path]
    raise Failure(f"This computer has no player (ffplay, mpv or paplay). Saved at {path}. Give the user a player link instead.")


def download(url, call):
    folder = os.path.join(tempfile.gettempdir(), "speak")
    os.makedirs(folder, mode=0o700, exist_ok=True)
    path = os.path.join(folder, str(time.time_ns()))
    curl = call.run(["curl", "-fsS", "--proto", "=https", "--max-time", "30", "-o", path, url])
    _, error = curl.communicate()
    if curl.returncode != 0:
        raise Failure(f"The clip did not download: {error.decode(errors='replace').strip()}. A link works once, for 15 minutes; make a new one.")
    named = path + extension(path)
    os.rename(path, named)
    return named


class Call:
    """One `play` call, with the process it is running."""

    def __init__(self):
        self.lock = threading.Lock()
        self.process = None
        self.stopped = False

    def run(self, command):
        env = dict(os.environ)
        # Codex passes on few variables, and Linux players find the sound server with this one.
        if sys.platform == "linux":
            env.setdefault("XDG_RUNTIME_DIR", f"/run/user/{os.getuid()}")
        with self.lock:
            if self.stopped:
                raise Failure("Stopped before it played.")
            self.process = subprocess.Popen(
                command, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, env=env)
            return self.process

    def stop(self):
        with self.lock:
            self.stopped = True
            if self.process and self.process.poll() is None:
                self.process.terminate()


class Server:
    def __init__(self):
        self.output = threading.Lock()
        self.speaker = threading.Lock()  # held while a clip plays, so clips never overlap
        self.calls = {}

    def send(self, message):
        with self.output:
            sys.stdout.write(json.dumps({"jsonrpc": "2.0", **message}) + "\n")
            sys.stdout.flush()

    def play(self, source, call):
        deadline = time.monotonic() + WAIT
        is_link = bool(MODAL_URL.match(source))
        if not is_link and not os.path.isabs(source):
            raise Failure("source must be a https://….modal.host/… link or the absolute path of a saved clip.")
        if not self.speaker.acquire(timeout=WAIT):
            raise Failure("The clip before this one is still playing. Call play again with the same source.")
        finished = threading.Event()
        errors = []
        try:
            path = download(source, call) if is_link else source
            extension(path)
            process = call.run(player(path))
        except BaseException:
            self.speaker.release()
            raise

        def wait():
            errors.append(process.communicate()[1].decode(errors="replace").strip())
            self.speaker.release()
            finished.set()

        threading.Thread(target=wait, daemon=True).start()
        if not finished.wait(max(0, deadline - time.monotonic())):
            return f"Still playing on this computer; it will finish by itself. Saved at {path}"
        if call.stopped:
            return f"Stopped early. Saved at {path}"
        if process.returncode != 0:
            raise Failure(f"The clip did not play: {errors[0] or f'exit {process.returncode}'}. Saved at {path}")
        return f"Played on this computer. Saved at {path}"

    def stop_all(self):
        for call in list(self.calls.values()):
            call.stop()

    def run_play(self, id, source, call):
        try:
            text, failed = self.play(source, call), False
        except (Failure, OSError) as error:
            text, failed = str(error), True
        self.send({"id": id, "result": {"content": [{"type": "text", "text": text}], "isError": failed}})
        # Keep a clip that plays on within reach of `stop`.
        if call.process:
            call.process.wait()
        self.calls.pop(id, None)

    def handle(self, message):
        method, id, params = message.get("method"), message.get("id"), message.get("params") or {}
        if method == "notifications/cancelled":
            call = self.calls.get(params.get("requestId"))
            if call:
                call.stop()
        elif id is None or method is None:
            pass
        elif method == "initialize":
            self.send({"id": id, "result": {
                "protocolVersion": params.get("protocolVersion", "2025-06-18"),
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "speak", "version": "1.1.0"},
            }})
        elif method == "ping":
            self.send({"id": id, "result": {}})
        elif method == "tools/list":
            self.send({"id": id, "result": {"tools": TOOLS}})
        elif method == "tools/call" and params.get("name") == "play":
            call = self.calls[id] = Call()
            source = str((params.get("arguments") or {}).get("source", ""))
            threading.Thread(target=self.run_play, args=(id, source, call), daemon=True).start()
        elif method == "tools/call" and params.get("name") == "stop":
            text = "Stopped." if self.calls else "Nothing is playing."
            self.stop_all()
            self.send({"id": id, "result": {"content": [{"type": "text", "text": text}]}})
        else:
            self.send({"id": id, "error": {"code": -32601, "message": f"Unknown method or tool: {method}"}})


def main():
    server = Server()
    try:
        for line in sys.stdin:
            if line.strip():
                server.handle(json.loads(line))
    finally:
        server.stop_all()


if __name__ == "__main__":
    main()
