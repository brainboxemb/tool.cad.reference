{
  "referenceBackend": "mitcad",
  "referenceCategory": "tools",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "document_open",
  "type": "reference",
  "url": "/mitcad/0.100.0/tools/document_open.html"
}

Tools · headless MCP

[Native JSON](../../../../mitcad/0.100.0/tools/document_open.json)

Open a MitCad project within the configured workspace and return its document handle. The source file is not changed. A SolidCraft design (.sc, .solidcraft) is imported with its history into a new, unsaved document (save it with document\_save and a path); a .sc file whose format key is not SolidCraft's is refused.

## MCP inputSchema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string ` | Yes | Path within the configured workspace | minLength: ` 1 `; maxLength: ` 4096 ` |


### Exact MCP inputSchema

```json
{
  "additionalProperties": false,
  "properties": {
    "path": {
      "description": "Path within the configured workspace",
      "maxLength": 4096,
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "path"
  ],
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.
