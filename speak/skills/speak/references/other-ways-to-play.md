# Other ways to play a clip

Use the first of these that works where you are running.

1. **A shell on the user's own computer:** run the printed `curl_example` in a new, empty folder, and play the file with `afplay` on macOS or `ffplay -nodisp -autoexit`, `mpv` or `paplay` on Linux.
2. **Attaching files:** download the same way and attach the file.
3. **None of these, or the download is blocked:** make a player link, as described below, and give the user the link it prints. If you control a browser that the user can see, open the link there; it starts playing when the page is visible, or when they press play.

## Player link

Puts the clips of one run on a web page that the user can open. Run the script with `modal_exec_python`, with the first line filled in, and give the user the link it prints.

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
