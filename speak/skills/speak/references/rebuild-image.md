# Rebuilding the image

The sandbox image, `speak-tts`, holds the CLI and mise. Its audio tools (ffmpeg, ALSA) come from a nix flake that mise's built-in Nix (`mise nix`, from jdix) installed, so there is no separate Nix.

Run the script with `modal_exec_python`. Takes about a minute. If it prints a `RESUME = ...` line, run it again with that line in place of `RESUME = None`. It publishes `speak-tts` only if every tool ran, including a test tone played through ALSA's null device (a sandbox has no sound card).

```python
import json, time
import modal

RESUME = None

BUILD = r"""set -euo pipefail
curl -fsSL https://mise.run/bash | sh
ln -sf /root/.local/bin/mise /usr/local/bin/mise
mise self-update -y --no-plugins --minimum-release-age 0s
mise use -g github:openai/openai-cli@latest
ln -sf /root/.local/share/mise/shims/openai /usr/local/bin/openai
mkdir -p /opt/speak && cd /opt/speak
cat > mise.toml <<'EOF'
[settings]
experimental = true
EOF
cat > flake.nix <<'EOF'
{
  description = "Audio tools for the speak skill";
  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-26.05";
  outputs = { nixpkgs, ... }:
    let pkgs = nixpkgs.legacyPackages.x86_64-linux;
    in {
      devShells.x86_64-linux.default = pkgs.mkShellNoCC {
        packages = [ pkgs.alsa-lib pkgs.alsa-utils pkgs.ffmpeg-headless ];
      };
    };
}
EOF
cat > flake.lock <<'EOF'
{"nodes": {"nixpkgs": {
  "locked": {"type": "github", "owner": "NixOS", "repo": "nixpkgs",
    "rev": "d2459b10f99a84d4807eb2be29a0bb2ff2330323", "lastModified": 1797892221,
    "narHash": "sha256-prwHy0C0QfNuCFloU3kYw4FWSNToAoMHHJ2wrAoMJSw="},
  "original": {"type": "github", "owner": "NixOS", "repo": "nixpkgs", "ref": "nixos-26.05"}},
  "root": {"inputs": {"nixpkgs": "nixpkgs"}}}, "root": "root", "version": 7}
EOF
mise trust -y
mise nix dev -- ffmpeg -version | head -1
mise env --flake -s bash > env.sh
source env.sh
ffmpeg -loglevel error -f lavfi -i sine=d=1 /tmp/t.wav
aplay -q -D null /tmp/t.wav && rm /tmp/t.wav
mise --version; openai --version
"""
start = time.time()
if RESUME:
    sb = modal.Sandbox.from_id(RESUME)
else:
    app = modal.App.lookup("speak", create_if_missing=True)
    base = modal.Image.debian_slim().apt_install("curl", "ca-certificates", "git", "xz-utils", "bubblewrap")
    sb = modal.Sandbox.create("bash", "-c", '(bash -c "${0}") > /tmp/build.log 2>&1; echo $? > /tmp/code; sleep infinity',
                              BUILD, app=app, image=base, cpu=4, memory=8192, timeout=1800)
while time.time() - start < 35 and sb.exec("test", "-f", "/tmp/code").wait():
    time.sleep(2)
log = sb.exec("bash", "-c", "tail -c 1500 /tmp/build.log; echo; cat /tmp/code").stdout.read()
print(log)
if sb.exec("test", "-f", "/tmp/code").wait():
    print("RESUME =", json.dumps(sb.object_id))
else:
    if log.split()[-1] == "0":
        sb.snapshot_filesystem(ttl=None).publish("speak-tts")
        print("published speak-tts")
    sb.terminate()
```

`env.sh` saves the flake shell's environment, so each clip skips the 10 to 20 seconds that `mise x --flake` spends checking the store. That is safe only while the image holds one flake. To add an audio tool, add it to `packages` and rebuild. To move to newer packages, change `rev`, `lastModified` and `narHash` together, using the values from `mise x github:jdx/jdix -- jdix prefetch --json github:NixOS/nixpkgs/nixos-26.05` (`hash` there is `narHash`). `jdix lock` could not lock this nixpkgs in version 1.1.0, which is why the lock file is written by hand.
