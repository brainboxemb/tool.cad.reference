{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "document.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-document.inspect.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/document.inspect.md)

[Current command](../commands/document.inspect.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/BodyFailure/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/BodyFigures/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/BodyMeasurement/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/BoundingBox/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/DocumentBody/anyOf ` | See value pair 5 | See value pair 5 |
| ` /$defs/DocumentBody/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/DocumentParam/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/DocumentSketch/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/ErrorCodeReply ` | See value pair 9 | See value pair 9 |
| ` /$defs/GeometryDefect/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/KernelCounts/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/TimelineEntry/properties/error_code ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/ErrorCodeReply"}, {"type": "null"}], "description": "The stable code of the kernel call it failed with; present only when it failed with one."} ` |
| ` /$defs/TimelineEntry/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/TimelineSummary/properties/error_code ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/ErrorCodeReply"}, {"type": "null"}], "description": "The stable code of the kernel call it failed with; present only when it failed with one."} ` |
| ` /$defs/TimelineSummary/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

#### Value pair 5: ` /$defs/DocumentBody/anyOf `

**0.45.0**

```json
[
  {
    "description": "Without `measure`.",
    "properties": {
      "feature": {
        "description": "The feature that made it, by id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "name": {
        "type": "string"
      }
    },
    "required": [
      "name",
      "feature"
    ],
    "type": "object"
  },
  {
    "$ref": "#/$defs/BodyMeasurement",
    "description": "With `measure`."
  }
]
```

**0.48.1**

```json
[
  {
    "description": "Without `measure`.",
    "properties": {
      "feature": {
        "description": "The feature that made it, by id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "name": {
        "type": "string"
      }
    },
    "required": [
      "name",
      "feature"
    ],
    "type": "object"
  },
  {
    "$ref": "#/$defs/BodyMeasurement",
    "description": "With `measure`."
  }
]
```

#### Value pair 9: ` /$defs/ErrorCodeReply `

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

Native metadata comparison only; runtime compatibility is not verified.
