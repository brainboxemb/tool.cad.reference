{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "timeline.move_many — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-timeline.move_many.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/timeline.move_many.md)

[Current command](../commands/timeline.move_many.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |
| ` /properties/allow_errors ` | **Not present** | `` {"description": "True: make the move even when it breaks features that worked; they are listed in `broken`.\nDefault: false, the move is refused. `null` is read as absent.", "type": ["boolean", "null"]} `` |

#### Value pair 1: ` /description `

**0.50.0**

```json
"Move features and folders (with everything in them) to a place in the timeline and into a\nfolder, together, as one block and one undo step. The block keeps the order its features had.\nGive at least one of `features` and `groups`. Refused when a feature that worked would fail."
```

**0.52.0**

```json
"Move features and folders (with everything in them) to a place in the timeline and into a\nfolder, together, as one block and one undo step. The block keeps the order its features had.\nGive at least one of `features` and `groups`. Refused when a feature that worked would fail,\nunless `allow_errors` is true."
```

## Output: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs ` | See value pair 1 | See value pair 1 |
| ` /properties/broken ` | **Not present** | `` {"description": "With `allow_errors`: the features the move broke; empty when it broke none. Absent\notherwise.", "items": {"$ref": "#/$defs/BrokenFeature"}, "type": ["array", "null"]} `` |

#### Value pair 1: ` /$defs `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "BrokenFeature": {
    "description": "A feature a move broke, which worked before.",
    "properties": {
      "error": {
        "description": "Why it fails now.",
        "type": "string"
      },
      "feature": {
        "description": "The feature's name.",
        "type": "string"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      }
    },
    "required": [
      "feature",
      "error"
    ],
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
