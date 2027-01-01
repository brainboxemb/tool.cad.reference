{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "circular_pattern",
  "type": "reference",
  "url": "/mitcad/0.100.0/features/circular_pattern.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.100.0/features/circular_pattern.json)

Feature definitions \> Patterns \> circular\_pattern

## Native reference text

#### circular_pattern

```json
{"type": "circular_pattern", "objects": {"type": "features", "features": ["F4"]},
 "axis": "z", "quantity": 6, "angle": 6.283185307179586, "symmetric": false,
 "axis2": {"axis": "x", "quantity": 3, "angle": 3.141592653589793, "symmetric": true}}
```

Copies turned about an axis, with the fields of [Patterns](#patterns):

- `axis`: any axis reference; `quantity`; `angle` (radians, the total
  angle). A full turn spaces the copies by angle / quantity, a partial
  angle by angle / (quantity − 1); `symmetric` puts them on both sides.
- `axis2` (optional): a second axis, `{"axis": …, "quantity": …, "angle":
  …, "symmetric": false}` (any axis `axis` takes; the slots
  `axis2.quantity` and `axis2.angle`). Every copy about `axis` is turned
  again about `axis2`: the elements are every product of the two turns,
  numbered about `axis` first (element = k1 + n1 · k2, the turn about the
  first axis applied first, as an inner pattern of a pattern of
  patterns), and `scale`, `scale_groups`, `scale_copies`, `scales`,
  `combine`, `skipped_copies` and `suppressed_elements` count them as a
  rectangular pattern's two directions. Left out when not given.
- `combine` also takes `features` ([Patterns](#patterns)): the copies of
  a feature that made a new body join the body of the features where
  they touch it. The `.sldprt` import asks for it on a circular pattern
  of the feature that made the part's first body, whose copies the file
  merges into that body.
- `axis_occurrence`, `axis2.occurrence`: an axis on another occurrence,
  for patterns of components ([Patterns of components](#patterns-of-components)).
- A copy that lands on its original or on an earlier copy is left out
  ([Copies that add nothing](#copies-that-add-nothing)).
- `angle_step`, `size_step` and `param_steps` (also in `axis2`), and
  `overrides`: [Pattern increments, boundary and
  overrides](#pattern-increments-boundary-and-overrides).
