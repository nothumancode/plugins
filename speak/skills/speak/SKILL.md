---
name: speak
description: Turn text into natural speech and play it to the user, using OpenAI voices in a disposable Modal sandbox. Use when the user wants to hear something, such as "say that aloud", "read this to me", "talk to me", a voice note, a narration or an audio version. Use it instead of an OpenAI connector's speech tool, and prefer this plugin copy over a personal skill also called speak. Not for transcription or music.
---

# Speak

Runs the `openai` CLI in a Modal sandbox, through the Modal connector's `modal_exec_python` and `modal_exec_bash` tools, and plays the result to the user. The sandbox image, `speak-tts`, holds the CLI and mise. Its audio tools (ffmpeg, ALSA) come from a nix flake that mise's built-in Nix (`mise nix`, from jdix) installed, so there is no separate Nix.

The API key never enters the sandbox. Modal adds it to requests for `api.openai.com` on the way out, and every other destination is blocked. Keep the network policies as they are: attaching the secret with `secrets=[...]` would let anything in the sandbox read the key.

If the Modal tools are not available, say that this skill needs the Modal connector and stop.

## Steps

1. **Pick the environment.** Call `modal_environment_info` and use the environment that holds the `speak-tts` image and `openai` secret (`claude`, unless the user says otherwise).
2. **Write the words to be heard.** See "Writing for the ear". If the user gave exact text, keep their words.
3. **Run the script** below with `JOBS` filled in. A short clip takes about 10 seconds. If it prints a `RESUME = ...` line, run it again with that line in place of `RESUME = None`; starting again would pay twice.
4. **Compare `heard:` with the text.** You can't listen, so the script transcribes each recording. Ignore spelling differences in names and numbers. If words are missing, repeated or changed, shorten the paragraphs or reword the text, and retry once.
5. **Play it to the user.** In Claude Code, pass the printed `url` to this plugin's `play` tool. Otherwise see "Playing it".
6. **Clean up** with `modal_exec_bash`: `modal volume rm -r speak <run>`, using the run ID the script printed. Delete only runs made for this request.

## Script

Change only `JOBS` and `RESUME`.

```python
import json, re, shlex, subprocess, time, uuid
import modal

JOBS = [
    {"name": "update", "text": "..."},
]
RESUME = None

VOLUME, MOUNT, WAIT = "speak", "/work", 45
MODEL, VOICE = "gpt-realtime-2.1-mini", "marin"
start = time.time()

def script(job, out):
    parts = [p.strip() for p in re.split(r"\n\s*\n", job["text"]) if p.strip()]
    file = f"{out}/{job['name']}.{job.get('format', 'mp3')}"
    lines = ["set -uo pipefail", "source /opt/speak/env.sh", f"mkdir -p {out} /tmp/a && cd /tmp/a",
             "part() { local n=${1}; shift; openai audio speak -o $n.wav \"$@\" >/dev/null && "
             "openai audio transcribe --model gpt-transcribe --file $n.wav --transform text -r > $n.txt; }",
             "pids=()"]
    for i, text in enumerate(parts):
        args = ["--model", job.get("model", MODEL), "--voice", job.get("voice", VOICE), "--input", text]
        for key in ("instructions", "speed"):
            if key in job:
                args += ["--" + key, str(job[key])]
        lines.append(f"part {i:03d} {shlex.join(args)} & pids+=($!)")
    pads = "".join(f"[{i}:a]apad=pad_dur=0.4[p{i}];" for i in range(len(parts)))
    joined = "".join(f"[p{i}]" for i in range(len(parts)))
    lines += ['for p in "${pids[@]}"; do wait "$p" || exit 1; done',
              "ffmpeg -loglevel error -y " + " ".join(f"-i {i:03d}.wav" for i in range(len(parts)))
              + f" -filter_complex '{pads}{joined}concat=n={len(parts)}:v=0:a=1' -b:a 64k {file} || exit 1",
              f"echo seconds: $(ffprobe -v error -show_entries format=duration -of csv=p=0 {file})",
              "echo heard:; cat *.txt"]
    return "\n".join(lines)

if RESUME:
    run = RESUME["run"]
    boxes = {n: modal.Sandbox.from_id(i) for n, i in RESUME["boxes"].items()}
else:
    app = modal.App.lookup("speak", create_if_missing=True)
    vol = modal.Volume.from_name(VOLUME, create_if_missing=True)
    run = "run-" + uuid.uuid4().hex[:8]
    route = modal.OutboundRoute
    policy = modal.OutboundPolicy(allow_tls_decryption=True, routes=[
        route.https(domains=["api.openai.com"], header_replacements=[{
            "secret": modal.Secret.from_name("openai"),
            "headers": {"Authorization": "Bearer $OPENAI_API_KEY"}}]),
        route.any().block()])
    boxes = {job["name"]: modal.Sandbox.create(
        "bash", "-c", script(job, f"{MOUNT}/{run}"),
        app=app, image=modal.Image.from_name("speak-tts"), outbound_policy=policy, cpu=1,
        env={"OPENAI_API_KEY": "injected-by-modal"}, volumes={MOUNT: vol}, timeout=600) for job in JOBS}

while time.time() - start < WAIT and any(b.poll() is None for b in boxes.values()):
    time.sleep(0.5)
codes = {n: b.poll() for n, b in boxes.items()}
for n, code in codes.items():
    if code is not None:
        print(f"== {n}: exit {code}\n" + (boxes[n].stdout.read() + boxes[n].stderr.read()[-800:]).strip())
if None in codes.values():
    print("RESUME =", json.dumps({"run": run, "boxes": {n: b.object_id for n, b in boxes.items()}}))
elif 0 in codes.values():
    print("run:", run)
    for job in JOBS:
        if codes.get(job["name"]) == 0:
            path = f"{run}/{job['name']}.{job.get('format', 'mp3')}"
            print(subprocess.run(["modal-volume-url", "download", VOLUME, path],
                                 capture_output=True, text=True).stdout)
```

## Job options

| Key | Values |
|---|---|
| `name` | Required, different for every job. Becomes the file name: letters, digits, `-` and `_` only |
| `text` | Required. Plain text; no escaping needed. A blank line starts a new paragraph |
| `voice` | `marin` (default), `cedar`, `alloy`, `ash`, `ballad`, `coral`, `echo`, `sage`, `shimmer`, `verse` |
| `instructions` | How to read it: "Calm and unhurried", "Bright, like a radio host" |
| `speed` | 0.25 to 1.5; the default is 1 |
| `format` | `mp3` (default) or `wav`. See "Playing it" for when to use `wav` |

One job is one recording. Each paragraph is spoken separately and joined with a short pause, so split long text into paragraphs of a few sentences. Very long or repetitive paragraphs can make the voice lose its place.

Keep the model as it is. The CLI marks the older speech models (`tts-1`, `gpt-4o-mini-tts`) as deprecated, with shutdown on 6 January 2027.

## Writing for the ear

- Say the point first, in short sentences. For a spoken update, 15 to 30 seconds is plenty (about 40 to 75 words).
- Leave out markdown, links, code and file paths. Say "the login file", and put the exact path in your written reply.
- Spell out what could be misread, such as symbols and unusual abbreviations.
- Never put passwords, keys or other secrets in the text.

## Playing it

Use the first of these that works where you are running. Always give the words in writing too, in a line or two, and don't present the voice as a real person's.

1. **The `play` tool** (`mcp__speak__play`, from this plugin's mod): call it with `source` set to the clip's `url`. It downloads the clip, plays it, and answers with the path where it saved it. Play clips one at a time, in order. To play one again, pass that path. If the user stopped it, don't start it again unasked.
   - On macOS it plays MP3 and WAV through the computer's speakers.
   - In a Linux, Windows or cloud session, only an app that supports it can play the clip, and only a WAV of at most 1 MiB, about 20 seconds. Set `"format": "wav"` on the job and keep it short. The tool can't tell whether the user heard it, so give them the player link too.
2. **A shell on the user's own computer:** run the printed `curl_example` in a new, empty folder, and play the file with `afplay` on macOS or `ffplay -nodisp -autoexit`, `mpv` or `paplay` on Linux.
3. **Attaching files:** download the same way and attach the file.
4. **None of these, or the download is blocked:** run the player script below and give the user the link it prints. If you control a browser that the user can see, open the link there; it starts playing when the page is visible, or when they press play.

Each printed link works once, for 15 minutes. To get another before you clean up, run `modal-volume-url download speak <run>/<name>.mp3` with `modal_exec_bash`.

The player link needs no sign-in, so anyone who has it can listen until it expires. Tell the user when it expires. For private content, use one of the other options, or ask first.

```python
import uuid
import modal

RUN, TITLE, HOURS = "run-...", "A short title", 4  # HOURS: at most 24

PAGE = r"""
import base64, html, pathlib, sys
run, token, title = sys.argv[1:]
clips = "".join(
    f'<h2>{html.escape(f.stem)}</h2><audio controls {"autoplay" if i == 0 else ""} '
    f'src="data:audio/{"wav" if f.suffix == ".wav" else "mpeg"};base64,{base64.b64encode(f.read_bytes()).decode()}"></audio>'
    for i, f in enumerate(sorted(pathlib.Path("/work", run).glob("*.*"), key=lambda f: f.stat().st_mtime)))
www = pathlib.Path("/tmp/www")
(www / token).mkdir(parents=True)
(www / "index.html").write_text("")
(www / token / "index.html").write_text(
    '<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width">'
    '<meta name="robots" content="noindex"><meta name="color-scheme" content="light dark">'
    f'<title>{html.escape(title)}</title><style>body{{font:17px/1.5 system-ui;max-width:36rem;margin:12vh auto;padding:0 1rem}}'
    f'audio{{width:100%}}h2{{font-size:1rem;margin:2rem 0 .5rem}}</style><h1>{html.escape(title)}</h1>{clips}')
"""
token = uuid.uuid4().hex
sb = modal.Sandbox.create(
    "bash", "-c", 'python3 -c "${0}" "$@" && exec python3 -m http.server 8080 -d /tmp/www',
    PAGE, RUN, token, TITLE,
    app=modal.App.lookup("speak"), image=modal.Image.from_name("speak-tts"),
    volumes={"/work": modal.Volume.from_name("speak")}, encrypted_ports=[8080],
    outbound_policy=modal.OutboundPolicy(routes=[modal.OutboundRoute.any().block()]),
    timeout=HOURS * 3600)
print("listen:", f"{sb.tunnels()[8080].url}/{token}/")
print("player:", sb.object_id)
```

The page holds its own copy of the audio, so you can clean up the run once the link opens. The player stops by itself. To stop it early, run `modal.Sandbox.from_id("<player>").terminate()`.

## When something fails

- **Exit code other than 0:** the CLI's message is printed beside it. Fix the cause before retrying. If OpenAI refused the content, tell the user; don't reword the text to get round the refusal.
- **401:** the `openai` secret is missing `OPENAI_API_KEY`, or the key is no longer valid. Ask the user to update it in Modal. Never ask for the key in chat.
- **The connector call timed out:** the sandbox may still have finished. Look for the newest run with `modal volume ls speak` before starting again.
- **The download is refused with a 403:** this machine's network settings don't allow `*.w.modal.host`. Use the player link, and tell the user that allowing that host makes direct playback and attachments work.
- **Image `speak-tts` not found:** rebuild it with the script below, in the user's environment. Tell the user first. The same script updates mise and the CLI to their latest versions.

## Rebuilding the image

Takes about a minute. If it prints a `RESUME = ...` line, run it again with that line in place of `RESUME = None`. It publishes `speak-tts` only if every tool ran, including a test tone played through ALSA's null device (a sandbox has no sound card).

```python
import json, time
import modal

RESUME = None

BUILD = r"""set -euo pipefail
curl -fsSL https://mise.run/bash | sh
ln -sf /root/.local/bin/mise /usr/local/bin/mise
mise self-update -y --no-plugins --minimum-release-age 0s
mise use -g github:openai/openai-cli@latest
ln -sf /root/.local/share/mise/shims/openai /usr/local/bin/openai
mkdir -p /opt/speak && cd /opt/speak
cat > mise.toml <<'EOF'
[settings]
experimental = true
EOF
cat > flake.nix <<'EOF'
{
  description = "Audio tools for the speak skill";
  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-26.05";
  outputs = { nixpkgs, ... }:
    let pkgs = nixpkgs.legacyPackages.x86_64-linux;
    in {
      devShells.x86_64-linux.default = pkgs.mkShellNoCC {
        packages = [ pkgs.alsa-lib pkgs.alsa-utils pkgs.ffmpeg-headless ];
      };
    };
}
EOF
cat > flake.lock <<'EOF'
{"nodes": {"nixpkgs": {
  "locked": {"type": "github", "owner": "NixOS", "repo": "nixpkgs",
    "rev": "d2459b10f99a84d4807eb2be29a0bb2ff2330323", "lastModified": 1797892221,
    "narHash": "sha256-prwHy0C0QfNuCFloU3kYw4FWSNToAoMHHJ2wrAoMJSw="},
  "original": {"type": "github", "owner": "NixOS", "repo": "nixpkgs", "ref": "nixos-26.05"}},
  "root": {"inputs": {"nixpkgs": "nixpkgs"}}}, "root": "root", "version": 7}
EOF
mise trust -y
mise nix dev -- ffmpeg -version | head -1
mise env --flake -s bash > env.sh
source env.sh
ffmpeg -loglevel error -f lavfi -i sine=d=1 /tmp/t.wav
aplay -q -D null /tmp/t.wav && rm /tmp/t.wav
mise --version; openai --version
"""
start = time.time()
if RESUME:
    sb = modal.Sandbox.from_id(RESUME)
else:
    app = modal.App.lookup("speak", create_if_missing=True)
    base = modal.Image.debian_slim().apt_install("curl", "ca-certificates", "git", "xz-utils", "bubblewrap")
    sb = modal.Sandbox.create("bash", "-c", '(bash -c "${0}") > /tmp/build.log 2>&1; echo $? > /tmp/code; sleep infinity',
                              BUILD, app=app, image=base, cpu=4, memory=8192, timeout=1800)
while time.time() - start < 35 and sb.exec("test", "-f", "/tmp/code").wait():
    time.sleep(2)
log = sb.exec("bash", "-c", "tail -c 1500 /tmp/build.log; echo; cat /tmp/code").stdout.read()
print(log)
if sb.exec("test", "-f", "/tmp/code").wait():
    print("RESUME =", json.dumps(sb.object_id))
else:
    if log.split()[-1] == "0":
        sb.snapshot_filesystem(ttl=None).publish("speak-tts")
        print("published speak-tts")
    sb.terminate()
```

`env.sh` saves the flake shell's environment, so each clip skips the 10 to 20 seconds that `mise x --flake` spends checking the store. That is safe only while the image holds one flake. To add an audio tool, add it to `packages` and rebuild. To move to newer packages, change `rev`, `lastModified` and `narHash` together, using the values from `mise x github:jdx/jdix -- jdix prefetch --json github:NixOS/nixpkgs/nixos-26.05` (`hash` there is `narHash`). `jdix lock` could not lock this nixpkgs in version 1.1.0, which is why the lock file is written by hand.

## Use from other skills

Another skill can ask for speech by giving a list of jobs: a name, the text, and a voice or instructions if they matter. Run them all in one call and return the clip links by job name, or play them if the skill is speaking to the user.