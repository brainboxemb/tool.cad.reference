{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.scene — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-drawing.scene.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.scene.md)

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/SheetAutoMark ` | See value pair 1 | See value pair 1 |
| ` /$defs/SheetSceneView/description ` | See value pair 2 | See value pair 2 |
| ` /properties/auto_marks ` | **Not present** | ` {"description": "Each automatic centre mark and centre line drawn, in paint order.", "items": {"$ref": "#/$defs/SheetAutoMark"}, "type": "array"} ` |

#### Value pair 1: ` /$defs/SheetAutoMark `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "One automatic centre mark or centre line on the sheet, with the rim that names it.",
  "properties": {
    "bounds_mm": {
      "$ref": "#/$defs/BoxResult"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "line": {
      "description": "A centre line along a round feature's axis, not a mark across a circle.",
      "type": "boolean"
    },
    "reference": {
      "description": "The rim, as `drawing.auto_center_mark.exclude` takes it in `reference`."
    },
    "view": {
      "type": "string"
    }
  },
  "required": [
    "view",
    "line",
    "reference",
    "bounds_mm"
  ],
  "type": "object"
}
```

#### Value pair 2: ` /$defs/SheetSceneView/description `

**0.61.0**

```json
"One view on the sheet: `drawn`, `placeholder` (nothing to measure, so no lines) or `failed`,\nwith why. A drawn view can say why too, as a note does: its position names joints that are gone."
```

**0.73.0**

```json
"One view on the sheet: `drawn`, `placeholder` (nothing to measure, so no lines) or `failed`,\nwith why. A drawn view can say why too, as a note does: its position names joints that are gone, or\na flat pattern view leaves its perforations' holes out."
```

Native metadata comparison only; runtime compatibility is not verified.
