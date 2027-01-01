# SolidCraft reference

Imported byte-for-byte from [Forge main at 11d876a](https://github.com/brainboxemb/lib.py.solidcraft.forge/tree/11d876a00fdcf9d0f10c285b15cbe6d3d0d9158b/docs/reference/solidcraft).

| Version | Evidence |
| --- | --- |
| [0.42.0](versions/0.42.0/SOURCE.md) | Historical Markdown + [647 captured commands](versions/0.42.0/canonical/SOURCE.md) |
| [0.43.0](versions/0.43.0/SOURCE.md) | 658 captured commands (not the removed migration note) |
| [0.45.0](versions/0.45.0/SOURCE.md) | Complete registry |
| [0.48.1](versions/0.48.1/SOURCE.md) | Complete registry |
| [0.49.0](versions/0.49.0/SOURCE.md) | Complete registry + full describe |
| [0.50.0](versions/0.50.0/SOURCE.md) | Complete registry + full describe |
| [0.52.0](versions/0.52.0/SOURCE.md) | Complete registry + full describe |
| [0.53.0](versions/0.53.0/SOURCE.md) | Complete registry + full describe |
| [0.54.1](versions/0.54.1/SOURCE.md) | Complete registry + full describe |
| [0.56.0](versions/0.56.0/SOURCE.md) | Complete registry + full describe |
| [0.57.0](versions/0.57.0/SOURCE.md) | Complete registry + full describe |
| [0.61.0](versions/0.61.0/SOURCE.md) | Complete registry + full describe |
| [0.73.0](versions/0.73.0/SOURCE.md) | Complete registry + full describe |
| [0.74.0](versions/0.74.0/SOURCE.md) | Complete registry + full describe |
| [0.75.0](versions/0.75.0/SOURCE.md) | Complete registry + full describe |
| [0.76.0](versions/0.76.0/SOURCE.md) | Complete registry + full describe |
| [0.77.0](versions/0.77.0/SOURCE.md) | Complete registry + full describe |
| [0.79.0](versions/0.79.0/SOURCE.md) | Complete registry + full describe |

The removed noncanonical 0.43.0 migration is deliberately not recreated. Existing notes and original catalogs are preserved as imported evidence. Registry diffs use exact JSON registry fields; the historic 0.42.0 Markdown is never used as a registry. The 0.42.0 canonical capture has its own SOURCE.md. Describe snapshots are retained separately and automatically compared across adjacent fully captured versions.

Reproduce the two historical captures from the repository root with `python -m cad_reference_solidcraft.historical_registry`. Existing captures are verified, never overwritten.

Both missing registries were captured and independently re-read for equality in [CI run 46243920906](https://github.com/brainboxemb/tool.cad.reference/actions/runs/46243920906).

## Full typed contracts

0.50.0 now includes 930 independently re-read `engine.describe` responses (864 input and 862 output schemas; null means the native runtime does not expose a typed contract for that field). See [capture provenance](versions/0.50.0/DESCRIBE_SOURCE.json). Reproduce with `python -m cad_reference_solidcraft.describe --version 0.50.0 --image ghcr.io/brainboxemb/cad-solidcraft:v0.3.8 --version-dir reference/solidcraft/versions/0.50.0`. Accepted targeted captures are preserved unchanged. All five historical runtimes were captured and independently re-read for equality in [run 46246594154](https://github.com/brainboxemb/tool.cad.reference/actions/runs/46246594154). Reproduce with `python -m cad_reference_solidcraft.historical_describe`.

| Version | Describe records | Input schemas | Output schemas |
| --- | ---: | ---: | ---: |
| 0.42.0 | 647 | 612 | 612 |
| 0.43.0 | 658 | 628 | 628 |
| 0.45.0 | 819 | 738 | 736 |
| 0.48.1 | 866 | 801 | 799 |
| 0.49.0 | 886 | 821 | 819 |
| 0.50.0 | 930 | 864 | 862 |
| 0.52.0 | 994 | 929 | 927 |
| 0.53.0 | 1012 | 947 | 945 |
| 0.54.1 | 1028 | 963 | 961 |
| 0.56.0 | 1078 | 1013 | 1011 |
| 0.57.0 | 1090 | 1025 | 1023 |
| 0.61.0 | 1144 | 1080 | 1078 |
| 0.73.0 | 1247 | 1189 | 1186 |
| 0.74.0 | 1253 | 1195 | 1192 |
| 0.75.0 | 1264 | 1206 | 1203 |
| 0.76.0 | 1268 | 1210 | 1207 |
| 0.77.0 | 1271 | 1213 | 1210 |
| 0.79.0 | 1304 | 1246 | 1243 |

0.52.0 was captured from released runtime v0.3.9 with two matching native reads; see [registry provenance](versions/0.52.0/SOURCE.md), [describe provenance](versions/0.52.0/DESCRIBE_SOURCE.json) and [capture run 46390623687](https://github.com/brainboxemb/tool.cad.reference/actions/runs/46390623687). Reproduce into a fresh output directory using the [candidate procedure](../../docs/capture.md) with `--backend solidcraft --version 0.52.0 --runtime-release v0.3.9 --upstream-commit 4ae1032cb75d15c45d07621107834ada04294aa7`.

0.53.0 was captured from released runtime v0.3.10 with independently matching native reads; see [registry provenance](versions/0.53.0/SOURCE.md), [describe provenance](versions/0.53.0/DESCRIBE_SOURCE.json) and [capture run 46869431852](https://github.com/brainboxemb/tool.cad.reference/actions/runs/46869431852). Reproduce into a fresh output directory using the [candidate procedure](../../docs/capture.md) with `--backend solidcraft --version 0.53.0 --runtime-release v0.3.10 --upstream-commit 3e72c48cab23928618506027d7832d0477d56b56`. The capture qualifies native API metadata, not geometry behavior; the [Slot-family finding](https://github.com/brainboxemb/lib.py.solidcraft.forge/issues/1038) remains separate.

0.54.1 was captured from released runtime v0.3.11 with independently matching native reads; see [registry provenance](versions/0.54.1/SOURCE.md), [describe provenance](versions/0.54.1/DESCRIBE_SOURCE.json) and [capture run 47076236074](https://github.com/brainboxemb/tool.cad.reference/actions/runs/47076236074). Reproduce into a fresh output directory using the [candidate procedure](../../docs/capture.md) with `--backend solidcraft --version 0.54.1 --runtime-release v0.3.11 --upstream-commit c8cf30aafdb524964e11f46a48bc2ccd4009da0f`. The registry adds 16 command IDs, removes none and changes 63 existing records relative to 0.53.0. These metadata differences do not establish geometry compatibility or performance.

0.56.0 was captured from released runtime v0.3.12 with independently matching native reads; see [registry provenance](versions/0.56.0/SOURCE.md), [describe provenance](versions/0.56.0/DESCRIBE_SOURCE.json) and [capture run 47640989665](https://github.com/brainboxemb/tool.cad.reference/actions/runs/47640989665). Reproduce with the [candidate procedure](../../docs/capture.md) using `--backend solidcraft --version 0.56.0 --runtime-release v0.3.12 --upstream-commit 9082bdfef0073346e35d19725976fed1b00f9495`. Relative to 0.54.1, the registry adds 50 command IDs, removes none and changes 69 existing records. Metadata is not evidence of geometry compatibility.

0.57.0 was captured from released runtime v0.3.13 with independently matching native reads; see [registry provenance](versions/0.57.0/SOURCE.md), [describe provenance](versions/0.57.0/DESCRIBE_SOURCE.json) and [capture run 47787423411](https://github.com/brainboxemb/tool.cad.reference/actions/runs/47787423411). Reproduce with the [candidate procedure](../../docs/capture.md) using `--backend solidcraft --version 0.57.0 --runtime-release v0.3.13 --upstream-commit 7e2995b7b28dc8bde00ff9159c191839a95634f6`. Relative to 0.56.0, 12 command IDs are added and none removed. All 1078 retained registry records change, including the newly present `state` field; 32 records differ even when that field is ignored. These are native metadata differences, not behavior qualification.

0.61.0 was captured from released runtime v0.3.14 with independently matching native reads; see [registry provenance](versions/0.61.0/SOURCE.md), [describe provenance](versions/0.61.0/DESCRIBE_SOURCE.json) and [capture run 48755340248](https://github.com/brainboxemb/tool.cad.reference/actions/runs/48755340248). Reproduce with the [candidate procedure](../../docs/capture.md) using `--backend solidcraft --version 0.61.0 --runtime-release v0.3.14 --upstream-commit 4779e45a4dc7e81bded1b43a708281fc55cd3988`. Native metadata is not evidence of geometry compatibility.

Generated schema differences are available as schema-changes-from-<version>.json and .md in the build branch and as readable version-page sections. Exact metadata changes (including documentation changes) are not a breaking-change classification.

0.73.0 was captured from immutable runtime v0.3.15 with independently matching native reads; see [registry provenance](versions/0.73.0/SOURCE.md), [describe provenance](versions/0.73.0/DESCRIBE_SOURCE.json) and [capture run 51953604469](https://github.com/brainboxemb/tool.cad.reference/actions/runs/51953604469). Relative to 0.61.0, the registry adds 103 command IDs and removes none. All 1144 retained registry records differ in at least one field; this is metadata comparison, not a count of breaking changes.

0.74.0 was captured from immutable runtime v0.3.16 with independently matching native reads; see [registry provenance](versions/0.74.0/SOURCE.md), [describe provenance](versions/0.74.0/DESCRIBE_SOURCE.json) and [capture run 52065360800](https://github.com/brainboxemb/tool.cad.reference/actions/runs/52065360800). Relative to 0.73.0, six command IDs are added, none removed, 55 retained registry records and 120 retained typed describe records changed. Metadata differences are not geometry compatibility evidence.

0.75.0 was captured from immutable runtime v0.3.17 with independently matching native reads; see [registry provenance](versions/0.75.0/SOURCE.md), [describe provenance](versions/0.75.0/DESCRIBE_SOURCE.json) and [capture run 52283944197](https://github.com/brainboxemb/tool.cad.reference/actions/runs/52283944197). Relative to 0.74.0, eleven command IDs are added, none removed, 58 retained registry records and 159 retained typed describe records changed. Metadata differences are not geometry compatibility evidence.

0.76.0 was captured from immutable runtime v0.3.18 with independently matching native reads; see [registry provenance](versions/0.76.0/SOURCE.md), [describe provenance](versions/0.76.0/DESCRIBE_SOURCE.json) and [capture run 52513004975](https://github.com/brainboxemb/tool.cad.reference/actions/runs/52513004975). Relative to 0.75.0, four command IDs are added, none removed, 37 retained registry records and 51 retained typed describe records changed. Metadata differences are not geometry compatibility evidence.

0.79.0 was captured from released runtime v0.3.21 with two matching native reads; see [registry provenance](versions/0.79.0/SOURCE.md), [describe provenance](versions/0.79.0/DESCRIBE_SOURCE.json) and [capture run 53141697363](https://github.com/brainboxemb/tool.cad.reference/actions/runs/53141697363). All 1306 native registry, catalog and describe files match the earlier verified preview byte-for-byte. Relative to 0.77.0, 33 command IDs are added, none removed and 159 retained registry records change. Reproduce with the [candidate procedure](../../docs/capture.md) using `--backend solidcraft --version 0.79.0 --runtime-release v0.3.21 --upstream-commit 5aa5a2321c2b3c37799ce69174d7ccbf438618ff`. Metadata does not establish geometry behavior.
