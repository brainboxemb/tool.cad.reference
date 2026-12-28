{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "file.export_step — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/schema-file.export_step.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/file.export_step.md)

## Input: modified

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |
| ` /properties/pmi/description ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /description `

**0.74.0**

```json
"Export bodies as a STEP file. By default a design with components exports as an assembly, with\n`bodies` only of the components those are in, and a design without as one product. The file is\nSTEP whatever the path's extension."
```

**0.75.0**

```json
"Export bodies as a STEP file. By default a design with components exports as an assembly, with\n`bodies` only of the components those are in, and a design without as one product. The file is\nSTEP whatever the path's extension; `.stpx`, STEP written as XML, is refused."
```

#### Value pair 2: ` /properties/pmi/description `

**0.74.0**

```json
"Write the model annotations' datums, geometric tolerances and dimensions as AP242 semantic\nPMI on the faces and edges they control (a flat export: an assembly needs `bodies`). What can't be written yet is\nlisted in the reply's `pmi.not_written`. Default: false, no PMI."
```

**0.75.0**

```json
"Write the model annotations' datums, geometric tolerances and dimensions, and the sketch\ndimensions that have a tolerance or are exact, as AP242 semantic PMI on the faces and edges\nthey control (a flat export: an assembly needs `bodies`). What can't be written yet is\nlisted in the reply's `pmi.not_written`. Default: false, no PMI."
```

Native metadata comparison only; runtime compatibility is not verified.
