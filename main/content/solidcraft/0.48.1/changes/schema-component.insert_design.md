{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "component.insert_design — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-component.insert_design.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/component.insert_design.md)

[Current command](../commands/component.insert_design.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /anyOf ` | See value pair 1 | See value pair 1 |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

#### Value pair 1: ` /anyOf `

**0.45.0**

```json
[
  {
    "description": "With `reuse`, a link to the file existed: only a new placement of its component.",
    "properties": {
      "component": {
        "description": "The linked component, by id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "occurrence": {
        "description": "The new placement, by id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "occurrence",
      "component"
    ],
    "type": "object"
  },
  {
    "description": "A new component, linked to the file.",
    "properties": {
      "bodies": {
        "description": "The bodies the link brought in.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "component": {
        "description": "The new component, by id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "created_bodies": {
        "description": "The same bodies, as the commands that make bodies report them.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "feature": {
        "description": "The Import feature that holds the bodies, by id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "name": {
        "description": "The component's name.",
        "type": "string"
      },
      "occurrence": {
        "description": "Its placement, by id.",
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "path": {
        "description": "The file as the link stores it (relative to this design's folder when it is saved).",
        "type": "string"
      },
      "warnings": {
        "description": "What the design file gave that did not come in (such as mesh bodies).",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "component",
      "occurrence",
      "name",
      "feature",
      "path",
      "bodies",
      "created_bodies",
      "warnings"
    ],
    "type": "object"
  }
]
```

**0.48.1**

```json
[
  {
    "description": "With `reuse`, a link to the file existed: only a new placement of its component.",
    "properties": {
      "component": {
        "description": "The linked component, by id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "occurrence": {
        "description": "The new placement, by id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "occurrence",
      "component"
    ],
    "type": "object"
  },
  {
    "description": "A new component, linked to the file.",
    "properties": {
      "bodies": {
        "description": "The bodies the link brought in.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "component": {
        "description": "The new component, by id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "created_bodies": {
        "description": "The same bodies, as the commands that make bodies report them.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "feature": {
        "description": "The Import feature that holds the bodies, by id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "name": {
        "description": "The component's name.",
        "type": "string"
      },
      "occurrence": {
        "description": "Its placement, by id.",
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "path": {
        "description": "The file as the link stores it (relative to this design's folder when it is saved).",
        "type": "string"
      },
      "warnings": {
        "description": "What the design file gave that did not come in (such as mesh bodies).",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "component",
      "occurrence",
      "name",
      "feature",
      "path",
      "bodies",
      "created_bodies",
      "warnings"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
