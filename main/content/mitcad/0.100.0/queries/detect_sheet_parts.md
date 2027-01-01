{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "detect_sheet_parts",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/detect_sheet_parts.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/detect_sheet_parts.json)

Solids that are plates: detect\_sheet\_parts and convert\_sheet\_parts

## Upstream example (not replay-verified)

```json
{
  "query": "detect_sheet_parts"
}
```

## Native reference text

## Solids that are plates: detect_sheet_parts and convert_sheet_parts

The query `detect_sheet_parts` lists every solid of the design and says which
are plates; it changes nothing. The command `convert_sheet_parts` makes sheet
parts of the given ones, one [Convert to Sheet Metal](#sheet-metal) step for
each in its own component, all in one undo step.

```json
{"query": "detect_sheet_parts", "limits": {"min_thickness": 1, "max_thickness": 50, "min_width_ratio": 3}}
{"cmd": "convert_sheet_parts", "bodies": ["F3.b0", "F4.b0"]}
```

A solid is a plate when its largest flat face has flat parallel faces
opposite, all at one distance, that together are as large, when the face's
area times that distance is its volume with the center of mass halfway, when
that distance is within `min_thickness` (1 mm) and `max_thickness` (50 mm),
and when its shorter side is at least `min_width_ratio` (3) thicknesses.
Holes and openings straight through are allowed; a groove, a pocket, a step
or a bevel makes it no plate.

Each row has `body`, `name`, `component`, `component_name`, `quantity` (how
many the design places), `material`, `state` (`plate`, `uncertain`,
`not_plate` with a `reason`, or `sheet_part` for one that is a sheet part
already), `convertible`, `proposed` (a certain plate, not imported),
`imported`, `thickness`, `width` and `height` (the plate's sides) and
`locked`, why a plate cannot be converted here (it is a linked design's).
`to_convert` counts the proposed ones.

A converted body keeps its uid, name and place. It gets its component's Sheet
Rules of the same thickness, or new ones; a thickness made with a parameter
gives rules that follow the parameter. A repeated component is converted
once. The answer lists `converted` (`body`, `name`, `feature`, `rules`),
`failed` (`body`, `name`, `reason`; the others are converted all the same),
`already` (`body`, `name`) and the new `rules`.

Code: `core/model/src/document/sheet_parts.rs`, `core/model-api/src/plates.rs`.
Tests: `core/model-tests/sheet/src/sheet_parts_detected_tests.rs`,
`cli.saw_plan`.
