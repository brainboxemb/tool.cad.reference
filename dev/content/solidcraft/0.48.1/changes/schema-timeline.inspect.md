{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "timeline.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-timeline.inspect.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/timeline.inspect.md)

[Current command](../commands/timeline.inspect.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/ErrorCodeReply ` | See value pair 1 | See value pair 1 |
| ` /$defs/FeatureInfo/properties/error_code ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/ErrorCodeReply"}, {"type": "null"}], "description": "The stable code of the kernel call it fails with; present only when it fails with one."} ` |
| ` /$defs/FeatureInfo/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/FeatureInput/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/OmittedField/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /anyOf ` | See value pair 6 | See value pair 6 |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

#### Value pair 1: ` /$defs/ErrorCodeReply `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "description": "A failed kernel call's stable code: equal for two failures of one kind at one place in the\nkernel, whatever the design, its numbers or its names, so failures are grouped by it.",
  "properties": {
    "call": {
      "description": "The kernel call that failed, such as `blend`.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "kind": {
      "description": "The kernel's number for the kind of failure, never reused; 0 for one the kernel's\noperations library decided itself.",
      "format": "uint16",
      "maximum": 65535,
      "minimum": 0,
      "type": "integer"
    },
    "operation": {
      "description": "The kernel routine that failed (a module path), or for kind 0 the library's name of the\nerror.",
      "type": "string"
    }
  },
  "required": [
    "call",
    "kind",
    "operation"
  ],
  "type": "object"
}
```

#### Value pair 6: ` /anyOf `

**0.45.0**

```json
[
  {
    "description": "A timeline folder, for `group`.",
    "properties": {
      "features": {
        "description": "Its features, by id.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "group": {
        "description": "The folder, by id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "joints": {
        "description": "Its joints, by id.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "name": {
        "description": "Its name.",
        "type": "string"
      },
      "parent": {
        "description": "The folder that holds it; null at the timeline root.",
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      }
    },
    "required": [
      "group",
      "name",
      "parent",
      "features",
      "joints"
    ],
    "type": "object"
  },
  {
    "$ref": "#/$defs/FeatureInfo",
    "description": "A feature, for `feature`."
  }
]
```

**0.48.1**

```json
[
  {
    "description": "A timeline folder, for `group`.",
    "properties": {
      "features": {
        "description": "Its features, by id.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "group": {
        "description": "The folder, by id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "joints": {
        "description": "Its joints, by id.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "name": {
        "description": "Its name.",
        "type": "string"
      },
      "parent": {
        "description": "The folder that holds it; null at the timeline root.",
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      }
    },
    "required": [
      "group",
      "name",
      "parent",
      "features",
      "joints"
    ],
    "type": "object"
  },
  {
    "$ref": "#/$defs/FeatureInfo",
    "description": "A feature, for `feature`."
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
