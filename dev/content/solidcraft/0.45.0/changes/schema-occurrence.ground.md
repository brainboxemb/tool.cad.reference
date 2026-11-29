{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "occurrence.ground — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-occurrence.ground.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/occurrence.ground.md)

[Current command](../commands/occurrence.ground.md)

## Output: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /$defs ` | See value pair 1 | See value pair 1 |
| ` /properties/conflicts ` | **Not present** | ` {"description": "The joints that disagree with the placement found through others.", "items": {"$ref": "#/$defs/JointProblem"}, "type": "array"} ` |
| ` /properties/dof ` | **Not present** | `` {"description": "Each occurrence's remaining degrees of freedom (6 free, 0 fixed). Left out with `quiet`.", "items": {"$ref": "#/$defs/OccurrenceDof"}, "type": ["array", "null"]} `` |
| ` /properties/errors ` | **Not present** | ` {"description": "The joints that could not be applied (a lost origin, an expression that no longer works).", "items": {"$ref": "#/$defs/JointProblem"}, "type": "array"} ` |
| ` /properties/fixed ` | **Not present** | `` {"description": "The occurrences fixed in place (grounded, or the root), by id. Left out with `quiet`.", "items": {"format": "uint64", "minimum": 0, "type": "integer"}, "type": ["array", "null"]} `` |
| ` /properties/moved ` | **Not present** | ` {"description": "Names of occurrences whose world placement changed in the solve (their first path when\nnested in a component placed more than once). Empty also when already correctly placed.", "items": {"type": "string"}, "type": "array"} ` |
| ` /properties/transform ` | See value pair 7 | See value pair 7 |
| ` /required ` | ` ["occurrence", "grounded"] ` | ` ["occurrence", "grounded", "transform", "moved", "conflicts", "errors"] ` |

#### Value pair 1: ` /$defs `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "JointProblem": {
    "description": "A joint the solve reports: its id, name and why.",
    "properties": {
      "joint": {
        "description": "The joint, by id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "name": {
        "description": "The joint's name.",
        "type": "string"
      },
      "why": {
        "description": "Why it conflicts or could not be applied.",
        "type": "string"
      }
    },
    "required": [
      "joint",
      "name",
      "why"
    ],
    "type": "object"
  },
  "OccurrenceDof": {
    "description": "The degrees of freedom one occurrence keeps (6 free, 0 fixed).",
    "properties": {
      "dof": {
        "description": "Its remaining degrees of freedom.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "occurrence": {
        "description": "The occurrence, by id (0 is the root).",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "occurrence",
      "dof"
    ],
    "type": "object"
  }
}
```

#### Value pair 7: ` /properties/transform `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "description": "The resulting placement within its parent, in the design's column-major matrix form.",
  "items": {
    "items": {
      "format": "double",
      "type": "number"
    },
    "maxItems": 4,
    "minItems": 4,
    "type": "array"
  },
  "maxItems": 4,
  "minItems": 4,
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
