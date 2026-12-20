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

      # Installs one plugin through both marketplaces in temporary profiles.
      # `skills` are directory names under skills/. `files` are paths,
      # relative to the plugin root, that must be non-empty in both installs.
      checkPlugin =
        pkgs:
        {
          name,
          skills,
          files ? [ ],
        }:
        pkgs.runCommand "check-${name}"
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
            plugin=${name}@nothumancode-plugins

            # A deeper SKILL.md can ship in the cache without being discoverable.
            test "$(find "$repo/${name}/skills" -name SKILL.md | wc -l)" -eq ${toString (builtins.length skills)}

            codex plugin marketplace add "$repo"
            codexPath=$(codex plugin add "$plugin" --json | jq -er '.installedPath')

            claude plugin validate --strict "$repo" --json | jq -e '.success'
            claude plugin validate --strict "$repo/${name}" --json \
              | jq -e --argjson skills ${
                lib.escapeShellArg (builtins.toJSON (map (skill: "${name}:${skill}") skills))
              } '.success and ($skills | sort) == (.provides.skills | sort)'
            claude plugin marketplace add "$repo" --json
            claude plugin install "$plugin" --json
            claudePath=$(claude plugin list --json | jq -er --arg id "$plugin" \
              '.[] | select(.id == $id and .enabled) | .installPath')

            # Codex installs from plugin.json. If the plugin also ships
            # .codex-plugin/plugin.json, that copy must agree as well.
            manifests=("$codexPath/plugin.json" "$claudePath/.claude-plugin/plugin.json")
            if [ -e "$codexPath/.codex-plugin/plugin.json" ]; then
              manifests+=("$codexPath/.codex-plugin/plugin.json")
            fi
            jq -es --arg name ${name} \
              'all(.name == $name and .version != null) and (map(.version) | unique | length == 1)' \
              "''${manifests[@]}"
            for path in "$codexPath" "$claudePath"; do
              for skill in ${lib.escapeShellArgs skills}; do
                test -s "$path/skills/$skill/SKILL.md"
              done
              for file in ${lib.escapeShellArgs files}; do
                test -s "$path/$file"
              done
              diff -r "$repo/${name}/skills" "$path/skills"
            done
            touch "$out"
          '';
    in
    {
      checks = forEachSupportedSystem (
        { pkgs, ... }:
        {
          mint-bear = checkPlugin pkgs {
            name = "mint-bear";
            skills = [ "mint-bear" ];
            files = map (image: "skills/mint-bear/assets/${image}.png") [
              "mint"
              "pose"
              "maestro"
              "font-crafter"
            ];
          };

          job-search = checkPlugin pkgs {
            name = "job-search";
            skills = [
              "write-cover-letters"
              "humanizer"
            ];
            files = [
              "skills/humanizer/LICENSE"
              "skills/write-cover-letters/references/letter-voice.md"
              "skills/write-cover-letters/references/product-leadership.md"
              "skills/write-cover-letters/references/human-impact.md"
              "skills/write-cover-letters/references/developer-tools.md"
            ];
          };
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
