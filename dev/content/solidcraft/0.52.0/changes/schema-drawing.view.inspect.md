{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "drawing.view.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-drawing.view.inspect.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/drawing.view.inspect.md)

[Current command](../commands/drawing.view.inspect.md)

## Output: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/HiddenBodyParam ` | See value pair 1 | See value pair 1 |
| ` /$defs/SettingResult4/properties/set ` | ` true ` | ` {"items": {"$ref": "#/$defs/HiddenBodyParam"}, "type": ["array", "null"]} ` |
| ` /$defs/SettingResult4/properties/value ` | ` true ` | ` {"items": {"$ref": "#/$defs/HiddenBodyParam"}, "type": ["array", "null"]} ` |
| ` /$defs/SettingResult5 ` | See value pair 4 | See value pair 4 |
| ` /$defs/SettingsResult/properties/exploded/$ref ` | ` "#/$defs/SettingResult4" ` | ` "#/$defs/SettingResult5" ` |
| ` /$defs/SettingsResult/properties/hide_bodies ` | **Not present** | ` {"$ref": "#/$defs/SettingResult4", "description": "Bodies of its parts it leaves out, each on its own: none when null."} ` |
| ` /$defs/SettingsResult/properties/shows ` | **Not present** | `` {"$ref": "#/$defs/SettingResult", "description": "Which bodies it draws: `all`, or `design` for only those the design shows."} `` |
| ` /$defs/SettingsResult/required ` | ` ["scale", "visual_style", "reference_style", "reference_hides_model", "tangent_edges", "line_group", "occurrences", "hide", "exploded", "pose", "configuration"] ` | ` ["scale", "visual_style", "reference_style", "reference_hides_model", "tangent_edges", "line_group", "occurrences", "hide", "hide_bodies", "shows", "exploded", "pose", "configuration"] ` |
| ` /$defs/ViewBodyResult ` | See value pair 9 | See value pair 9 |
| ` /properties/bodies ` | See value pair 10 | See value pair 10 |
| ` /properties/unmatched ` | See value pair 11 | See value pair 11 |
| ` /required ` | ` ["view", "sheet", "kind", "source", "direction", "place", "settings", "reference_shown_percent", "boundary_mm", "extents", "dimensions", "balloons", "choices"] ` | ` ["view", "sheet", "kind", "source", "direction", "place", "settings", "bodies", "reference_shown_percent", "boundary_mm", "extents", "dimensions", "balloons", "choices"] ` |

#### Value pair 1: ` /$defs/HiddenBodyParam `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "additionalProperties": false,
  "description": "One body of a part a view leaves out (#22107): the occurrences that place it, from the design's root\n(`[]`, the default, for the design's own bodies), and its definition's body name, as\n`drawing.view.inspect` lists the bodies a view draws.",
  "properties": {
    "body": {
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "path": {
      "default": [],
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    }
  },
  "required": [
    "path",
    "body"
  ],
  "type": "object"
}
```

#### Value pair 4: ` /$defs/SettingResult5 `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "description": "One of a saved view's settings: its value, where it comes from (the parent's id when it is a\nparent), and what the view sets itself (null when it follows).",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "from": {
      "$ref": "#/$defs/FromResult"
    },
    "parent": {
      "type": [
        "string",
        "null"
      ]
    },
    "set": true,
    "value": true
  },
  "required": [
    "value",
    "from",
    "set"
  ],
  "type": "object"
}
```

#### Value pair 9: ` /$defs/ViewBodyResult `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "description": "One body a view's design places, as `drawing.view.inspect` lists it (#22107).",
  "properties": {
    "body": {
      "description": "Its definition's body name.",
      "type": "string"
    },
    "drawn": {
      "description": "Whether the view draws it: false when its source doesn't choose it, a `hide` path covers it,\nor `hide_bodies` names it.",
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "path": {
      "description": "The occurrences that place it, from the design's root: `[]` for the design's own bodies.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    }
  },
  "required": [
    "path",
    "body",
    "drawn"
  ],
  "type": "object"
}
```

#### Value pair 10: ` /properties/bodies `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "description": "Every body its design places, in the order the design places them, before its source, `hide` and\n`hide_bodies` leave any out, each by the key `hide_bodies` names it by, with whether it draws it\nnow. Empty when the design places nothing it can read (`extents.provenance` says why).",
  "items": {
    "$ref": "#/$defs/ViewBodyResult"
  },
  "type": "array"
}
```

#### Value pair 11: ` /properties/unmatched `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "description": "The entries of its `hide_bodies` that name no body its design places there: a body renamed or\ndeleted since, which the view draws again if it comes back under its old name. Left out when\nevery entry matches.",
  "items": {
    "$ref": "#/$defs/HiddenBodyParam"
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
