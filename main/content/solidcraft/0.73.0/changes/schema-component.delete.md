{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "component.delete — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-component.delete.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/component.delete.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /description `

**0.61.0**

```json
"Delete a component with its subcomponents, placements and features. Refused for the design\nitself, and for a tree that supplies a body transfer recorded outside it."
```

**0.73.0**

```json
"Delete a component with its subcomponents, placements and features. Refused for the design\nitself, and for a tree that supplies a body transfer recorded outside it. Features outside it\nthat fail without it stay and are named in `failing`."
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs ` | See value pair 1 | See value pair 1 |
| ` /properties/failing ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /$defs `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "FailingFeature": {
    "description": "A feature that worked before a change and now fails to build.",
    "properties": {
      "error": {
        "description": "Why it fails.",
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

#### Value pair 2: ` /properties/failing `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "Features outside them that worked before and fail now (a plane made on the component's\norigin, a sketch on that plane, an extrude of the sketch). Absent when there are none.",
  "items": {
    "$ref": "#/$defs/FailingFeature"
  },
  "type": [
    "array",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
