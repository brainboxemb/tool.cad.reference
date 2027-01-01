{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "define_property_type",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/define_property_type.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/define_property_type.json)

Properties

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/define_property_type.json)

## Native command JSON Schema

Defines an own property type. Result: name. Its reference: model\_reference \{"command": "define\_property\_type"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` base ` | ` string ` | Yes | The standard type it is based on | enum: ` ["text", "integer", "number", "length", "area", "volume", "mass", "angle", "boolean", "date"] ` |
| ` cmd ` | ` "define_property_type" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | Its name: not a standard type's |  |
| ` default ` | ` number \| string \| boolean ` | No | Its default value: a JSON number of a quantity is canonical (mm, mm², mm³, kg, radians); text is read in the type's unit, else the design's, unless it names its own ("1.2 m", "500 g") |  |
| ` description ` | ` string ` | No | Its description | default: ` "" ` |
| ` unit ` | ` string ` | No | A quantity's shown unit (m, deg, g); a number's label |  |
| ` values ` | ` array ` of (` number \| string \| boolean `) | No | The allowed values; a property of the type is then a choice |  |


### Structure: ` values `

- ` Array item ` — ` number \| string \| boolean `

### Upstream examples (not replay-verified)

```json
[
  {
    "base": "text",
    "cmd": "define_property_type",
    "default": "matt",
    "name": "Finish",
    "values": [
      "matt",
      "gloss"
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Defines an own property type. Result: name. Its reference: model_reference {\"command\": \"define_property_type\"}.",
  "examples": [
    {
      "base": "text",
      "cmd": "define_property_type",
      "default": "matt",
      "name": "Finish",
      "values": [
        "matt",
        "gloss"
      ]
    }
  ],
  "properties": {
    "base": {
      "description": "The standard type it is based on",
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
      "const": "define_property_type"
    },
    "default": {
      "description": "Its default value: a JSON number of a quantity is canonical (mm, mm², mm³, kg, radians); text is read in the type's unit, else the design's, unless it names its own (\"1.2 m\", \"500 g\")",
      "type": [
        "number",
        "string",
        "boolean"
      ]
    },
    "description": {
      "default": "",
      "description": "Its description",
      "type": "string"
    },
    "name": {
      "description": "Its name: not a standard type's",
      "type": "string"
    },
    "unit": {
      "description": "A quantity's shown unit (m, deg, g); a number's label",
      "type": "string"
    },
    "values": {
      "description": "The allowed values; a property of the type is then a choice",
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
    "name",
    "base"
  ],
  "title": "define_property_type",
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
| `define_property_type` | `name`, `base`, `values`, `unit`, `default`, `description` | `name`. Refused for a standard type's name, a name taken, a unit of another dimension, values not of the base, a default not among the values |
