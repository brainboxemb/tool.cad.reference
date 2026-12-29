# SolidCraft 0.77.0 canonical reference snapshot

This directory is generated from the command registry emitted by the qualified
immutable SolidCraft runtime. It is not a hand-authored Forge migration note.

- SolidCraft release: `v0.77.0`
- Upstream commit: `9f5429a56d39794717010ffa9141cbd9dfb0bf26`
- Qualified runtime release: `v0.3.19`
- Qualified runtime image: `ghcr.io/brainboxemb/cad-solidcraft@sha256:f4dfdc985888fa8a91ba312c884b20d6a80f41a2b7ce11ac2a1c0c92163d2919`
- Captured CLI version: `solidcraft-cli 0.77.0`
- Registered commands: `1271`

## Canonical evidence

- `commands.json` is the exact normalized JSON registry captured from
  `solidcraft-cli commands`.
- `commands.md` is generated from `commands.json` for human review.
- `describe/*.json`, when present, are exact targeted read-only
  `engine.describe` results captured from the same immutable runtime.

Forge compatibility conclusions must be traceable to this captured registry,
the exact runtime behavior, or separately recorded upstream source evidence.
Do not replace this directory with a manually selected command subset.
