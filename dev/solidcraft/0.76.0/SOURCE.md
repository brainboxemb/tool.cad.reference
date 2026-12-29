# SolidCraft 0.76.0 canonical reference snapshot

This directory is generated from the command registry emitted by the qualified
immutable SolidCraft runtime. It is not a hand-authored Forge migration note.

- SolidCraft release: `v0.76.0`
- Upstream commit: `3aa20ac35a1bfc89460ce4aa8a596d3f2159d798`
- Qualified runtime release: `v0.3.18`
- Qualified runtime image: `ghcr.io/brainboxemb/cad-solidcraft@sha256:bdb343d5de1854cb40879e9a4632c7c8a894819764b1f98e8f61e194f034e734`
- Captured CLI version: `solidcraft-cli 0.76.0`
- Registered commands: `1268`

## Canonical evidence

- `commands.json` is the exact normalized JSON registry captured from
  `solidcraft-cli commands`.
- `commands.md` is generated from `commands.json` for human review.
- `describe/*.json`, when present, are exact targeted read-only
  `engine.describe` results captured from the same immutable runtime.

Forge compatibility conclusions must be traceable to this captured registry,
the exact runtime behavior, or separately recorded upstream source evidence.
Do not replace this directory with a manually selected command subset.
