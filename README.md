# Nothumancode plugins

**Mint Bear** creates avatars, stickers and illustrations of the mint-green robot bear from Tomas’s portfolio. The plugin includes the original face, a full-body pose, Maestro and Font Crafter. An image generator uses these references to keep Mint recognisable across different roles and art styles.

![Mint Bear](mint-bear/assets/mint.png)

[**Job Search**](job-search/README.md) includes two skills. Write Cover Letters drafts letters from your CV and a vacancy. Humanizer edits application answers and CVs while preserving your voice and facts. It replaces the standalone Humanize plugin for application editing.

## Codex

Add the marketplace once, then run the install command for each plugin you want.

```sh
codex plugin marketplace add nothumancode/plugins
codex plugin add job-search@nothumancode-plugins
codex plugin add mint-bear@nothumancode-plugins
```

Use a session with image generation and reference image support. If you already have a private copy of Mint Bear, enable just one copy.

## Claude Code

```sh
claude plugin marketplace add nothumancode/plugins
claude plugin install job-search@nothumancode-plugins
claude plugin install mint-bear@nothumancode-plugins
```

Claude Code needs a connector with an image generator tool that accepts reference images. If the tool is missing, the skill asks you to add a connector. You can choose the provider.

## Try it

Start a new chat with the plugin enabled.

> Use Job Search to write a cover letter based on this job advert and my CV. Match the tone of my writing sample.

> Use Mint Bear to draw a bookshop owner in watercolour, holding a tiny stack of books.

> Make a Mint Bear avatar for an astronomer. Match Maestro’s framing and give Mint a brass telescope.

## Check a local change

Run `nix flake check` from the repository root. It installs Mint Bear and Job Search through both marketplaces in temporary profiles, checks that each plugin's manifests agree on name and version, and compares the installed skills and bundled files against the source. It uses neither account credentials nor image generation.

Both clients use the same skills directory for each plugin. When releasing a change, update the version in the plugin’s `plugin.json`, `.claude-plugin/plugin.json` and, when present, `.codex-plugin/plugin.json`.
