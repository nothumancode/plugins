---
name: image-generation
description: Generate or edit images with OpenAI's GPT Image models, through the OpenAI CLI in a Modal sandbox. Use when the user wants a picture made or changed, such as an illustration, icon, logo idea, texture, hero image, transparent cut-out, or an edit or combination of images they supply, or when another task needs artwork. Not for charts, diagrams or finding existing photos.
---

# Image generation

## Running the CLI

`openai-cli.py` passes its arguments to the `openai` CLI in a disposable Modal sandbox. Use the first route that fits.

**A shell where Modal is signed in** (`modal setup`, or `MODAL_TOKEN_ID` and `MODAL_TOKEN_SECRET`). The script is two folders above this file:

```sh
uv run <plugin folder>/openai-cli.py images generate --model gpt-image-2.6-sunburst --name hero --prompt "..."
```

Files the command makes are saved in the current folder, or in the one given with `-o DIR`. Existing files are never replaced. Put `-o` and `-i` before the command.

**The Modal connector**, for example in the Claude app or a cloud agent. Call `modal_exec_bash` with environment `agents`:

```sh
modal volume get openai-cli openai-cli.py /tmp/ >/dev/null && python3 /tmp/openai-cli.py images generate --model gpt-image-2.6-sunburst --name hero --prompt "..."
```

- It prints a `curl_example` that downloads the files, once, within 15 minutes. Run it in a new, empty folder (make `./out` first if it names that folder). If you can't download, give the user the link.
- When you no longer need the files, run the `modal volume rm` line it printed.
- If it prints `Still running`, run it again with `--resume <sandbox>` in place of the command. Starting again would pay twice.

If you have neither, say that this skill needs a Modal sign-in or the Modal connector, and stop.

### Input files

- **In a shell:** `-i photo.png` copies the file into the sandbox, and the command then uses its name without the folder: `openai-cli.py -i ~/files/photo.png images edit --image photo.png --prompt "..."`.
- **With the connector:** pick a folder name such as `run-` plus a few random characters. Run `modal-volume-url upload openai-cli /<folder>/photo.png --create-if-missing` with `modal_exec_bash`, run the `curl_example` it prints against the user's file, then use `openai-cli.py --run <folder> images edit --image photo.png --prompt "..."`.

## Options

| Flag | Values |
| --- | --- |
| `--model` | `gpt-image-2.6-sunburst` for finished work, `gpt-image-2.6-flare` for drafts. Always set it. If the user names a model, use that one |
| `--size` | `auto`, `1024x1024`, `1536x1024`, `1024x1536`, or custom: both sides multiples of 16, at most 3840, ratio within 3:1 |
| `--quality` | `auto`, `low`, `medium`, `high`, `xhigh`, `max`. Higher is slower and costs more |
| `--background` | `transparent` (needs `png` or `webp`), `opaque`, `auto` |
| `--output-format` | `png` (default), `webp`, `jpeg` |
| `--count` | 1 to 10 variations of one prompt |
| `--name` | File name, without the extension |

If the user gave no quality or count, make one image at `auto`. Tell them before making a large batch at `high` or above. Run independent images in parallel.

## Editing

Use `images edit`, with `--image FILE` once for each source image. The prompt can refer to them by order ("the first image"). Say what must stay the same as well as what should change.

## Prompts

Describe the subject, setting, light, style and framing in plain sentences. Put words that must appear in quotes, and add "no text" when none should. For a matching set, repeat the same style sentence, or pass the first image to `images edit` for the rest.

## Check the result

Look at every image before you deliver it. Check text, hands, counts and edges against the request. If something is clearly wrong, fix the prompt and retry once, then show the user what you have.

## When something fails

- **Secret `openai` not found, or a 401:** ask the user to add or update `OPENAI_API_KEY` in a Modal secret named `openai`, in the `agents` environment. Never ask for the key in chat.
- **Image or script not found:** run `uv run <plugin folder>/openai-cli.py --setup` where Modal is signed in. It takes about 30 seconds, and also updates the CLI. Tell the user first.
- **OpenAI refused the content:** tell the user. Don't reword the request to get round it.
- **Any other option:** run the command with `--help`, or `help --all images generate`.

The key never enters the sandbox: Modal adds it to requests for `api.openai.com` on the way out and blocks everything else.
