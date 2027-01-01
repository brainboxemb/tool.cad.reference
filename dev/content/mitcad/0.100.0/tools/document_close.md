{
  "referenceBackend": "mitcad",
  "referenceCategory": "tools",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "document_close",
  "type": "reference",
  "url": "/mitcad/0.100.0/tools/document_close.html"
}

Tools · headless MCP

[Native JSON](../../../../mitcad/0.100.0/tools/document_close.json)

Close a document. Unsaved changes prevent closing unless discard is explicitly true.

## MCP inputSchema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` document ` | ` string ` | Yes | Explicit document handle returned by document\_create or document\_open | minLength: ` 1 `; maxLength: ` 256 ` |
| ` discard ` | ` boolean ` | No | Explicitly discard unsaved changes | default: ` false ` |


### Exact MCP inputSchema

```json
{
  "additionalProperties": false,
  "properties": {
    "discard": {
      "default": false,
      "description": "Explicitly discard unsaved changes",
      "type": "boolean"
    },
    "document": {
      "description": "Explicit document handle returned by document_create or document_open",
      "maxLength": 256,
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "document"
  ],
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.
