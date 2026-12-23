#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "modal>=1.7.1",
# ]
# ///
"""Run the OpenAI CLI in a disposable Modal sandbox.

    uv run openai-cli.py --setup
    uv run openai-cli.py images generate --prompt "A tiny cat" --name cat
    uv run openai-cli.py -i photo.png images edit --image photo.png --prompt "Make the sky purple"

It runs anywhere that is signed in to Modal: a computer after `modal setup`, a machine with
MODAL_TOKEN_ID and MODAL_TOKEN_SECRET set, or the runner behind Claude's Modal connector.
`--setup` leaves a copy of this file on the Modal volume, which is where the connector gets it.
"""

import argparse
import io
import os
import pathlib
import shutil
import signal
import subprocess
import sys
import threading
import time
import uuid

os.environ.setdefault("MODAL_ENVIRONMENT", "agents")

import modal  # after the line above, which it reads

NAME = "openai-cli"  # the app, image and volume
SECRET, KEY = "openai", "OPENAI_API_KEY"
MOUNT = "/work"
TIMEOUT = 900  # seconds a command may run

# The connector's runner lives for 90 seconds and shares no files with the user. There, stop
# waiting early and hand back a link, using the helper that only the runner has.
LINK_TOOL = shutil.which("modal-volume-url")
WAIT = 70 if LINK_TOOL else TIMEOUT + 60

# The CLI saves images to ~/Downloads/gpt-images unless told otherwise, so that is the run folder.
ENTRYPOINT = """
mkdir -p "$RUN" ~/Downloads && cd "$RUN" && ln -sfn "$PWD" ~/Downloads/gpt-images || exit 1
[ -f .stdin ] || exec openai "$@" < /dev/null
exec openai "$@" < .stdin
"""


def setup(app: modal.App, vol: modal.Volume) -> None:
    """Build the image with the latest CLI, publish it, and share this script."""
    path = "/root/.local/share/mise/shims:/root/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin"
    image = (
        modal.Image.debian_slim()
        .apt_install("ca-certificates", "coreutils", "curl", "git", "gnupg")
        .env({"PATH": path})
        .run_commands("curl -fsSL https://mise.run/bash | sh", "mise --version")
        .run_commands(
            "mise settings experimental=true",
            "mise settings minimum_release_age=0s",
            "mise use -g github:openai/openai-cli@latest",
            "openai --version",
            force_build=True,  # otherwise the cached layer keeps the old CLI
        )
    )
    with modal.enable_output():
        image = image.build(app=app)
    image.publish(NAME)
    with vol.batch_upload(force=True) as batch:
        batch.put_file(__file__, "openai-cli.py")
    print(f"published {NAME} in the {os.environ['MODAL_ENVIRONMENT']} environment")


def start(app: modal.App, vol: modal.Volume, run: str, args: list[str]) -> modal.Sandbox:
    # Modal adds the key to requests for api.openai.com after they leave the sandbox, and blocks
    # every other destination. Nothing inside the sandbox can read the key.
    route = modal.OutboundRoute
    secret = modal.Secret.from_name(SECRET, required_keys=[KEY])
    policy = modal.OutboundPolicy(
        allow_tls_decryption=True,
        routes=[
            route.https(
                domains=["api.openai.com"],
                header_replacements=[{"secret": secret, "headers": {"Authorization": f"Bearer ${KEY}"}}],
            ),
            route.any().block(),
        ],
    )
    return modal.Sandbox.create(
        "bash", "-c", ENTRYPOINT, "openai", *args,
        app=app,
        image=modal.Image.from_name(NAME),
        outbound_policy=policy,
        env={KEY: "injected-by-modal", "RUN": f"{MOUNT}/{run}"},
        volumes={MOUNT: vol},
        tags={"run": run},
        timeout=TIMEOUT,
    )  # fmt: skip


def follow(sb: modal.Sandbox) -> int | None:
    """Stream the output. Returns the exit code, or None if it is still running after WAIT."""

    def pump(source, target):
        for chunk in source:
            target.write(chunk)
            target.flush()

    streams = [(sb.stdout, sys.stdout), (sb.stderr, sys.stderr)]
    threads = [threading.Thread(target=pump, args=pair, daemon=True) for pair in streams]
    for thread in threads:
        thread.start()
    deadline = time.monotonic() + WAIT
    while (code := sb.poll()) is None and time.monotonic() < deadline:
        time.sleep(0.5)
    if code is not None:
        for thread in threads:
            thread.join(timeout=10)
    return code


def outputs(vol: modal.Volume, run: str, inputs: set[str]) -> list[str]:
    """Files in the run folder that this run made, relative to it."""
    try:
        entries = vol.listdir(run, recursive=True)
    except modal.exception.NotFoundError:
        return []
    files = [e.path.lstrip("/").removeprefix(run + "/") for e in entries if e.type.name == "FILE"]
    return sorted(f for f in files if f not in inputs | {".stdin"})


def save(vol: modal.Volume, run: str, file: str, out: pathlib.Path) -> pathlib.Path:
    """Download one file, without replacing anything that is already there."""
    wanted = target = out / file
    n = 1
    while target.exists():
        n += 1
        target = wanted.with_stem(f"{wanted.stem}-{n}")
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("xb") as f:
        vol.read_file_into_fileobj(f"{run}/{file}", f)
    return target


def add_note(vol: modal.Volume, text: str) -> None:
    """Keep what an agent learned about the CLI where every other agent can read it."""
    text = " ".join(text.split())
    if not 0 < len(text) <= 500:
        sys.exit("A note is one fact, of at most 500 characters.")
    path = f"notes/{time.strftime('%Y-%m-%d-%H%M%S', time.gmtime())}-{uuid.uuid4().hex[:4]}.md"
    with vol.batch_upload() as batch:  # one file for each note, so agents can't overwrite each other
        batch.put_file(io.BytesIO(text.encode()), path)
    print("saved", path)


def show_notes(vol: modal.Volume) -> None:
    for file in outputs(vol, "notes", set()):
        print(f"{file}: {b''.join(vol.read_file(f'notes/{file}')).decode()}")


def clean(vol: modal.Volume, run: str) -> None:
    try:
        vol.remove_file(run, recursive=True)
    except (modal.exception.NotFoundError, modal.exception.InvalidError):
        pass  # the run left no folder


def interrupted(signum: int, _frame) -> None:
    """Exit normally on Ctrl-C, or when an agent's tool stops the command, so that main() cleans up."""
    threading.excepthook = lambda _: None  # the streams are about to break
    sys.exit(128 + signum)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Run the OpenAI CLI in a disposable Modal sandbox. Put these options before the command."
    )
    parser.add_argument("--setup", action="store_true", help="build or update the sandbox image, then exit")
    parser.add_argument("-i", "--input", action="append", default=[], type=pathlib.Path, metavar="FILE",
                        help="copy a local file into the sandbox; the command refers to it by name only")  # fmt: skip
    parser.add_argument("-o", "--out", default=".", type=pathlib.Path, metavar="DIR",
                        help="where to save the files the command makes (default: this folder)")  # fmt: skip
    parser.add_argument("--stdin", action="store_true", help="pass standard input on to the command")
    parser.add_argument("--run", metavar="NAME", help="connector only: use this folder on the volume, "
                        "for example one that inputs were uploaded to")  # fmt: skip
    parser.add_argument("--resume", metavar="SANDBOX", help="connector only: go on waiting for a sandbox")
    parser.add_argument("--notes", action="store_true", help="print what agents have learned about the CLI")
    parser.add_argument("--add-note", metavar="TEXT", help="save one fact about the CLI for other agents")
    parser.add_argument("command", nargs=argparse.REMAINDER, help="arguments for openai")
    opts = parser.parse_args()
    args = opts.command[1:] if opts.command[:1] == ["--"] else opts.command
    if not (opts.setup or opts.resume or opts.notes or opts.add_note is not None or args):
        parser.error("give an OpenAI CLI command, such as: images generate --prompt 'A tiny cat'")
    names = [p.name for p in opts.input]
    if len(set(names)) < len(names):
        parser.error("two input files have the same name")
    if missing := [str(p) for p in opts.input if not p.is_file()]:
        parser.error(f"no such file: {', '.join(missing)}")

    app = modal.App.lookup(NAME, create_if_missing=True)
    vol = modal.Volume.from_name(NAME, create_if_missing=True)
    if opts.setup:
        setup(app, vol)
        return 0

    if opts.add_note is not None:
        add_note(vol, opts.add_note)
        return 0
    if opts.notes:
        show_notes(vol)
        return 0

    code, sb = None, None
    try:
        if opts.resume:
            sb = modal.Sandbox.from_id(opts.resume)
            run = sb.get_tags()["run"]
        else:
            run = opts.run or f"run-{uuid.uuid4().hex[:8]}"
            if opts.run:
                names += outputs(vol, run, set())  # uploaded earlier, so not made by this command
            if opts.input or opts.stdin:
                with vol.batch_upload() as batch:
                    for path in opts.input:
                        batch.put_file(path, f"{run}/{path.name}")
                    if opts.stdin:
                        batch.put_file(io.BytesIO(sys.stdin.buffer.read()), f"{run}/.stdin")
            sb = start(app, vol, run, args)
        code = follow(sb)
    finally:
        if sb and code is None and not LINK_TOOL:  # interrupted
            # The sandbox commits the volume as it ends, so delete the folder there first.
            sb.exec("rm", "-rf", f"{MOUNT}/{run}").wait()
            sb.terminate(wait=True)
            clean(vol, run)

    if code is None:
        print(f"Still running. Continue with: --resume {sb.object_id}", file=sys.stderr, flush=True)
        os._exit(75)  # the output streams are still open, so a normal exit would crash on them

    files = outputs(vol, run, set(names))
    if LINK_TOOL and (files or opts.run):  # keep the folder: for the download, or to use the uploads again
        if files:
            print("files:", *files, flush=True)
            path = [f"{run}/{files[0]}"] if len(files) == 1 else [run, "--archive"]
            subprocess.run([LINK_TOOL, "download", NAME, *path], check=True)
        print(f"When finished with these files, clean up with: modal volume rm -r {NAME} {run}")
        return code
    for file in files:
        print("saved", save(vol, run, file, opts.out), file=sys.stderr)
    clean(vol, run)
    return code


if __name__ == "__main__":
    for signum in (signal.SIGINT, signal.SIGTERM):
        signal.signal(signum, interrupted)
    try:
        sys.exit(main())
    except modal.exception.AuthError as error:
        sys.exit(f"{error}\nSign in to Modal with `modal setup`, or set MODAL_TOKEN_ID and MODAL_TOKEN_SECRET.")
    except modal.exception.NotFoundError as error:
        sys.exit(f"{error}\nIf the image is missing, build it with --setup.")
