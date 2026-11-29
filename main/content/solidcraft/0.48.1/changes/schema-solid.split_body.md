{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "solid.split_body — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-solid.split_body.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/solid.split_body.md)

[Current command](../commands/solid.split_body.md)

## Input: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/ToolSheet ` | See value pair 1 | See value pair 1 |
| ` /properties/tool_faces ` | **Not present** | `` {"description": "With `tool_sheet` `faces`: a point on each other face of the tool body that cuts.", "items": {"$ref": "#/$defs/Point3"}, "type": ["array", "null"]} `` |
| ` /properties/tool_sheet ` | See value pair 3 | See value pair 3 |

#### Value pair 1: ` /$defs/ToolSheet `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "description": "What of Split Body's tool body cuts (`tool_sheet`).",
  "oneOf": [
    {
      "const": "extended",
      "description": "The tool face's surface, extended.",
      "type": "string"
    },
    {
      "const": "faces",
      "description": "The picked faces, exactly as they are.",
      "type": "string"
    },
    {
      "const": "body",
      "description": "Every face of the tool's surface body, exactly as it is.",
      "type": "string"
    }
  ]
}
```

#### Value pair 3: ` /properties/tool_sheet `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/ToolSheet"
    },
    {
      "type": "null"
    }
  ],
  "description": "With `tool`: what of the tool body cuts. `extended` (the default): the face's surface\nextended. `faces`: the `tool` face and the faces at `tool_faces`, exactly as they are, not\nextended. `body`: every face of the tool's surface body, exactly as it is."
}
```

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/FeatureNotice/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/NoticeAction/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

Native metadata comparison only; runtime compatibility is not verified.
