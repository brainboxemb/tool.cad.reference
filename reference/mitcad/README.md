# Mitcad reference

## 0.100.0

Native headless MCP reference captured from released runtime v0.3.21 (upstream [f4765105](https://github.com/mitcad/Mitcad/tree/f4765105f1fb1c483f759ca36923362b7f79c69f)). Two independent read-only sessions returned equal data; see [capture provenance](versions/0.100.0/SOURCE.json) and [capture run 53141697363](https://github.com/brainboxemb/tool.cad.reference/actions/runs/53141697363). All 1255 native files match the independently verified preview byte-for-byte.

| Native category | Count |
| --- | ---: |
| Model commands | 662 |
| Model commands with native schema | 660 |
| Queries | 405 |
| Feature types | 182 |
| MCP transport tools | 12 |

Compared with 0.98.0, 39 commands, 31 queries and 9 feature types are added; none are removed. Changed retained records: 623 commands, 233 queries and 80 feature types. No native lookup gaps; two commands do not expose a native schema. Native metadata does not establish geometry behavior.

Reproduce into a fresh output directory using the [candidate procedure](../../docs/capture.md) with `--backend mitcad --version 0.100.0 --runtime-release v0.3.21 --upstream-commit f4765105f1fb1c483f759ca36923362b7f79c69f`.

## 0.98.0

Native headless MCP reference captured from released runtime v0.3.18 (upstream [f6dbc104](https://github.com/mitcad/Mitcad/tree/f6dbc104d5589b6311d7512d4da0dd6f158f0dd5)). Two independent read-only sessions returned equal data; see [capture provenance](versions/0.98.0/SOURCE.json) and [capture run 52513004975](https://github.com/brainboxemb/tool.cad.reference/actions/runs/52513004975).

| Native category | Count |
| --- | ---: |
| Model commands | 623 |
| Model commands with native schema | 621 |
| Queries | 374 |
| Feature types | 173 |
| MCP transport tools | 12 |

Compared with 0.86.0, 187 commands, 122 queries and 21 feature types are added; none are removed. Changed retained records: 407 commands, 248 queries and 152 feature types. No vocabulary lookup gaps remain in this snapshot; two commands do not expose a native schema. Native metadata does not establish geometry behavior.

Reproduce into a fresh output directory using the [candidate procedure](../../docs/capture.md) with `--backend mitcad --version 0.98.0 --runtime-release v0.3.18 --upstream-commit f6dbc104d5589b6311d7512d4da0dd6f158f0dd5`.

## 0.86.0

Native headless MCP reference captured from released runtime v0.3.14 (upstream [0aac068e](https://github.com/mitcad/Mitcad/tree/0aac068e57630ff8189792266a720de7d63dc0e8)). Two independent read-only sessions returned equal data; see [capture provenance](versions/0.86.0/SOURCE.json) and [capture run 48755340248](https://github.com/brainboxemb/tool.cad.reference/actions/runs/48755340248).

| Native category | Count |
| --- | ---: |
| Model commands | 436 |
| Model commands with native schema | 434 |
| Queries | 252 |
| Feature types | 152 |
| MCP transport tools | 11 |

Seven lookup gaps (four queries, three feature types) remain recorded. Native metadata does not establish geometry behavior.

Reproduce into a fresh output directory using the [candidate procedure](../../docs/capture.md) with `--backend mitcad --version 0.86.0 --runtime-release v0.3.14 --upstream-commit 0aac068e57630ff8189792266a720de7d63dc0e8`.

## 0.83.0

Native headless MCP reference captured from released runtime v0.3.13 (upstream [ab8bc64c](https://github.com/mitcad/Mitcad/tree/ab8bc64c756322cf4a6231696b8ef215fb8b25b5)). Two independent read-only sessions returned equal data; see [capture provenance](versions/0.83.0/SOURCE.json) and [capture run 47787423411](https://github.com/brainboxemb/tool.cad.reference/actions/runs/47787423411).

| Native category | Count |
| --- | ---: |
| Model commands | 412 |
| Model commands with native schema | 410 |
| Queries | 239 |
| Feature types | 147 |
| MCP transport tools | 11 |

Seven native lookup gaps (four queries, three feature types) remain recorded in the provenance. Compared with 0.82.0, two query names are added (`placement_features`, `save_as_single_body`); no command, query or feature names are removed. Native record changes are metadata, not verified geometry behavior.

Reproduce into a fresh output directory using the [candidate procedure](../../docs/capture.md) with `--backend mitcad --version 0.83.0 --runtime-release v0.3.13 --upstream-commit ab8bc64c756322cf4a6231696b8ef215fb8b25b5`.

## 0.82.0

Native headless MCP reference captured from released runtime v0.3.12 (upstream [d94338d5](https://github.com/mitcad/Mitcad/tree/d94338d53541b8646ca81004765d50da76aa769a)). Two independent read-only sessions returned equal data; see [capture provenance](versions/0.82.0/SOURCE.json) and [capture run 47640989665](https://github.com/brainboxemb/tool.cad.reference/actions/runs/47640989665).

| Native category | Count |
| --- | ---: |
| Model commands | 412 |
| Model commands with native schema | 410 |
| Queries | 237 |
| Feature types | 147 |
| MCP transport tools | 11 |

Seven native lookup gaps (four queries, three feature types) remain recorded in the provenance. The generated adjacent-version comparison against 0.79.0 compares exact native metadata, not runtime compatibility.

Reproduce into a fresh output directory using the [candidate procedure](../../docs/capture.md) with `--backend mitcad --version 0.82.0 --runtime-release v0.3.12 --upstream-commit d94338d53541b8646ca81004765d50da76aa769a`.

## 0.79.0

Native headless MCP reference captured from released runtime v0.3.10 (upstream [d32d956e](https://github.com/mitcad/Mitcad/tree/d32d956e13ca9d1210e384ea6d89c56c5a747bff)). Two independent read-only sessions returned equal data; see [capture provenance](versions/0.79.0/SOURCE.json) and [capture run 46869431852](https://github.com/brainboxemb/tool.cad.reference/actions/runs/46869431852).

| Native category | Count |
| --- | ---: |
| Model commands | 389 |
| Model commands with native schema | 387 |
| Queries | 214 |
| Feature types | 132 |
| MCP transport tools | 11 |

Seven native lookup gaps (five queries, two feature types) remain recorded in the provenance. The generated adjacent-version comparison against 0.77.0 compares exact native metadata, not runtime compatibility.

Reproduce into a fresh output directory using the [candidate procedure](../../docs/capture.md) with `--backend mitcad --version 0.79.0 --runtime-release v0.3.10 --upstream-commit d32d956e13ca9d1210e384ea6d89c56c5a747bff`.

## 0.77.0

Native headless MCP reference captured from released runtime v0.3.9 (upstream [92951130](https://github.com/mitcad/Mitcad/tree/929511303975fca2ebf5e2c23c62d466b876a35a)). Two independent read-only sessions returned equal data; see [capture provenance](versions/0.77.0/SOURCE.json) and [capture run 46390623687](https://github.com/brainboxemb/tool.cad.reference/actions/runs/46390623687).

| Native category | Count |
| --- | ---: |
| Model commands | 378 |
| Model commands with native schema | 376 |
| Queries | 201 |
| Feature types | 132 |
| MCP transport tools | 10 |

The seven native lookup gaps remain recorded in the provenance (five queries, two feature types). The generated comparison against 0.70.0 compares exact native metadata, not runtime compatibility.

Reproduce into a fresh output directory using the [candidate procedure](../../docs/capture.md) with `--backend mitcad --version 0.77.0 --runtime-release v0.3.9 --upstream-commit 929511303975fca2ebf5e2c23c62d466b876a35a`.

## 0.70.0

Native headless MCP reference captured from `ghcr.io/brainboxemb/cad-mitcad:v0.3.8` (upstream [806a4210](https://github.com/mitcad/Mitcad/tree/806a4210126ab977ba678708dd476496ddbd2968)). Two independent read-only sessions returned equal data; see [capture provenance](versions/0.70.0/SOURCE.json) and [CI run](https://github.com/brainboxemb/tool.cad.reference/actions/runs/46247829655).

| Native category | Count |
| --- | ---: |
| Model commands | 345 |
| Model commands with native schema | 343 |
| Queries | 177 |
| Feature types | 118 |
| MCP transport tools | 10 |

Seven vocabulary names have native lookup gaps (five queries, two feature types). Preserve their returned error as evidence rather than invent a schema. The reference is scoped to the headless server, not the GUI or verified geometry operations.

The native API uses `model_command` with `cmd`, `model_query` with `query`, and `add_feature` with a feature definition. These are separate from transport tools. Native JSON lives in `commands/`, `queries/`, `features/`, plus exact MCP resource and tool list. Generated views provide schema-only JSON where published, per-entry Markdown rendered by Hugo, and adjacent-version comparisons of the same native records. No synthetic SolidCraft-compatible API is generated.

Reproduce into a new empty directory:

```sh
python -m cad_reference_mitcad.capture --image ghcr.io/brainboxemb/cad-mitcad:v0.3.8 --version 0.70.0 --upstream-commit 806a4210126ab977ba678708dd476496ddbd2968 --out build/mitcad-capture
```

Source reference and examples retain the [Mitcad MIT license](LICENSE); examples are upstream documentation, not replay-verified models.
