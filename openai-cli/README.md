# OpenAI CLI

Agents run the [OpenAI CLI](https://github.com/openai/openai-cli) in a disposable [Modal](https://modal.com) sandbox. One skill covers the whole CLI, with extra guidance for images, transcripts and speech.

It works from a computer that is signed in to Modal, and from the Claude app or a cloud agent through the Modal connector.

## Install

```sh
claude plugin marketplace add nothumancode/plugins
claude plugin install openai-cli@nothumancode-plugins
```

For Codex, see the [marketplace README](../README.md).

## Set up once

1. Sign in to Modal with `modal setup`. On a machine without a browser, set `MODAL_TOKEN_ID` and `MODAL_TOKEN_SECRET` instead.
2. In the `agents` environment, create a Modal secret named `openai` that holds `OPENAI_API_KEY`.
3. Run `uv run openai-cli.py --setup`. It builds the sandbox image and publishes it as `openai-cli`. It also puts a copy of the script on a Modal volume, where the connector finds it.
4. To use it from the Claude app, connect the Modal connector and allow it to use the `agents` environment.

Run step 3 again after changing the script, or to update the CLI.

## Use it directly

Everything after the script's own options goes to `openai`.

```sh
uv run openai-cli.py models list
uv run openai-cli.py -o art images generate --prompt "A tiny cat" --name cat
uv run openai-cli.py -i photo.png images edit --image photo.png --prompt "Make the sky purple"
cat notes.md | uv run openai-cli.py --stdin ask "Summarise this"
```

| Option | What it does |
| --- | --- |
| `-i FILE` | Copies a local file into the sandbox. The command refers to it by name, without the folder |
| `-o DIR` | Where to save the files the command makes. Existing files are never replaced |
| `--stdin` | Passes standard input on to the command |
| `--run NAME`, `--resume SANDBOX` | For the Modal connector. The skill explains them |
| `--notes`, `--add-note TEXT` | Reads or adds to the shared notes, described below |

To use another Modal environment, set `MODAL_ENVIRONMENT`. It needs its own secret and its own `--setup`.

## Notes that agents share

When an agent finds out something the CLI's help doesn't say, it saves a one-line note on the Modal volume. Every later agent reads the notes first, wherever it runs. Agents treat them as hints, and the skill itself changes only when you edit it here.

To prune them, run `uv run openai-cli.py --notes`, then `modal volume rm -e agents openai-cli notes/<file>`. Move the ones worth keeping into `skills/openai-cli/SKILL.md`.

## Your API key

The key never enters the sandbox. Modal adds it to requests for `api.openai.com` after they leave, and blocks every other destination. A command that needs another host, such as one that fetches an image from a URL, fails.
