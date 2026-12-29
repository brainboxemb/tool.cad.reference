{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "drawing.view.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/schema-drawing.view.inspect.html"
}

**Changed** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

Previous command: 0.75.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.view.inspect.md)

## Output: modified

| Field or JSON Pointer | 0.75.0 | 0.76.0 |
| --- | --- | --- |
| ` /$defs/CutOnly ` | **Not present** | ` {"description": "Where a section that shows its cut faces alone puts them: turned into its parent view at the cutting line, or at a place of its own.", "enum": ["revolved", "removed"], "type": "string"} ` |
| ` /$defs/ExtentsResult/properties/error_mm/description ` | ` "How far the display mesh may lie inside a curved face: the largest display tolerance." ` | ` "How far the display mesh may lie inside a curved face: the largest display tolerance. For cut\nfaces, how far a free-form edge may lie outside the box." ` |
| ` /$defs/ExtentsResult/properties/provenance/description ` | `` "`display_mesh` or `flat_pattern`; with a placeholder, why: `past_walk_limit`, `no_bodies`,\n`not_placed`, `nothing_chosen` or `no_flat`." `` | `` "`display_mesh`, `flat_pattern` or `cut_faces`; with a placeholder, why: `past_walk_limit`,\n`no_bodies`, `not_placed`, `nothing_chosen`, `no_flat`, `cut_away`, `not_cut` or `no_cut_faces`." `` |
| ` /$defs/ExtentsResult/properties/status/description ` | `` "`approximate`: measured on the display mesh; `exact`: a flat pattern view's flat; `placeholder`:\nnothing to measure, so the box is the placeholder's." `` | `` "`approximate`: measured on the display mesh, or on cut faces with a free-form edge; `exact`: a\nflat pattern view's flat, or cut faces; `placeholder`: nothing to measure, so the box is the\nplaceholder's." `` |
| ` /properties/cut_only ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/CutOnly"}, {"type": "null"}], "description": "For a section view that shows only its cut faces, where it puts them: `revolved` or `removed`."} `` |

Native metadata comparison only; runtime compatibility is not verified.
