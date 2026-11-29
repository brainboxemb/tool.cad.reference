{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "motion.export — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-motion.export.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/motion.export.md)

[Current command](../commands/motion.export.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/ContactStop/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/LoopStop/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/PartPose/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/Pose/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/StudySample/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /anyOf ` | See value pair 6 | See value pair 6 |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

#### Value pair 6: ` /anyOf `

**0.45.0**

```json
[
  {
    "description": "Without `path`: the samples themselves.",
    "properties": {
      "samples": {
        "items": {
          "$ref": "#/$defs/StudySample"
        },
        "type": "array"
      },
      "steps": {
        "description": "The study's number of steps.",
        "format": "uint32",
        "minimum": 0,
        "type": "integer"
      },
      "study": {
        "description": "The study's name.",
        "type": "string"
      }
    },
    "required": [
      "study",
      "steps",
      "samples"
    ],
    "type": "object"
  },
  {
    "description": "With `path`: the file written, and how many samples it holds.",
    "properties": {
      "path": {
        "type": "string"
      },
      "samples": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "path",
      "samples"
    ],
    "type": "object"
  }
]
```

**0.48.1**

```json
[
  {
    "description": "Without `path`: the samples themselves.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "samples": {
        "items": {
          "$ref": "#/$defs/StudySample"
        },
        "type": "array"
      },
      "steps": {
        "description": "The study's number of steps.",
        "format": "uint32",
        "minimum": 0,
        "type": "integer"
      },
      "study": {
        "description": "The study's name.",
        "type": "string"
      }
    },
    "required": [
      "study",
      "steps",
      "samples"
    ],
    "type": "object"
  },
  {
    "description": "With `path`: the file written, and how many samples it holds.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "path": {
        "type": "string"
      },
      "samples": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "path",
      "samples"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
