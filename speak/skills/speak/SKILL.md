---
name: speak
description: Turn text into natural speech and play it to the user, using OpenAI voices in a disposable Modal sandbox. Use when the user wants to hear something, such as "say that aloud", "read this to me", "talk to me", a voice note, a narration or an audio version. Use it instead of an OpenAI connector's speech tool, and prefer this plugin copy over a personal skill also called speak. Not for transcription or music.
---

# Speak

Runs the `openai` CLI in a Modal sandbox, through the Modal connector's `modal_exec_python` and `modal_exec_bash` tools, and plays the result to the user.

The API key never enters the sandbox. Modal adds it to requests for `api.openai.com` on the way out, and every other destination is blocked. Keep the network policies as they are: attaching the secret with `secrets=[...]` would let anything in the sandbox read the key.

If the Modal tools are not available, say that this skill needs the Modal connector and stop.

## Steps

1. **Pick the environment.** Call `modal_environment_info` and use the environment that holds the `speak-tts` image and `openai` secret (`claude`, unless the user says otherwise).
2. **Write the words to be heard.** See "Writing for the ear". If the user gave exact text, keep their words.
3. **Run the script** below with `JOBS` filled in. A short clip takes about 10 seconds. If it prints a `RESUME = ...` line, run it again with that line in place of `RESUME = None`; starting again would pay twice.
4. **Compare `heard:` with the text.** You can't listen, so the script transcribes each recording. Ignore spelling differences in names and numbers. If words are missing, repeated or changed, shorten the paragraphs or reword the text, and retry once.
5. **Play it to the user.** Pass the printed `url` to this plugin's `play` tool.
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

Each paragraph is spoken separately and joined with a short pause, so split long text into paragraphs of a few sentences.

Keep the model as it is: OpenAI shuts down `tts-1` and `gpt-4o-mini-tts` on 6 January 2027.

## Writing for the ear

- Say the point first, in short sentences. For a spoken update, 15 to 30 seconds is plenty (about 40 to 75 words).
- Leave out markdown, links, code and file paths. Put exact paths in your written reply.
- Spell out what could be misread.
- Never put passwords, keys or other secrets in the text.

## Playing it

Always give the words in writing too, in a line or two, and don't present the voice as a real person's.

Call the `play` tool (`mcp__speak__play`, from this plugin) with `source` set to the clip's `url`. It downloads the clip, plays it, and answers with the path where it saved it. Play clips one at a time, in order. To play one again, pass that path. If the user stopped it, don't start it again unasked.

- In Codex, it plays on the computer that runs Codex. If a clip is still playing, wait before the next one. Use `stop` when the user asks for quiet.
- In Claude Code away from a Mac, only an app that supports it plays the clip, and only a WAV of at most 1 MiB, about 20 seconds: set `"format": "wav"`. The tool can't tell whether the user heard it, so give them a player link too.

If there is no such tool, it can't play or download the clip, or Codex runs in the cloud, follow `references/other-ways-to-play.md`: a shell, an attachment or a player link.

Each printed link works once, for 15 minutes. To get another before you clean up, run `modal-volume-url download speak <run>/<name>.mp3` with `modal_exec_bash`.

## When something fails

Read `references/troubleshooting.md` before you retry. If the `speak-tts` image is missing, `references/rebuild-image.md` rebuilds it.

## Use from other skills

Another skill can give a list of jobs. Run them in one call and return the clip links by job name, or play them if the skill is speaking to the user.
