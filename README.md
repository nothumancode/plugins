# Nothumancode plugins

**Mint Bear** creates avatars, stickers and illustrations of the mint-green robot bear from Tomas’s portfolio. The plugin includes the original face, a full-body pose, Maestro and Font Crafter. An image generator uses these references to keep Mint recognisable across different roles and art styles.

![Mint Bear](mint-bear/assets/mint.png)

[**Writing**](writing/README.md) includes three skills. Job Search compares vacancies, tailors your CV and prepares applications for your approval. Write Cover Letters drafts letters from your CV and a vacancy. Humanizer edits emails, articles and other prose while preserving your voice and facts.

[**Speak**](speak/README.md) lets agents talk to you. It turns text into natural speech with OpenAI voices, run in a Modal sandbox. A bundled tool plays each clip as soon as it is ready, in both Codex and Claude Code.

[**OpenAI CLI**](openai-cli/README.md) creates and edits images, transcribes recordings and makes speech files. It runs OpenAI's own CLI in a disposable Modal sandbox, from your computer or from a cloud agent with the Modal connector.

## Codex

Add the marketplace once, then run the install command for each plugin you want.

```sh
codex plugin marketplace add nothumancode/plugins
codex plugin add writing@nothumancode-plugins
codex plugin add mint-bear@nothumancode-plugins
codex plugin add speak@nothumancode-plugins
codex plugin add openai-cli@nothumancode-plugins
```

Use a session with image generation and reference image support. If you already have a private copy of Mint Bear, enable just one copy.

## Claude Code

```sh
claude plugin marketplace add nothumancode/plugins
claude plugin install writing@nothumancode-plugins
claude plugin install mint-bear@nothumancode-plugins
claude plugin install speak@nothumancode-plugins
claude plugin install openai-cli@nothumancode-plugins
```

For Mint Bear, Claude Code needs a connector with an image generator tool that accepts reference images. If the tool is missing, the skill asks you to add a connector. You can choose the provider.

## Try it

Start a new chat with the plugin enabled.

> Use Writing to write a cover letter based on this job advert and my CV. Match the tone of my writing sample.

> Use Mint Bear to draw a bookshop owner in watercolour, holding a tiny stack of books.

> Make a Mint Bear avatar for an astronomer. Match Maestro’s framing and give Mint a brass telescope.

> Use Speak to tell me, in 15 seconds, what you just changed and what is left.

## Check a local change

Run `nix flake check` from the repository root. It installs every plugin through both marketplaces in temporary profiles, checks that each plugin's manifests agree on name and version, and compares the installed skills and bundled files against the source. It uses neither account credentials nor image or speech generation.

Speak also ships a mod for Claude Code and a small MCP server for Codex. Run their tests with `claude plugin test speak` and `python3 speak/scripts/player_test.py`.

To check a marketplace that Git ignores, such as `private/`, run `nix run .#check-plugins -- ./private`. It reads the files in place, so they stay out of the Nix store.

Both clients use the same skills directory for each plugin. When releasing a change, update the version in the plugin’s `plugin.json`, `.claude-plugin/plugin.json` and, when present, `.codex-plugin/plugin.json`.
