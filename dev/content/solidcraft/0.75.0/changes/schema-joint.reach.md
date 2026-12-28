{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "joint.reach — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/schema-joint.reach.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/joint.reach.md)

## Output: modified

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` /$defs/ExpressionStop ` | See value pair 1 | See value pair 1 |
| ` /properties/stopped_by_expression ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /$defs/ExpressionStop `

**0.74.0**

Not present.

**0.75.0**

```json
{
  "description": "A value a reach would have moved, which an expression keeps where it is.",
  "properties": {
    "expression": {
      "description": "The expression, as it was typed.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "joint": {
      "description": "The joint, by name.",
      "type": "string"
    },
    "value": {
      "description": "The coordinate the expression sets (angle, distance, …), by name.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "joint",
    "value",
    "expression"
  ],
  "type": "object"
}
```

#### Value pair 2: ` /properties/stopped_by_expression `

**0.74.0**

Not present.

**0.75.0**

```json
{
  "description": "The values on its way that expressions set, short of the point: a reach doesn't move them\n(`joint.drive` does, and drops the expression). Left out when there are none.",
  "items": {
    "$ref": "#/$defs/ExpressionStop"
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
