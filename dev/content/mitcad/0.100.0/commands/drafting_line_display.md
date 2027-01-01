{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_line_display",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_line_display.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_line_display.json)

2D drafting \> Layers, line types and the Properties palette \> \`drafting\_line\_display\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_line_display.json)

## Native command JSON Schema

Sets a drawing's line type scales and whether line weights are shown (mitcad#4743), in one undo step. Result: drawing, ltscale, celtscale, lineweights\_shown. Its reference: model\_reference \{"command": "drafting\_line\_display"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_line_display" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` celtscale ` | ` number ` | No | The line type scale new entities take | exclusiveMinimum: ` 0 ` |
| ` lineweights_shown ` | ` boolean ` | No | Line weights shown on the screen (they always plot) |  |
| ` ltscale ` | ` number ` | No | The global line type scale: every line type's dashes | exclusiveMinimum: ` 0 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_line_display",
    "drawing": "D1",
    "lineweights_shown": true,
    "ltscale": 2
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Sets a drawing's line type scales and whether line weights are shown (mitcad#4743), in one undo step. Result: drawing, ltscale, celtscale, lineweights_shown. Its reference: model_reference {\"command\": \"drafting_line_display\"}.",
  "examples": [
    {
      "cmd": "drafting_line_display",
      "drawing": "D1",
      "lineweights_shown": true,
      "ltscale": 2
    }
  ],
  "properties": {
    "celtscale": {
      "description": "The line type scale new entities take",
      "exclusiveMinimum": 0,
      "type": "number"
    },
    "cmd": {
      "const": "drafting_line_display"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "lineweights_shown": {
      "description": "Line weights shown on the screen (they always plot)",
      "type": "boolean"
    },
    "ltscale": {
      "description": "The global line type scale: every line type's dashes",
      "exclusiveMinimum": 0,
      "type": "number"
    }
  },
  "required": [
    "cmd",
    "drawing"
  ],
  "title": "drafting_line_display",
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

#### `drafting_line_display`

```json
{"cmd": "drafting_line_display", "drawing": "D1", "ltscale": 2, "celtscale": 1,
 "lineweights_shown": true}
```

- `ltscale` (`$LTSCALE`, every line type's dashes), `celtscale`
  (`$CELTSCALE`, the scale new entities take), `lineweights_shown`
  (`$LWDISPLAY`: line weights on the screen; they always plot). Answer:
  the three.
