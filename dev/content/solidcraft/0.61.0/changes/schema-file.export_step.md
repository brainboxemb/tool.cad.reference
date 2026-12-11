{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "file.export_step — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-file.export_step.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/file.export_step.md)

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
  "default": null,
  "description": "Write the model annotations' datums, geometric tolerances and dimensions as AP242 semantic\nPMI on the faces and edges they control (a flat export: an assembly needs `bodies`). What can't be written yet is\nlisted in the reply's `pmi.not_written`. Default: false, no PMI.",
  "type": [
    "boolean",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/PmiWritten ` | See value pair 1 | See value pair 1 |
| ` /properties/pmi ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/PmiWritten"}, {"type": "null"}], "description": "STEP with `pmi: true`: the semantic PMI written and what was not."} `` |

#### Value pair 1: ` /$defs/PmiWritten `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "description": "What `file.export_step` with `pmi: true` wrote as semantic PMI.",
  "properties": {
    "datums": {
      "description": "Datums written, each with its datum feature.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "dimensions": {
      "description": "Dimensions written, with their ± tolerances.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "not_written": {
      "description": "Each datum, frame or dimension not written, with why.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "tolerances": {
      "description": "Geometric tolerances written.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "datums",
    "tolerances",
    "dimensions"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
