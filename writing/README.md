# Writing

Run a job search, draft a cover letter or edit prose in your own voice. All three skills work with pasted text and local files. No external service is required.

## Install

From the [Nothumancode marketplace](../README.md), install `writing@nothumancode-plugins`. Start a new session after installation.

| Task | Codex | Claude Code |
| --- | --- | --- |
| Compare roles, tailor a CV, prepare an application | `$writing:job-search` | `/writing:job-search` |
| Draft or shorten a letter | `$writing:write-cover-letters` | `/writing:write-cover-letters` |
| Edit prose | `$writing:humanizer` | `/writing:humanizer` |

## Try it

> Here’s the vacancy, my CV and a sample of my writing. Draft a cover letter in my voice. Use only facts I’ve supplied and stay under 200 words.

> Here’s a vacancy and my CV. How well does it fit, and what’s the biggest gap?

> Edit this email to sound more like me. Keep the dates, figures and commitments intact.

The [example letters](skills/write-cover-letters/references/letter-voice.md) illustrate style. Their details have been changed for privacy. Supply your own background and replace any remaining placeholders before sending.

Job Search stops for your approval before it selects a file or submits an application. Building PDF and Word files needs a few Python libraries. `nix develop github:nothumancode/plugins#job-search` provides them.

## Keep your details private

The skills contain no personal details. Put your facts, salary range, preferences and real letters in a private skill of your own, and the Writing skills will read it first. In a checkout of this repository, `private/` is ignored by Git and can hold its own marketplace. Run `nix run .#check-plugins -- ./private` to check it.

Humanizer adapts the Hermes port of [Siqi Chen’s Humanizer](https://github.com/blader/humanizer). Its [MIT licence](skills/humanizer/LICENSE) is included.
