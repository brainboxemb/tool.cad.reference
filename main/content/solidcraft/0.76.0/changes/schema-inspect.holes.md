{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "inspect.holes — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/schema-inspect.holes.html"
}

**Changed** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

Previous command: 0.75.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.holes.md)

## Output: modified

| Field or JSON Pointer | 0.75.0 | 0.76.0 |
| --- | --- | --- |
| ` /$defs/Hole/properties/allowance ` | **Not present** | `` {"description": "The print allowance the hole's feature drills it with, in mm (#36051): `diameter` has it\nalready, and so has a counterbore or countersink sized to the screw's head.", "format": "double", "type": ["number", "null"]} `` |
| ` /$defs/Hole/properties/clearance ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/HoleBolt"}, {"type": "null"}], "description": "The bolt a clearance hole's feature was made for (#36051), its standard as the hole keeps it."} ` |
| ` /$defs/HoleBolt ` | See value pair 3 | See value pair 3 |

#### Value pair 3: ` /$defs/HoleBolt `

**0.75.0**

Not present.

**0.76.0**

```json
{
  "description": "The bolt a clearance hole was made for (#36051), as its feature records it, while the hole is\nISO 273's for it.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "fit": {
      "description": "The ISO 273 fit: `close`, `normal` or `loose`.",
      "type": "string"
    },
    "size": {
      "description": "The bolt size (`M4`); one given as a text parameter, the size it comes to now.",
      "type": "string"
    }
  },
  "required": [
    "size",
    "fit"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
