{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "drawing.view.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/schema-drawing.view.inspect.html"
}

**Changed** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Previous command](../../0.56.0/commands/drawing.view.inspect.md)

[Current command](../commands/drawing.view.inspect.md)

## Output: modified

| Field or JSON Pointer | 0.56.0 | 0.57.0 |
| --- | --- | --- |
| ` /$defs/OverlaysResult ` | See value pair 1 | See value pair 1 |
| ` /$defs/PositionResult ` | See value pair 2 | See value pair 2 |
| ` /$defs/SettingsResult/properties/overlays ` | **Not present** | `` {"$ref": "#/$defs/OverlaysResult", "description": "The other positions it draws over its own, in phantom lines: a list of positions as `pose`\nshows one."} `` |
| ` /$defs/SettingsResult/required ` | ` ["scale", "visual_style", "reference_style", "reference_hides_model", "tangent_edges", "line_group", "occurrences", "hide", "hide_bodies", "shows", "exploded", "pose", "configuration"] ` | ` ["scale", "visual_style", "reference_style", "reference_hides_model", "tangent_edges", "line_group", "occurrences", "hide", "hide_bodies", "shows", "exploded", "pose", "overlays", "configuration"] ` |

#### Value pair 1: ` /$defs/OverlaysResult `

**0.56.0**

Not present.

**0.57.0**

```json
{
  "description": "A view's overlays as inspect shows them (#13048): the setting, and what each draws, in its order.",
  "properties": {
    "drawn": {
      "items": {
        "$ref": "#/$defs/PositionResult"
      },
      "type": "array"
    },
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
    "set",
    "drawn"
  ],
  "type": "object"
}
```

#### Value pair 2: ` /$defs/PositionResult `

**0.56.0**

Not present.

**0.57.0**

```json
{
  "description": "What a position of a view's assembly draws, for one other than the design's own placement.",
  "properties": {
    "drawn": {
      "description": "The joints it draws, at the values they take once driven (a value past a limit draws at the\nlimit), in degrees and mm. Empty when the joints can't be driven.",
      "items": {
        "$ref": "#/$defs/DrawnJointResult"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "skipped": {
      "description": "The ids of the joints it names that the design no longer has.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "study": {
      "anyOf": [
        {
          "$ref": "#/$defs/StudyStepResult"
        },
        {
          "type": "null"
        }
      ],
      "description": "The motion study step it draws, for a step of a study the design has: a saved step past the\nstudy's end draws its last."
    }
  },
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
