---
name: text-to-speech
description: Make a speech audio file from text with OpenAI voices, through the OpenAI CLI in a Modal sandbox. Use when the user wants a recording to keep or use elsewhere, such as a voice-over, narration, phone greeting or audio version of a document. To say something aloud to the user straight away, prefer the speak skill if it is installed. Not for transcription or music.
---

# Text to speech

## Running the CLI

`openai-cli.py` passes its arguments to the `openai` CLI in a disposable Modal sandbox. Use the first route that fits.

**A shell where Modal is signed in** (`modal setup`, or `MODAL_TOKEN_ID` and `MODAL_TOKEN_SECRET`). The script is two folders above this file:

```sh
uv run <plugin folder>/openai-cli.py audio speak --model gpt-realtime-2.1-mini --voice marin -o welcome.wav --input "..."
```

Files the command makes are saved in the current folder, or in the one given with `-o DIR`. Existing files are never replaced. Put `-o` and `-i` before the command.

**The Modal connector**, for example in the Claude app or a cloud agent. Call `modal_exec_bash` with environment `agents`:

```sh
modal volume get openai-cli openai-cli.py /tmp/ >/dev/null && python3 /tmp/openai-cli.py audio speak --model gpt-realtime-2.1-mini --voice marin -o welcome.wav --input "..."
```

- It prints a `curl_example` that downloads the files, once, within 15 minutes. Run it in a new, empty folder (make `./out` first if it names that folder). If you can't download, give the user the link.
- When you no longer need the files, run the `modal volume rm` line it printed.
- If it prints `Still running`, run it again with `--resume <sandbox>` in place of the command. Starting again would pay twice.

If you have neither, say that this skill needs a Modal sign-in or the Modal connector, and stop.

## Options

| Flag | Values |
| --- | --- |
| `--model` | `gpt-realtime-2.1-mini`. OpenAI shuts down the older speech models on 6 January 2027 |
| `--voice` | `marin`, `cedar`, `alloy`, `ash`, `ballad`, `coral`, `echo`, `sage`, `shimmer`, `verse` |
| `--instructions` | How to read it: "Calm and unhurried", "Bright, like a radio host" |
| `--speed` | 0.25 to 1.5. The default is 1 |
| `-o` after `audio speak` | The file to make. Always give one, ending in `.wav` |

The CLI makes WAV. For MP3, convert it afterwards with `ffmpeg -i welcome.wav welcome.mp3`.

## Text

Keep the user's words if they gave exact text. Otherwise write short sentences for the ear, without markdown, links or code, and spell out anything that could be misread. Split long text into paragraphs of a few sentences, make one file for each, and join them with `ffmpeg`. Never put passwords or keys in the text.

## Check the result

You can't listen, so transcribe the file with the `speech-to-text` skill and compare. Ignore spelling differences in names and numbers. If words are missing, repeated or changed, shorten or reword the text and retry once. Don't present the voice as a real person's.

## When something fails

- **Secret `openai` not found, or a 401:** ask the user to add or update `OPENAI_API_KEY` in a Modal secret named `openai`, in the `agents` environment. Never ask for the key in chat.
- **Image or script not found:** run `uv run <plugin folder>/openai-cli.py --setup` where Modal is signed in. It takes about 30 seconds, and also updates the CLI. Tell the user first.
- **OpenAI refused the content:** tell the user. Don't reword the request to get round it.
- **Any other option:** run the command with `--help`, or `help --all audio speak`.

The key never enters the sandbox: Modal adds it to requests for `api.openai.com` on the way out and blocks everything else.
