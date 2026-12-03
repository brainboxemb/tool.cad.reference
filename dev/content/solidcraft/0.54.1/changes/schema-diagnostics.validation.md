{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "diagnostics.validation — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-diagnostics.validation.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/diagnostics.validation.md)

[Current command](../commands/diagnostics.validation.md)

## Input: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /properties/prove ` | **Not present** | `` {"default": false, "description": "Check the bodies now: the faces built with Certify Geometry off are proved first, and the\nreply says what the proofs gave (`proved`). Default false.", "type": "boolean"} `` |

## Output: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /$defs/FacesProved ` | See value pair 1 | See value pair 1 |
| ` /properties/proved ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/FacesProved"}, {"type": "null"}], "description": "With `prove`: what proving the faces built with Certify Geometry off gave."} `` |

#### Value pair 1: ` /$defs/FacesProved `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "description": "What proving the faces built with Certify Geometry off gave, over every body of the design.",
  "properties": {
    "bodies": {
      "description": "The bodies that had such faces.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "checked": {
      "description": "Faces proved within looser bounds than they were built with.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "not_proved": {
      "description": "Each body with a face not proved, by name.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "proved": {
      "description": "Faces proved within the bounds they were built with.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "unchecked": {
      "description": "Faces not proved: kept as built, still unchecked.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "bodies",
    "proved",
    "checked",
    "unchecked"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
