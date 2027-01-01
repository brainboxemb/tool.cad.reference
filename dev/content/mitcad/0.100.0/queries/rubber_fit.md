{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "rubber_fit",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/rubber_fit.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/rubber_fit.json)

Rubber in nonlinear studies

## Upstream example (not replay-verified)

```json
{
  "query": "rubber_fit",
  "rubber": {
    "curve": [
      [
        1,
        0
      ],
      [
        1.2,
        0.5
      ],
      [
        1.6,
        1.1
      ],
      [
        2,
        1.5
      ]
    ],
    "law": "mooney_rivlin"
  }
}
```

## Native reference text

Rubber in nonlinear studies

| Query | Fields | Result |
|---|---|---|
| `rubber_fit` | `material` (an id of the design) or `rubber` (the object above, to try before a material has it; `poissons_ratio`), `units` (`metric`, the default: MPa; `imperial`: psi) | `law`, `title`, `source` (`constants`, `curve`, `shore_a`), `estimate` and `estimate_source`, `constants`, `shear_modulus`, `youngs_modulus`, `poissons_ratio`, `bulk_modulus`, `range` (the curve's lowest and highest stretch) and `holds_to` (null when not known), `deviation` (the largest from a point, a share of its stress), `measured` and `fitted` (`[stretch, stress]` points to draw), `unit`, and with a curve `laws`: each law's `deviation` or `problem` |

## Rubber in nonlinear studies

A material's `rubber` gives the law a nonlinear study calculates a body of
rubber or TPU by; with it, or without, a nonlinear study with large
displacements takes contacts that open and slide:

```json
{"query": "rubber_fit", "material": "strip", "units": "metric"}
```

Values that give no usable law are refused in the words of `edit_material`.
The Materials window's Rubber group tries what is typed with this query.
