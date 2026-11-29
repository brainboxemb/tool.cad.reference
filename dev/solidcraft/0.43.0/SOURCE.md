# SolidCraft 0.43.0 canonical reference snapshot

This directory is generated from the command registry emitted by the qualified
immutable SolidCraft runtime. It is not a hand-authored Forge migration note.

- SolidCraft release: `v0.43.0`
- Upstream commit: `8ba46e9e2181396a9b5903b98031399aef61cf26`
- Qualified runtime release: `v0.3.3`
- Qualified runtime image: `ghcr.io/brainboxemb/cad-solidcraft:v0.3.3`
- Captured CLI version: `solidcraft-cli 0.43.0`
- Registered commands: `658`

## Canonical evidence

- `commands.json` is the exact normalized JSON registry captured from
  `solidcraft-cli commands`.
- `commands.md` is generated from `commands.json` for human review.
- `describe/*.json`, when present, are exact targeted read-only
  `engine.describe` results captured from the same immutable runtime.

Forge compatibility conclusions must be traceable to this captured registry,
the exact runtime behavior, or separately recorded upstream source evidence.
Do not replace this directory with a manually selected command subset.
