{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "file.insert_step — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-file.insert_step.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/file.insert_step.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /properties/pmi ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/pmi `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "description": "For a STEP file read by SolidCraft's own reader: true brings its AP242 semantic PMI in as\nmodel annotations (datums and geometric tolerances on the imported faces and edges, on a\nnew annotation plane), as `file.export_step` with `pmi: true` writes it. Default: false.",
  "type": [
    "boolean",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/PmiRead ` | See value pair 1 | See value pair 1 |
| ` /$defs/StepInserted/properties/pmi ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/PmiRead"}, {"type": "null"}], "description": "With `pmi: true`: what of the file's semantic PMI came in."} `` |

#### Value pair 1: ` /$defs/PmiRead `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "description": "What `file.insert_step` with `pmi: true` brought in of the file's semantic PMI.",
  "properties": {
    "datums": {
      "description": "Datums added, each on its datum feature's faces or edges.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "not_read": {
      "description": "Each datum, tolerance or dimension of the file not brought in, with why.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "plane": {
      "description": "The annotation plane they were put on; none when nothing came in.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "tolerances": {
      "description": "Feature control frames added.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "datums",
    "tolerances"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
