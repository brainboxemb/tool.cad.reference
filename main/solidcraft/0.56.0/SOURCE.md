# SolidCraft 0.56.0 canonical reference snapshot

This directory is generated from the command registry emitted by the qualified
immutable SolidCraft runtime. It is not a hand-authored Forge migration note.

- SolidCraft release: `v0.56.0`
- Upstream commit: `9082bdfef0073346e35d19725976fed1b00f9495`
- Qualified runtime release: `v0.3.12`
- Qualified runtime image: `ghcr.io/brainboxemb/cad-solidcraft@sha256:c0ae9831f2bb4b2e1f9e0e1cc391ce81f15e77382aebe6fbdbdfa2e6f7539c60`
- Captured CLI version: `solidcraft-cli 0.56.0`
- Registered commands: `1078`

## Canonical evidence

- `commands.json` is the exact normalized JSON registry captured from
  `solidcraft-cli commands`.
- `commands.md` is generated from `commands.json` for human review.
- `describe/*.json`, when present, are exact targeted read-only
  `engine.describe` results captured from the same immutable runtime.

Forge compatibility conclusions must be traceable to this captured registry,
the exact runtime behavior, or separately recorded upstream source evidence.
Do not replace this directory with a manually selected command subset.
