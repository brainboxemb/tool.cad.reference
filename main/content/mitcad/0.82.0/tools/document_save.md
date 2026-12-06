{
  "referenceBackend": "mitcad",
  "referenceCategory": "tools",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "document_save",
  "type": "reference",
  "url": "/mitcad/0.82.0/tools/document_save.html"
}

Tools · headless MCP

[Native JSON](../../../../mitcad/0.82.0/tools/document_save.json)

Save a document as a MitCad project inside the workspace. An existing file requires overwrite:true.

## MCP inputSchema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` document ` | ` string ` | Yes | Explicit document handle returned by document\_create or document\_open | minLength: ` 1 `; maxLength: ` 256 ` |
| ` path ` | ` string ` | Yes | Path within the configured workspace | minLength: ` 1 `; maxLength: ` 4096 ` |
| ` effort ` | ` number ` | No | URDF: the effort limit of revolute (N m) and prismatic (N) joints | default: ` 100 `; exclusiveMinimum: ` 0 ` |
| ` overwrite ` | ` boolean ` | No | Explicitly allow replacement of an existing file | default: ` false ` |
| ` package ` | ` string ` | No | URDF: the ROS package's name (lower-case letters, digits and single underscores, starting with a letter); the file's name made one by default | minLength: ` 1 `; maxLength: ` 1024 ` |
| ` velocity ` | ` number ` | No | URDF: the velocity limit of revolute (rad/s) and prismatic (m/s) joints | default: ` 1 `; exclusiveMinimum: ` 0 ` |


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
    "effort": {
      "default": 100,
      "description": "URDF: the effort limit of revolute (N m) and prismatic (N) joints",
      "exclusiveMinimum": 0,
      "type": "number"
    },
    "overwrite": {
      "default": false,
      "description": "Explicitly allow replacement of an existing file",
      "type": "boolean"
    },
    "package": {
      "description": "URDF: the ROS package's name (lower-case letters, digits and single underscores, starting with a letter); the file's name made one by default",
      "maxLength": 1024,
      "minLength": 1,
      "type": "string"
    },
    "path": {
      "description": "Path within the configured workspace",
      "maxLength": 4096,
      "minLength": 1,
      "type": "string"
    },
    "velocity": {
      "default": 1,
      "description": "URDF: the velocity limit of revolute (rad/s) and prismatic (m/s) joints",
      "exclusiveMinimum": 0,
      "type": "number"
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
