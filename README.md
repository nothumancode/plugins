# Nothumancode plugins

These plugins work in both Codex and Claude Code. Each client uses the same skills and reference files.

| Plugin | What you can do |
| --- | --- |
| [Apple HIG in Practice](apple-hig/README.md) | Design a native Apple interface, review a screenshot or fix an interaction. The guide includes 31 chapters and 30 regression scenarios. |
| [Mint Bear](mint-bear/skills/mint-bear/SKILL.md) | Create avatars, stickers and illustrations of the mint-green robot bear from Tomas’s portfolio. Four reference images keep Mint recognisable across roles and art styles. |
| [OpenAI CLI](openai-cli/README.md) | Create and edit images, transcribe recordings and make speech files with the OpenAI CLI in a disposable Modal sandbox. |
| [Writing](writing/README.md) | Compare jobs, tailor a CV, prepare applications for approval, draft cover letters and edit prose in your own voice. |

## Install

Add the marketplace once in each client you use. Then run only the install commands for the plugins you want. Start a new session after installation.

### Codex

```sh
codex plugin marketplace add nothumancode/plugins
codex plugin add apple-hig@nothumancode-plugins
codex plugin add mint-bear@nothumancode-plugins
codex plugin add openai-cli@nothumancode-plugins
codex plugin add writing@nothumancode-plugins
```

If you already added the marketplace, refresh it with `codex plugin marketplace upgrade nothumancode-plugins`.

### Claude Code

```sh
claude plugin marketplace add nothumancode/plugins
claude plugin install apple-hig@nothumancode-plugins
claude plugin install mint-bear@nothumancode-plugins
claude plugin install openai-cli@nothumancode-plugins
claude plugin install writing@nothumancode-plugins
```

If you already added the marketplace, refresh it with `claude plugin marketplace update nothumancode-plugins`.

Mint Bear needs an image generator that accepts reference images. In Claude Code, add a connector that provides one. If you already have a private copy of a plugin, enable only one copy per client.

## Try it

> Use Apple HIG to review this iPhone editor. The keyboard covers the last row. What can you tell from the screenshot, and what would you check on a device?

> Use Writing to draft a cover letter from this job advert and my CV. Match the tone of my writing sample.

> Use OpenAI CLI to transcribe this recording and save the transcript as a text file.

> Use Mint Bear to draw a bookshop owner in watercolour, holding a tiny stack of books.

<img src="mint-bear/assets/mint.png" alt="Mint Bear reference portrait" width="144">

## Check a local change

Run `nix flake check` from the repository root. It installs each plugin in temporary Codex and Claude Code profiles, checks manifest names and versions, and compares installed skills and assets with the source. The checks need no account credentials or generation calls.

To check a marketplace that Git ignores, such as `private/`, run `nix run .#check-plugins -- ./private`. It reads the files in place, so they stay out of the Nix store.

When releasing a change, update the version in the plugin’s `plugin.json`, `.claude-plugin/plugin.json` and, when present, `.codex-plugin/plugin.json`.
