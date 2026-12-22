# Speak

Agents turn text into natural speech and play it to you.

The skill runs the OpenAI CLI in a disposable [Modal](https://modal.com) sandbox. In Claude Code, the plugin's mod adds a `play` tool that downloads the finished clip and plays it, so there is no link to click.

## Before you start

- Connect the Modal connector to Claude Code or Codex.
- Store your OpenAI API key as `OPENAI_API_KEY` in a Modal secret named `openai`. Modal adds it to requests on the way out, so the sandbox never holds the key.
- The first run needs a Modal image named `speak-tts`. If you don't have it, the skill offers to build it, which takes about a minute.

## Install

From the [Nothumancode marketplace](../README.md), install `speak@nothumancode-plugins`. Start a new session after installation. The mod needs a recent Claude Code: its tests pass on 2.1.331 and 2.1.355. Without mods, the skill still works and plays clips another way.

If you also have a personal skill called `speak`, turn it off so that agents use this one.

## Try it

> Say a two-sentence summary of what you just did.

> Read this README aloud, without the code blocks.

## Where the sound plays

| Session | What happens |
| --- | --- |
| Claude Code on a Mac | The clip plays through the Mac's speakers. Press Esc to stop it. |
| Claude Code on Linux or Windows, or in the cloud | Only an app that supports it plays the clip, and only a WAV of up to about 20 seconds. The agent also gives you a link. |
| Codex, or without the mod | The agent plays the file with a system player such as `afplay`, attaches it, or gives you a link. |

A player link needs no sign-in and expires after a few hours. Played clips are saved in a `speak` folder in your temporary directory, so an agent can play them again.
