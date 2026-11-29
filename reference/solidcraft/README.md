# SolidCraft reference

Imported byte-for-byte from [Forge main at 11d876a](https://github.com/brainboxemb/lib.py.solidcraft.forge/tree/11d876a00fdcf9d0f10c285b15cbe6d3d0d9158b/docs/reference/solidcraft).

| Version | Evidence |
| --- | --- |
| [0.42.0](versions/0.42.0/SOURCE.md) | Historical Markdown + [647 captured commands](versions/0.42.0/canonical/SOURCE.md) |
| [0.43.0](versions/0.43.0/SOURCE.md) | 658 captured commands (not the removed migration note) |
| [0.45.0](versions/0.45.0/SOURCE.md) | Complete registry |
| [0.48.1](versions/0.48.1/SOURCE.md) | Complete registry |
| [0.49.0](versions/0.49.0/SOURCE.md) | Complete registry + targeted describe |
| [0.50.0](versions/0.50.0/SOURCE.md) | Complete registry + targeted describe |

The removed noncanonical 0.43.0 migration is deliberately not recreated. Existing notes and original catalogs are preserved as imported evidence. New automated diffs use exact JSON registry fields only; the historic 0.42.0 Markdown is never used as a registry. The 0.42.0 canonical capture, has its own SOURCE.md. Describe snapshots are retained separately; their automated comparison is follow-up work.

Reproduce the two historical captures from the repository root with `python -m scripts.capture_historical`. Existing captures are verified, never overwritten.

Both missing registries were captured and independently re-read for equality in [CI run 46243920906](https://github.com/brainboxemb/tool.cad.reference/actions/runs/46243920906).
