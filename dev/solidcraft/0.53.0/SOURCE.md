# SolidCraft 0.53.0 canonical reference snapshot

This directory is generated from the command registry emitted by the qualified
immutable SolidCraft runtime. It is not a hand-authored Forge migration note.

- SolidCraft release: `v0.53.0`
- Upstream commit: `3e72c48cab23928618506027d7832d0477d56b56`
- Qualified runtime release: `v0.3.10`
- Qualified runtime image: `ghcr.io/brainboxemb/cad-solidcraft@sha256:4176c24f7ee45c0074bad51574efe0a7beced4bf5eb18963414f9c303e1a2550`
- Captured CLI version: `solidcraft-cli 0.53.0`
- Registered commands: `1012`

## Canonical evidence

- `commands.json` is the exact normalized JSON registry captured from
  `solidcraft-cli commands`.
- `commands.md` is generated from `commands.json` for human review.
- `describe/*.json`, when present, are exact targeted read-only
  `engine.describe` results captured from the same immutable runtime.

Forge compatibility conclusions must be traceable to this captured registry,
the exact runtime behavior, or separately recorded upstream source evidence.
Do not replace this directory with a manually selected command subset.
