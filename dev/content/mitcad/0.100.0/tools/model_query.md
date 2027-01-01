{
  "referenceBackend": "mitcad",
  "referenceCategory": "tools",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "model_query",
  "type": "reference",
  "url": "/mitcad/0.100.0/tools/model_query.html"
}

Tools · headless MCP

[Native JSON](../../../../mitcad/0.100.0/tools/model_query.json)

Read a document using one existing JSON model query. model\_reference lists the query names and gives each one's arguments and result (identities and units too). print\_thickness answers its summary only (thinnest wall, where, regions, thin\_triangles) unless the query sets triangles (true, with max\_triangles to cap them). What numbers miss (a slab past a gable, a cut under a step) shows in a picture: model\_render.

## MCP inputSchema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` document ` | ` string ` | Yes | Explicit document handle returned by document\_create or document\_open | minLength: ` 1 `; maxLength: ` 256 ` |
| ` query ` | ` object ` | Yes | One JSON query object \{"query": "\<name\>", ...its fields\}, for example \{"query": "bodies", "properties": true\}; model\_reference lists the queries and gives each one's fields |  |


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
    "query": {
      "description": "One JSON query object {\"query\": \"<name>\", ...its fields}, for example {\"query\": \"bodies\", \"properties\": true}; model_reference lists the queries and gives each one's fields",
      "type": "object"
    }
  },
  "required": [
    "document",
    "query"
  ],
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.
