# SolidCraft 0.54.1 canonical reference snapshot

This directory is generated from the command registry emitted by the qualified
immutable SolidCraft runtime. It is not a hand-authored Forge migration note.

- SolidCraft release: `v0.54.1`
- Upstream commit: `c8cf30aafdb524964e11f46a48bc2ccd4009da0f`
- Qualified runtime release: `v0.3.11`
- Qualified runtime image: `ghcr.io/brainboxemb/cad-solidcraft@sha256:558ed1e01eee94607f0eb568dc2e37c77c1c66c4385a3f90a8d5cdb551ab5039`
- Captured CLI version: `solidcraft-cli 0.54.1`
- Registered commands: `1028`

## Canonical evidence

- `commands.json` is the exact normalized JSON registry captured from
  `solidcraft-cli commands`.
- `commands.md` is generated from `commands.json` for human review.
- `describe/*.json`, when present, are exact targeted read-only
  `engine.describe` results captured from the same immutable runtime.

Forge compatibility conclusions must be traceable to this captured registry,
the exact runtime behavior, or separately recorded upstream source evidence.
Do not replace this directory with a manually selected command subset.
