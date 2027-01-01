{
  "referenceBackend": "mitcad",
  "referenceCategory": "tools",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "document_save",
  "type": "reference",
  "url": "/mitcad/0.100.0/tools/document_save.html"
}

Tools · headless MCP

[Native JSON](../../../../mitcad/0.100.0/tools/document_save.json)

Save a document as a MitCad project inside the workspace. An existing file requires overwrite:true.

## MCP inputSchema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` document ` | ` string ` | Yes | Explicit document handle returned by document\_create or document\_open | minLength: ` 1 `; maxLength: ` 256 ` |
| ` path ` | ` string ` | Yes | Path within the configured workspace | minLength: ` 1 `; maxLength: ` 4096 ` |
| ` export_on_save ` | ` boolean ` | No | Also write the design's Export on Save files (set\_export\_on\_save); existing ones need overwrite. The result lists them in exported | default: ` false ` |
| ` overwrite ` | ` boolean ` | No | Explicitly allow replacement of an existing file | default: ` false ` |


### Exact MCP inputSchema

```json
{
  "additionalProperties": false,
  "properties": {
    "document": {
      "description": "Explicit document handle returned by document_create or document_open",
      "maxLength": 256,
      "minLength": 1,
      "type": "string"
    },
    "export_on_save": {
      "default": false,
      "description": "Also write the design's Export on Save files (set_export_on_save); existing ones need overwrite. The result lists them in exported",
      "type": "boolean"
    },
    "overwrite": {
      "default": false,
      "description": "Explicitly allow replacement of an existing file",
      "type": "boolean"
    },
    "path": {
      "description": "Path within the configured workspace",
      "maxLength": 4096,
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "document",
    "path"
  ],
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.
