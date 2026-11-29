{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "joint.solve — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-joint.solve.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/joint.solve.md)

[Current command](../commands/joint.solve.md)

## Input: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /properties/dof_free_only ` | **Not present** | `` {"default": null, "description": "In `dof`, list only the occurrences that can still move (dof above 0); `omitted.dof`\ncounts the others. Default: false.", "type": ["boolean", "null"]} `` |

## Output: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /$defs/Omitted ` | See value pair 1 | See value pair 1 |
| ` /properties/omitted ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/Omitted"}, {"type": "null"}], "description": "With `dof_free_only`: how many occurrences were left out of `dof`. Left out when none were."} `` |

#### Value pair 1: ` /$defs/Omitted `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "description": "The rows a filter left out of a reply, counted so that a caller knows they are there.",
  "properties": {
    "by_type": {
      "additionalProperties": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "description": "Those joints by type (as `type` names them).",
      "type": "object"
    },
    "dof": {
      "description": "How many occurrences were left out of `dof`.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "floating": {
      "description": "How many floating chains were left out.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "joints": {
      "description": "How many joints were left out.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
