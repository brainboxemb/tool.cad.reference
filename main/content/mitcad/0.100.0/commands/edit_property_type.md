{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "edit_property_type",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/edit_property_type.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/edit_property_type.json)

Properties

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/edit_property_type.json)

## Native command JSON Schema

Changes an own property type. Result: name. Its reference: model\_reference \{"command": "edit\_property\_type"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "edit_property_type" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The type |  |
| ` base ` | ` string ` | No | Its base type, only while no property uses it | enum: ` ["text", "integer", "number", "length", "area", "volume", "mass", "angle", "boolean", "date"] ` |
| ` default ` | ` number \| string \| boolean \| null ` | No | Its default; null removes it |  |
| ` description ` | ` string ` | No | Its description |  |
| ` new_name ` | ` string ` | No | Its new name; its properties follow |  |
| ` unit ` | ` string \| null ` | No | Its unit; null removes it |  |
| ` values ` | ` array ` of (` number \| string \| boolean `) | No | The allowed values; each property's value must stay allowed |  |


### Structure: ` values `

- ` Array item ` — ` number \| string \| boolean `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "edit_property_type",
    "default": null,
    "name": "Finish",
    "values": [
      "matt",
      "gloss",
      "satin"
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes an own property type. Result: name. Its reference: model_reference {\"command\": \"edit_property_type\"}.",
  "examples": [
    {
      "cmd": "edit_property_type",
      "default": null,
      "name": "Finish",
      "values": [
        "matt",
        "gloss",
        "satin"
      ]
    }
  ],
  "properties": {
    "base": {
      "description": "Its base type, only while no property uses it",
      "enum": [
        "text",
        "integer",
        "number",
        "length",
        "area",
        "volume",
        "mass",
        "angle",
        "boolean",
        "date"
      ],
      "type": "string"
    },
    "cmd": {
      "const": "edit_property_type"
    },
    "default": {
      "description": "Its default; null removes it",
      "type": [
        "number",
        "string",
        "boolean",
        "null"
      ]
    },
    "description": {
      "description": "Its description",
      "type": "string"
    },
    "name": {
      "description": "The type",
      "type": "string"
    },
    "new_name": {
      "description": "Its new name; its properties follow",
      "type": "string"
    },
    "unit": {
      "description": "Its unit; null removes it",
      "type": [
        "string",
        "null"
      ]
    },
    "values": {
      "description": "The allowed values; each property's value must stay allowed",
      "items": {
        "type": [
          "number",
          "string",
          "boolean"
        ]
      },
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "name"
  ],
  "title": "edit_property_type",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Properties

| Command | Fields | Result |
|---|---|---|
| `edit_property_type` | `name`, and what changes: `new_name` (its properties follow), `base` (only while no property uses it), `values` (each property's value must stay allowed), `unit` and `default` (`null` removes them), `description` | `name` |
