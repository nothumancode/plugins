# Nothumancode plugins

**Mint Bear** creates avatars, stickers and illustrations of the mint-green robot bear from Tomas’s portfolio. The plugin includes the original face, a full-body pose, Maestro and Font Crafter. An image generator uses these references to keep Mint recognisable across different roles and art styles.

![Mint Bear](mint-bear/assets/mint.png)

## Codex

Add `nothumancode/plugins` as a marketplace in Codex and select **Mint Bear**, or use the CLI.

```sh
codex plugin marketplace add nothumancode/plugins
codex plugin add mint-bear@nothumancode-plugins
```

Use a session with image generation and reference image support. If you already have a private copy of Mint Bear, enable just one copy.

## Claude Code

```sh
claude plugin marketplace add nothumancode/plugins
claude plugin install mint-bear@nothumancode-plugins
```

Claude Code needs a connector with an image generator tool that accepts reference images. If the tool is missing, the skill asks you to add a connector. You can choose the provider.

## Try it

Start a new chat and ask for an image.

> Use Mint Bear to draw a bookshop owner in watercolour, holding a tiny stack of books.

> Make a Mint Bear avatar for an astronomer. Match Maestro’s framing and give Mint a brass telescope.

## Check a local change

Run `nix flake check` from the repository root. It installs Mint Bear and Humanize through both marketplaces in temporary profiles, checks that each plugin's manifests agree on name and version, and compares the installed skills and bundled files against the source. It uses neither account credentials nor image generation.

Both marketplaces point to [the same skill](mint-bear/skills/mint-bear/SKILL.md). When releasing a change, update the version in both [the Codex manifest](mint-bear/plugin.json) and [the Claude Code manifest](mint-bear/.claude-plugin/plugin.json).
