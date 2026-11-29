{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "sketch.constraint.equal — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-sketch.constraint.equal.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/sketch.constraint.equal.md)

[Current command](../commands/sketch.constraint.equal.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/Constrained/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /anyOf ` | See value pair 2 | See value pair 2 |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

#### Value pair 2: ` /anyOf `

**0.45.0**

```json
[
  {
    "$ref": "#/$defs/Constrained",
    "description": "`a` and `b`: one Equal constraint."
  },
  {
    "description": "`curves`: an Equal constraint from the first curve to each other one (a pair that was\nalready equal is left out).",
    "properties": {
      "constraints": {
        "description": "The constraints added.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "sketch": {
        "description": "The sketch's solve: `{solved, dof}`."
      }
    },
    "required": [
      "constraints",
      "sketch"
    ],
    "type": "object"
  }
]
```

**0.48.1**

```json
[
  {
    "$ref": "#/$defs/Constrained",
    "description": "`a` and `b`: one Equal constraint."
  },
  {
    "description": "`curves`: an Equal constraint from the first curve to each other one (a pair that was\nalready equal is left out).",
    "properties": {
      "constraints": {
        "description": "The constraints added.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "sketch": {
        "description": "The sketch's solve: `{solved, dof}`."
      }
    },
    "required": [
      "constraints",
      "sketch"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
