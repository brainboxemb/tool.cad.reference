{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "inspect.accessibility — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-inspect.accessibility.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/inspect.accessibility.md)

[Current command](../commands/inspect.accessibility.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/Analysis/oneOf ` | See value pair 1 | See value pair 1 |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

#### Value pair 1: ` /$defs/Analysis/oneOf `

**0.45.0**

```json
[
  {
    "properties": {
      "stripes": {
        "format": "double",
        "type": "number"
      },
      "type": {
        "const": "zebra",
        "type": "string"
      }
    },
    "required": [
      "type",
      "stripes"
    ],
    "type": "object"
  },
  {
    "properties": {
      "angle": {
        "format": "double",
        "type": "number"
      },
      "pull": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "type": {
        "const": "draft",
        "type": "string"
      }
    },
    "required": [
      "type",
      "pull",
      "angle"
    ],
    "type": "object"
  },
  {
    "properties": {
      "radius": {
        "format": "double",
        "type": "number"
      },
      "type": {
        "const": "curvature",
        "type": "string"
      }
    },
    "required": [
      "type",
      "radius"
    ],
    "type": "object"
  },
  {
    "properties": {
      "type": {
        "const": "environment",
        "type": "string"
      }
    },
    "required": [
      "type"
    ],
    "type": "object"
  },
  {
    "properties": {
      "dir": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "type": {
        "const": "access",
        "type": "string"
      }
    },
    "required": [
      "type",
      "dir"
    ],
    "type": "object"
  }
]
```

**0.48.1**

```json
[
  {
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "stripes": {
        "format": "double",
        "type": "number"
      },
      "type": {
        "const": "zebra",
        "type": "string"
      }
    },
    "required": [
      "type",
      "stripes"
    ],
    "type": "object"
  },
  {
    "properties": {
      "angle": {
        "format": "double",
        "type": "number"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "pull": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "type": {
        "const": "draft",
        "type": "string"
      }
    },
    "required": [
      "type",
      "pull",
      "angle"
    ],
    "type": "object"
  },
  {
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "radius": {
        "format": "double",
        "type": "number"
      },
      "type": {
        "const": "curvature",
        "type": "string"
      }
    },
    "required": [
      "type",
      "radius"
    ],
    "type": "object"
  },
  {
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "type": {
        "const": "environment",
        "type": "string"
      }
    },
    "required": [
      "type"
    ],
    "type": "object"
  },
  {
    "properties": {
      "dir": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "type": {
        "const": "access",
        "type": "string"
      }
    },
    "required": [
      "type",
      "dir"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
