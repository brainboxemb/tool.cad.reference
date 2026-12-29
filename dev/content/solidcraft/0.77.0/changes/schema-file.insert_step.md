{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.77.0",
  "title": "file.insert_step — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.77.0/changes/schema-file.insert_step.html"
}

**Changed** · 0.76.0 → 0.77.0

[Back to version changes](../changes.md)

Previous command: 0.76.0 (historical snapshot; not published as HTML).

[Current command](../commands/file.insert_step.md)

## Input: modified

| Field or JSON Pointer | 0.76.0 | 0.77.0 |
| --- | --- | --- |
| ` /properties/pmi/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/pmi/description `

**0.76.0**

```json
"For a STEP file read by SolidCraft's own reader: true brings its AP242 semantic PMI in as\nmodel annotations (datums and geometric tolerances on the imported faces and edges, on a\nnew annotation plane), as `file.export_step` with `pmi: true` writes it. Default: false."
```

**0.77.0**

```json
"For a STEP file read by SolidCraft's own reader: true brings its AP242 semantic PMI in as\nmodel annotations (datums and geometric tolerances on the imported faces and edges, on a\nnew annotation plane of each component whose bodies have some), as `file.export_step` with\n`pmi: true` writes it. Default: false."
```

## Output: modified

| Field or JSON Pointer | 0.76.0 | 0.77.0 |
| --- | --- | --- |
| ` /$defs/PmiRead/properties/plane/description ` | ` "The annotation plane they were put on; none when nothing came in." ` | `` "The annotation plane they were put on, on the component of the bodies they are on (the first\nof `planes` when several components have some); none when nothing came in." `` |
| ` /$defs/PmiRead/properties/planes ` | **Not present** | ` {"description": "Every annotation plane made, one on each component that has some. Only when there are several.", "items": {"format": "uint64", "minimum": 0, "type": "integer"}, "type": "array"} ` |

Native metadata comparison only; runtime compatibility is not verified.
