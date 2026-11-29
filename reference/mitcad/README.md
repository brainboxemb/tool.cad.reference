# Mitcad reference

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

The native API uses `model_command` with `cmd`, `model_query` with `query`, and `add_feature` with a feature definition. These are separate from transport tools. Native JSON lives in `commands/`, `queries/`, `features/`, plus exact MCP resource and tool list. Generated views provide schema-only JSON where published, per-entry HTML, and future version comparisons of the same native records. No synthetic SolidCraft-compatible API is generated.

Reproduce into a new empty directory:

```sh
python -m cad_reference_mitcad.capture --image ghcr.io/brainboxemb/cad-mitcad:v0.3.8 --version 0.70.0 --upstream-commit 806a4210126ab977ba678708dd476496ddbd2968 --out build/mitcad-capture
```

Source reference and examples retain the [Mitcad MIT license](LICENSE); examples are upstream documentation, not replay-verified models.
