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

      # Installs plugins from a marketplace directory through both clients in a
      # temporary profile. It reads the directory in place, so a private
      # marketplace is never copied to the Nix store.
      checkPlugins =
        pkgs:
        pkgs.writeShellApplication {
          name = "check-plugins";
          runtimeInputs = pluginTools pkgs ++ [
            pkgs.coreutils
            pkgs.diffutils
            pkgs.findutils
          ];
          text = ''
            if [ $# -eq 0 ]; then
              echo "usage: check-plugins MARKETPLACE_DIR [PLUGIN...]" >&2
              exit 2
            fi
            repo=$(realpath "$1")
            shift
            marketplace=$(jq -er .name "$repo/.claude-plugin/marketplace.json")
            jq -e --arg name "$marketplace" '.name == $name' "$repo/.agents/plugins/marketplace.json"
            if [ $# -eq 0 ]; then
              mapfile -t names < <(jq -er '.plugins[].name' "$repo/.claude-plugin/marketplace.json")
              set -- "''${names[@]}"
            fi
            test $# -gt 0

            HOME=$(mktemp -d)
            trap 'rm -rf "$HOME"' EXIT
            export HOME CODEX_HOME="$HOME/.codex" CLAUDE_CONFIG_DIR="$HOME/.claude"
            export CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1
            mkdir -p "$CODEX_HOME" "$CLAUDE_CONFIG_DIR"

            codex plugin marketplace add "$repo"
            claude plugin validate --strict "$repo" --json | jq -e '.success'
            claude plugin marketplace add "$repo" --json

            for name in "$@"; do
              plugin="$name@$marketplace"

              # A deeper SKILL.md can ship in the cache without being discoverable.
              skills=$(find "$repo/$name/skills" -name SKILL.md -printf '%P\n' \
                | jq -Rn --arg name "$name" '[inputs | "\($name):\(rtrimstr("/SKILL.md"))"] | sort')
              claude plugin validate --strict "$repo/$name" --json \
                | jq -e --argjson skills "$skills" \
                  '.success and ($skills | length > 0) and $skills == (.provides.skills | sort)'

              codexPath=$(codex plugin add "$plugin" --json | jq -er '.installedPath')
              claude plugin install "$plugin" --json
              claudePath=$(claude plugin list --json | jq -er --arg id "$plugin" \
                '.[] | select(.id == $id and .enabled) | .installPath')

              # Codex installs from plugin.json. If the plugin also ships
              # .codex-plugin/plugin.json, that copy must agree as well.
              manifests=("$codexPath/plugin.json" "$claudePath/.claude-plugin/plugin.json")
              if [ -e "$codexPath/.codex-plugin/plugin.json" ]; then
                manifests+=("$codexPath/.codex-plugin/plugin.json")
              fi
              jq -es --arg name "$name" \
                'all(.name == $name and .version != null) and (map(.version) | unique | length == 1)' \
                "''${manifests[@]}"
              diff -r "$repo/$name/skills" "$codexPath/skills"
              diff -r "$repo/$name/skills" "$claudePath/skills"
              echo "$plugin: ok"
            done
          '';
        };

      # `skills` are directory names under skills/. `files` are paths,
      # relative to the plugin root, that must be non-empty. check-plugins
      # compares both installs with the source.
      checkPlugin =
        pkgs:
        {
          name,
          skills,
          files ? [ ],
        }:
        pkgs.runCommand "check-${name}"
          {
            nativeBuildInputs = [ (checkPlugins pkgs) ];
          }
          ''
            test "$(find ${self}/${name}/skills -name SKILL.md | wc -l)" -eq ${toString (builtins.length skills)}
            for file in ${lib.escapeShellArgs (map (skill: "skills/${skill}/SKILL.md") skills ++ files)}; do
              test -s "${self}/${name}/$file"
            done
            check-plugins ${self} ${name}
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

          speak = checkPlugin pkgs {
            name = "speak";
            skills = [ "speak" ];
            files = [
              "hooks/hooks.json"
              "hooks/register.ts"
              "mcp.json"
              "scripts/player.py"
              "skills/speak/references/other-ways-to-play.md"
              "skills/speak/references/rebuild-image.md"
              "skills/speak/references/troubleshooting.md"
            ];
          };

          openai-cli = checkPlugin pkgs {
            name = "openai-cli";
            skills = [
              "image-generation"
              "speech-to-text"
              "text-to-speech"
            ];
            files = [
              "assets/mint.png"
              "openai-cli.py"
            ];
          };

          speak-player = pkgs.runCommand "check-speak-player" { nativeBuildInputs = [ pkgs.python3 ]; } ''
            # Codex cuts a skill off after 8000 bytes when the user calls it by name.
            test "$(wc -c < ${self}/speak/skills/speak/SKILL.md)" -le 8000
            python3 ${self}/speak/scripts/player_test.py
            touch "$out"
          '';

          writing = checkPlugin pkgs {
            name = "writing";
            skills = [
              "job-search"
              "write-cover-letters"
              "humanizer"
            ];
            files = [
              "skills/humanizer/LICENSE"
              "skills/job-search/references/application-review.md"
              "skills/job-search/references/ats-notes.md"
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

          # Builds and checks the CVs, letters and review files that the
          # job-search skill describes.
          job-search = pkgs.mkShellNoCC {
            packages = [
              (pkgs.python3.withPackages (python: [
                python.pypdf
                python.pypdfium2
                python.python-docx
                python.reportlab
              ]))
              pkgs.curl
              pkgs.jq
            ];
          };
        }
      );

      packages = forEachSupportedSystem ({ pkgs, ... }: { check-plugins = checkPlugins pkgs; });

      formatter = forEachSupportedSystem ({ pkgs, ... }: pkgs.nixfmt);
    };
}
