"""Run with: python3 speak/scripts/player_test.py"""
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import time
import unittest

SERVER = pathlib.Path(__file__).with_name("player.py")
LINK = "https://ta-01abc-8080-xyz.w.modal.host/token"

# Stand-ins for curl and the player. afplay has a fixed path, so on a Mac the
# server is told it runs on Linux, where it looks for ffplay.
CURL = """#!/bin/sh
echo curl >> "$TMPDIR/log"
[ -e "$TMPDIR/used" ] && { echo "curl: (22) error: 404" >&2; exit 22; }
while [ "$1" != -o ]; do shift; done
printf "$(cat "$TMPDIR/body")" > "$2"
"""
FFPLAY = """#!/bin/sh
for path; do :; done
echo "start $path" >> "$TMPDIR/log"
sleep "$(cat "$TMPDIR/seconds")" & child=$!
trap 'kill $child; echo killed >> "$TMPDIR/log"; exit 143' TERM
wait $child
echo end >> "$TMPDIR/log"
"""
LAUNCH = "import runpy, sys; sys.platform = 'linux'; runpy.run_path(sys.argv[1], run_name='__main__')"


class PlayerTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.dir = pathlib.Path(temp.name)
        for name, body in (("curl", CURL), ("ffplay", FFPLAY)):
            (self.dir / name).write_text(body)
            (self.dir / name).chmod(0o755)
        self.setup_clip("ID3 pretend clip", 0)
        self.server = subprocess.Popen(
            [sys.executable, "-c", LAUNCH, str(SERVER)], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True,
            env={"PATH": f"{self.dir}:{os.environ['PATH']}", "TMPDIR": str(self.dir), "SPEAK_WAIT": "1"})
        self.addCleanup(self.close)

    def close(self):
        if not self.server.stdin.closed:
            self.server.stdin.close()
        self.server.wait(5)
        self.server.stdout.close()

    def setup_clip(self, body, seconds):
        (self.dir / "body").write_text(body)
        (self.dir / "seconds").write_text(str(seconds))

    def log(self):
        file = self.dir / "log"
        return [line.split()[0] for line in file.read_text().splitlines()] if file.exists() else []

    def wait_for(self, event):
        limit = time.monotonic() + 5
        while event not in self.log():
            self.assertLess(time.monotonic(), limit, f"no {event} in {self.log()}")
            time.sleep(0.02)

    def send(self, method, id=None, **params):
        message = {"jsonrpc": "2.0", "method": method, "params": params}
        if id is not None:
            message["id"] = id
        self.server.stdin.write(json.dumps(message) + "\n")
        self.server.stdin.flush()

    def answer(self):
        return json.loads(self.server.stdout.readline())

    def start(self, source, id=1):
        self.send("tools/call", id, name="play", arguments={"source": source})

    def play(self, source):
        self.calls = getattr(self, "calls", 10) + 1
        self.start(source, self.calls)
        result = self.answer()["result"]
        return result["content"][0]["text"], result["isError"]

    def test_handshake_and_tools(self):
        self.send("initialize", 0, protocolVersion="2025-06-18")
        self.assertEqual(self.answer()["result"]["protocolVersion"], "2025-06-18")
        self.send("notifications/initialized")
        self.send("tools/list", 1)
        self.assertEqual([tool["name"] for tool in self.answer()["result"]["tools"]], ["play", "stop"])
        self.send("nonsense", 2)
        self.assertIn("error", self.answer())

    def test_link_is_downloaded_then_replayed_from_the_saved_path(self):
        text, failed = self.play(LINK)
        self.assertFalse(failed, text)
        path = text.split("Saved at ")[1]
        self.assertTrue(path.endswith(".mp3"))
        self.assertTrue(self.play(path)[0].startswith("Played on this computer"))
        self.assertEqual(self.log(), ["curl", "start", "end", "start", "end"])

    def test_used_link_says_to_make_a_new_one(self):
        (self.dir / "used").touch()
        text, failed = self.play(LINK)
        self.assertTrue(failed)
        self.assertIn("make a new one", text)
        self.assertEqual(self.log(), ["curl"])

    def test_other_hosts_and_files_are_refused(self):
        self.setup_clip("<html>", 0)
        for source in ("https://example.com/a.mp3", "https://evil.com/x.modal.host/", "http://a.modal.host/x", "a.mp3", "/etc/hosts", "/missing"):
            self.assertTrue(self.play(source)[1], source)
        self.assertEqual(self.log(), [])
        self.assertTrue(self.play(LINK)[1])
        self.assertEqual(self.log(), ["curl"])

    def test_cancelling_the_call_stops_the_sound(self):
        self.setup_clip("RIFF", 30)
        self.start(LINK, 7)
        self.wait_for("start")
        self.send("notifications/cancelled", requestId=7)
        self.assertIn("Stopped early", self.answer()["result"]["content"][0]["text"])
        self.wait_for("killed")

    def test_long_clip_plays_on_and_blocks_the_next_until_stopped(self):
        self.setup_clip("RIFF", 30)
        self.assertIn("Still playing", self.play(LINK)[0])
        text, failed = self.play(LINK)
        self.assertTrue(failed)
        self.assertIn("still playing", text)
        self.assertEqual(self.log(), ["curl", "start"])
        self.send("tools/call", 2, name="stop")
        self.assertEqual(self.answer()["result"]["content"][0]["text"], "Stopped.")
        self.wait_for("killed")
        self.setup_clip("RIFF", 0)
        self.assertIn("Played", self.play(LINK)[0])

    def test_closing_codex_stops_the_sound(self):
        self.setup_clip("RIFF", 30)
        self.start(LINK)
        self.wait_for("start")
        self.server.stdin.close()
        self.wait_for("killed")


if __name__ == "__main__":
    unittest.main()
