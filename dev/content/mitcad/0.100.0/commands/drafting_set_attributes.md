{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_set_attributes",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_set_attributes.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_set_attributes.json)

2D drafting \> Blocks \> \`drafting\_set\_attributes\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_set_attributes.json)

## Native command JSON Schema

Sets attribute values of a 2D drafting block reference by tag (mitcad#4747). One undo step. Result: drawing, handle. Its reference: model\_reference \{"command": "drafting\_set\_attributes"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_set_attributes" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` handle ` | ` string ` | Yes | An entity's handle, hexadecimal |  |
| ` values ` | ` object ` | Yes | Attribute values by tag (any case) |  |
| ` sheet ` | ` integer ` | No | A sheet (from 0): its paper space; left out, the model space | minimum: ` 0 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_set_attributes",
    "drawing": "D1",
    "handle": "2C",
    "values": {
      "NUMBER": "D8"
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Sets attribute values of a 2D drafting block reference by tag (mitcad#4747). One undo step. Result: drawing, handle. Its reference: model_reference {\"command\": \"drafting_set_attributes\"}.",
  "examples": [
    {
      "cmd": "drafting_set_attributes",
      "drawing": "D1",
      "handle": "2C",
      "values": {
        "NUMBER": "D8"
      }
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_set_attributes"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "handle": {
      "description": "An entity's handle, hexadecimal",
      "type": "string"
    },
    "sheet": {
      "description": "A sheet (from 0): its paper space; left out, the model space",
      "minimum": 0,
      "type": "integer"
    },
    "values": {
      "additionalProperties": {
        "type": "string"
      },
      "description": "Attribute values by tag (any case)",
      "type": "object"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "handle",
    "values"
  ],
  "title": "drafting_set_attributes",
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

#### `drafting_set_attributes`

```json
{"cmd": "drafting_set_attributes", "drawing": "D1", "handle": "2C",
 "values": {"NUMBER": "D8"}}
```

- The values of a block reference's attributes by tag; refused for a
  tag it does not have or a reference on a locked layer. One undo step.
  Answer: `drawing`, `handle`.
