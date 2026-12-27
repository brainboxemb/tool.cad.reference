# SolidCraft 0.74.0 canonical reference snapshot

This directory is generated from the command registry emitted by the qualified
immutable SolidCraft runtime. It is not a hand-authored Forge migration note.

- SolidCraft release: `v0.74.0`
- Upstream commit: `65d831b41fe8661bf5683c80266a86f9333499a2`
- Qualified runtime release: `v0.3.16`
- Qualified runtime image: `ghcr.io/brainboxemb/cad-solidcraft@sha256:b3c43db3082fe9731f0892b3a304fbd293c82eec9a161a5a18daf53d357c88f3`
- Captured CLI version: `solidcraft-cli 0.74.0`
- Registered commands: `1253`

## Canonical evidence

- `commands.json` is the exact normalized JSON registry captured from
  `solidcraft-cli commands`.
- `commands.md` is generated from `commands.json` for human review.
- `describe/*.json`, when present, are exact targeted read-only
  `engine.describe` results captured from the same immutable runtime.

Forge compatibility conclusions must be traceable to this captured registry,
the exact runtime behavior, or separately recorded upstream source evidence.
Do not replace this directory with a manually selected command subset.
