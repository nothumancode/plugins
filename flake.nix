{
  description = "Plugins for Codex and Claude Code";

  inputs.nixpkgs.url = "https://flakehub.com/f/NixOS/nixpkgs/0";

  outputs =
    { self, ... }@inputs:
    let
      inherit (inputs.nixpkgs) lib;

      supportedSystems = [
        "x86_64-linux"
        "aarch64-linux"
        "aarch64-darwin"
      ];

      pluginTools = pkgs: [
        pkgs.codex
        pkgs.claude-code
        pkgs.git
        pkgs.jq
      ];

      forEachSupportedSystem =
        f:
        lib.genAttrs supportedSystems (
          system:
          f {
            inherit system;
            pkgs = import inputs.nixpkgs {
              inherit system;
              config.allowUnfree = true;
            };
          }
        );
    in
    {
      checks = forEachSupportedSystem (
        { pkgs, ... }:
        {
          mint-bear =
            pkgs.runCommand "check-mint-bear"
              {
                nativeBuildInputs = pluginTools pkgs;
              }
              ''
                set -euo pipefail
                export HOME="$TMPDIR/home"
                export CODEX_HOME="$HOME/.codex" CLAUDE_CONFIG_DIR="$HOME/.claude"
                export CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1
                mkdir -p "$CODEX_HOME" "$CLAUDE_CONFIG_DIR"
                repo=${self}
                plugin=mint-bear@nothumancode-plugins

                codex plugin marketplace add "$repo"
                codexPath=$(codex plugin add "$plugin" --json | jq -er '.installedPath')

                claude plugin validate --strict "$repo" --json | jq -e '.success'
                claude plugin validate --strict "$repo/mint-bear" --json \
                  | jq -e '.success and (.provides.skills | index("mint-bear:mint-bear") != null)'
                claude plugin marketplace add "$repo" --json
                claude plugin install "$plugin" --json
                claudePath=$(claude plugin list --json | jq -er --arg id "$plugin" \
                  '.[] | select(.id == $id and .enabled) | .installPath')

                jq -es '.[0].name == .[1].name and .[0].version != null and .[0].version == .[1].version' \
                  "$codexPath/plugin.json" "$claudePath/.claude-plugin/plugin.json"
                for path in "$codexPath" "$claudePath"; do
                  skill="$path/skills/mint-bear"
                  test -s "$skill/SKILL.md"
                  for image in mint pose maestro font-crafter; do
                    test -s "$skill/assets/$image.png"
                  done
                  diff -r "$repo/mint-bear/skills" "$path/skills"
                done
                touch "$out"
              '';
        }
      );

      devShells = forEachSupportedSystem (
        { pkgs, system }:
        {
          default = pkgs.mkShellNoCC {
            packages = pluginTools pkgs ++ [
              self.formatter.${system}
              pkgs.curl
              pkgs.coreutils
              pkgs.gnupg
              pkgs.gh
            ];
          };
        }
      );

      formatter = forEachSupportedSystem ({ pkgs, ... }: pkgs.nixfmt);
    };
}
