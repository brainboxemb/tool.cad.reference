{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "wing_sections",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/wing_sections.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/wing_sections.json)

Wing: a solid panel from two airfoils \> A wing of several sections

## Upstream example (not replay-verified)

```json
{
  "at_ratio": "40 %",
  "op": "split",
  "query": "wing_sections",
  "section": "p1",
  "uid": "F1"
}
```

## Native reference text

Wing: a solid panel from two airfoils > A wing of several sections

| Query | Fields | Answer |
|---|---|---|
| `wing_sections` | `def` (a definition not made yet, with its expressions) or `uid`, and the fields of `edit_wing_sections` | `def`, the definition after the edit, and `section`. What did not change is as it was given. With both, `uid` is the wing that `def` edits. Nothing changes in the design |

### Wing: a solid panel from two airfoils > A wing of several sections

```json
{"query": "wing_sections", "op": "split", "section": "p1", "at_ratio": "50 %",
 "def": {"type": "wing", "plane": "xy", "span": "Span = 800 mm", "root_chord": "300 mm",
         "root_profile": {"type": "naca_four_digit", "camber_ratio": 0,
                          "camber_position_ratio": 0, "thickness_ratio": "12 %"},
         "operation": "new_body"}}
{"query": "wing_info", "uid": "F1"}
```

`wing_info` answers in mm, mm² and radians:
