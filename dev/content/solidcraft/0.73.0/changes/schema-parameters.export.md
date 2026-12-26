{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "parameters.export — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-parameters.export.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/parameters.export.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /description ` | ` "Export the user parameters as CSV or JSON text, and write it to a file when a path is\ngiven. Changes nothing in the design." ` | `` "Export parameters as CSV or JSON text, and write it to a file when a path is given.\nBy default the table holds only user parameters, ready for `parameters.import`." `` |
| ` /properties/include_model ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /properties/include_model `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "default": null,
  "description": "Also report sketch dimensions, named driven dimensions and feature inputs. Adds `source`,\n`owner` (sketch or feature name) and `input` (input label) to each row. Default: false.",
  "type": [
    "boolean",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/not_exported ` | **Not present** | `` {"description": "How many dimension parameters (a feature's inputs, a sketch's dimensions) the design has.\nExport writes user parameters only, so none of these is in `text` (#28815).", "format": "uint", "minimum": 0, "type": "integer"} `` |
| ` /properties/note ` | **Not present** | ` {"description": "Set when no parameter was written although the design has dimension parameters: why the\nexport is empty and what to do.", "type": ["string", "null"]} ` |
| ` /required ` | ` ["format", "path", "text"] ` | ` ["format", "path", "text", "not_exported"] ` |

Native metadata comparison only; runtime compatibility is not verified.
