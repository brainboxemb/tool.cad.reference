{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "inspect.machinability — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-inspect.machinability.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.machinability.md)

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/Summary/properties/machinable_in_setups/description ` | ` "Whether every face is reached from at least one setup (no undercut)." ` | `` "Whether every judged face is reached from at least one setup (no undercut). Only planes\nand cylinders are judged: see `unjudged_faces`." `` |
| ` /$defs/Summary/properties/unjudged_faces ` | **Not present** | `` {"description": "The faces not judged for undercuts (the length of `unjudged_faces`).", "format": "uint", "minimum": 0, "type": "integer"} `` |
| ` /$defs/Summary/required ` | ` ["total_issues", "errors", "warnings", "sharp_internal_corners", "small_radii", "high_ld", "undercuts", "thin_walls", "narrow_gaps", "no_matching_tools", "machinable_in_setups"] ` | ` ["total_issues", "errors", "warnings", "sharp_internal_corners", "small_radii", "high_ld", "undercuts", "thin_walls", "narrow_gaps", "no_matching_tools", "machinable_in_setups", "unjudged_faces"] ` |
| ` /$defs/UnjudgedFace ` | See value pair 4 | See value pair 4 |
| ` /properties/unjudged_faces ` | See value pair 5 | See value pair 5 |
| ` /properties/warnings ` | **Not present** | `` {"description": "Cautions about what the check could not see: one line when `unjudged_faces` is not empty.", "items": {"type": "string"}, "type": "array"} `` |
| ` /required ` | ` ["machine", "setups_used", "bodies_checked", "shadows_checked", "thin_walls_checked", "narrow_gaps_checked", "issues", "internal_radii", "tool_rationalization", "summary"] ` | ` ["machine", "setups_used", "bodies_checked", "shadows_checked", "thin_walls_checked", "narrow_gaps_checked", "issues", "internal_radii", "tool_rationalization", "unjudged_faces", "warnings", "summary"] ` |

#### Value pair 4: ` /$defs/UnjudgedFace `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "A face the undercut test did not judge: only planes and cylinders are judged, so a face on\nany other surface is neither reached nor an undercut.",
  "properties": {
    "body": {
      "description": "The body's name.",
      "type": "string"
    },
    "face": {
      "description": "The face's index in the body.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "location": {
      "description": "A point on the face's boundary, near its middle (left out for a face with no boundary).",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": [
        "array",
        "null"
      ]
    },
    "surface": {
      "description": "The kind of its surface: `cone`, `sphere`, `torus`, `spline`, `revolution`, `blend` or\n`sweep` (`plane` or `cylinder` for one with no shell side or boundary to read).",
      "type": "string"
    }
  },
  "required": [
    "body",
    "face",
    "surface"
  ],
  "type": "object"
}
```

#### Value pair 5: ` /properties/unjudged_faces `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "The faces the undercut test did not judge, bodies in order: only planes and cylinders are\njudged, so a cone, sphere, torus or spline face is listed here and never reported as an\nundercut, whatever `summary.machinable_in_setups` says.",
  "items": {
    "$ref": "#/$defs/UnjudgedFace"
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
