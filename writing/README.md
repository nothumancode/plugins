# Writing

Draft a cover letter or edit prose in your own voice. Both skills work with pasted text and local files. No external service is required.

## Install

From the [Nothumancode marketplace](../README.md), install `writing@nothumancode-plugins`. Start a new session after installation.

| Task | Codex | Claude Code |
| --- | --- | --- |
| Draft or shorten a letter | `$writing:write-cover-letters` | `/writing:write-cover-letters` |
| Edit prose | `$writing:humanizer` | `/writing:humanizer` |

## Try it

> Here’s the vacancy, my CV and a sample of my writing. Draft a cover letter in my voice. Use only facts I’ve supplied and stay under 200 words.

> Edit this email to sound more like me. Keep the dates, figures and commitments intact.

The [example letters](skills/write-cover-letters/references/letter-voice.md) illustrate style. Their details have been changed for privacy. Supply your own background and replace any remaining placeholders before sending.

Humanizer adapts the Hermes port of [Siqi Chen’s Humanizer](https://github.com/blader/humanizer). Its [MIT licence](skills/humanizer/LICENSE) is included.
