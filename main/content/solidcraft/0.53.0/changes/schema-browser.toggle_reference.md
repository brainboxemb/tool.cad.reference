{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "browser.toggle_reference — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-browser.toggle_reference.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/browser.toggle_reference.md)

[Current command](../commands/browser.toggle_reference.md)

## Output: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /$defs/OpacityState ` | See value pair 1 | See value pair 1 |
| ` /$defs/PlacementOpacityState ` | See value pair 2 | See value pair 2 |
| ` /$defs/VisibilityState/properties/disabled_occurrences ` | **Not present** | ` {"description": "Placements turned off with Enable/Disable, by occurrence path. Present when there are any.", "items": {"items": {"format": "uint64", "minimum": 0, "type": "integer"}, "type": "array"}, "type": "array"} ` |
| ` /$defs/VisibilityState/properties/opacity ` | **Not present** | `` {"$ref": "#/$defs/OpacityState", "description": "The bodies and placements drawn below 100% opacity (`browser.opacity`). Present when there\nare any."} `` |

#### Value pair 1: ` /$defs/OpacityState `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "description": "How opaque bodies and placements are drawn in the modelling view, where below 100%.",
  "properties": {
    "bodies": {
      "additionalProperties": {
        "format": "uint8",
        "maximum": 255,
        "minimum": 0,
        "type": "integer"
      },
      "description": "Bodies by name: percent, 0 to 99. Present when there are any.",
      "type": "object"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "placements": {
      "description": "Placements, each with everything in it. Present when there are any.",
      "items": {
        "$ref": "#/$defs/PlacementOpacityState"
      },
      "type": "array"
    }
  },
  "type": "object"
}
```

#### Value pair 2: ` /$defs/PlacementOpacityState `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "description": "One placement drawn below 100% opacity.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "path": {
      "description": "Its occurrence path.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "percent": {
      "description": "Percent, 0 to 99.",
      "format": "uint8",
      "maximum": 255,
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "path",
    "percent"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
