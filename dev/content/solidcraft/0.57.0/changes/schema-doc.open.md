{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "doc.open — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/schema-doc.open.html"
}

**Changed** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Previous command](../../0.56.0/commands/doc.open.md)

[Current command](../commands/doc.open.md)

## Input: modified

| Field or JSON Pointer | 0.56.0 | 0.57.0 |
| --- | --- | --- |
| ` /properties/structure ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/structure `

**0.56.0**

Not present.

**0.57.0**

```json
{
  "default": null,
  "description": "With `split_to_files`: keep each linked assembly's components (`structure: true`, the\ndefault when splitting). False: each linked assembly is one component holding all its\nbodies. Refused without `split_to_files`.",
  "type": [
    "boolean",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.56.0 | 0.57.0 |
| --- | --- | --- |
| ` /$defs/OpenFileResult ` | See value pair 1 | See value pair 1 |
| ` /$defs/OpenedDesign/properties/drawing_file ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/OpenFileResult"}, {"type": "null"}], "description": "Only when a drawing file (`.scdwg`) was opened: the drawing, now open on the design it draws."} `` |
| ` /$defs/OpenedFile/properties/features_added ` | **Not present** | `` {"description": "A FreeCAD file only, with `history`: the ids of the features the rebuild added (with\n`sketches`, the sketches).", "items": {"format": "uint64", "minimum": 0, "type": "integer"}, "type": ["array", "null"]} `` |
| ` /$defs/OpenedFile/properties/history/description ` | `` "A FreeCAD file only: `\"features\"` when its sketches and features were rebuilt; absent\nwhen its solids came in as one Import feature." `` | `` "A FreeCAD file only: `\"features\"` when its sketches and features were rebuilt;\n`\"sketches\"` when its sketches came in beside its solids, or alone when it has none;\nabsent when its solids came in alone as one Import feature." `` |

#### Value pair 1: ` /$defs/OpenFileResult `

**0.56.0**

Not present.

**0.57.0**

```json
{
  "description": "What `drawing.open_file` returns, and `doc.open` with a drawing file as `drawing_file`.",
  "properties": {
    "design": {
      "description": "The design file it draws.",
      "type": "string"
    },
    "drawing": {
      "description": "The drawing's id in the design, now the drawing open.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "name": {
      "description": "The drawing's name.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "path": {
      "description": "The drawing file.",
      "type": "string"
    }
  },
  "required": [
    "path",
    "drawing",
    "name",
    "design"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
