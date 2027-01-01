{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "inspect.parameter_variants — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-inspect.parameter_variants.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.parameter_variants.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"variants: [{name, set: {parameter: number | expression}}] (1 to 12; up to 16 existing parameters each). Rebuild each set together in a separate copy of the open design. Returns baseline and ordered results with volume, mass, body counts and rebuild regressions. No edits are kept."
```

**0.79.0**

```json
"variants: [{name, set?: {parameter: number | expression}, suppress?: {feature name or id: bool}}] (1 to 12; `set`, `suppress` or both, up to 16 existing parameters and 16 existing features each; suppress: true switches the feature off, false on, after `set`); export?: {variant: name, paths: [one .stl, one .3mf, or both]}. Rebuild each variant's changes in a separate copy of the open design. Returns baseline and ordered results with volume, mass, body counts and rebuild regressions. Export uses the selected copy without rebuilding it again. No edits are kept."
```

Native metadata comparison only; runtime compatibility is not verified.
