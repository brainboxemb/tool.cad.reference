# SolidCraft 0.75.0 canonical reference snapshot

This directory is generated from the command registry emitted by the qualified
immutable SolidCraft runtime. It is not a hand-authored Forge migration note.

- SolidCraft release: `v0.75.0`
- Upstream commit: `8f9948ec54b5a52ad995b8f15257ccefb335c2a6`
- Qualified runtime release: `v0.3.17`
- Qualified runtime image: `ghcr.io/brainboxemb/cad-solidcraft@sha256:630e287452ee28ad2284b47911354391522157cf899bf9fbde220abf7a092e98`
- Captured CLI version: `solidcraft-cli 0.75.0`
- Registered commands: `1264`

## Canonical evidence

- `commands.json` is the exact normalized JSON registry captured from
  `solidcraft-cli commands`.
- `commands.md` is generated from `commands.json` for human review.
- `describe/*.json`, when present, are exact targeted read-only
  `engine.describe` results captured from the same immutable runtime.

Forge compatibility conclusions must be traceable to this captured registry,
the exact runtime behavior, or separately recorded upstream source evidence.
Do not replace this directory with a manually selected command subset.
