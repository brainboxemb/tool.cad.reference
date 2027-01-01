{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_convert_dimensions",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_convert_dimensions.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_convert_dimensions.json)

2D drafting \> Drafting constraints \> \`drafting\_convert\_dimensions\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_convert_dimensions.json)

## Native command JSON Schema

Converts associative dimensions of a drawing's 2D drafting into annotational dimensional constraints of their values, styles and text places (mitcad#4753), one undo step; the dimensions go. Refused for one not tied to what it measures. Result: drawing, constraints. Its reference: model\_reference \{"command": "drafting\_convert\_dimensions"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_convert_dimensions" ` | Yes |  |  |
| ` dimensions ` | ` array ` of (` string `) | Yes | The dimensions, by handle |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` sheet ` | ` integer ` | No | A sheet (from 0): its paper space; left out, the model space | minimum: ` 0 ` |


### Structure: ` dimensions `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_convert_dimensions",
    "dimensions": [
      "3C"
    ],
    "drawing": "D1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Converts associative dimensions of a drawing's 2D drafting into annotational dimensional constraints of their values, styles and text places (mitcad#4753), one undo step; the dimensions go. Refused for one not tied to what it measures. Result: drawing, constraints. Its reference: model_reference {\"command\": \"drafting_convert_dimensions\"}.",
  "examples": [
    {
      "cmd": "drafting_convert_dimensions",
      "dimensions": [
        "3C"
      ],
      "drawing": "D1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_convert_dimensions"
    },
    "dimensions": {
      "description": "The dimensions, by handle",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "sheet": {
      "description": "A sheet (from 0): its paper space; left out, the model space",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "dimensions"
  ],
  "title": "drafting_convert_dimensions",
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

#### `drafting_convert_dimensions`

```json
{"cmd": "drafting_convert_dimensions", "drawing": "D1", "dimensions": ["3C"]}
```

- Each associative dimension tied to what it measures
  (aligned, a horizontal or vertical linear, radius, diameter, a
  two-line angular) becomes an annotational dimensional constraint of
  its value, style and text place; the dimension goes. Answer:
  `constraints`.


### 2D drafting: a long multiline text panned > 2D drafting: dimensions on a polyline's arc

The dimension follows the polyline moved, stretched or edited by its
grips: a vertex moved with the bulge kept changes the arc's center and
radius, and the dimension measures it again. A tie whose segment is no
longer an arc (its bulge made 0) or no longer there is let go. A point
snapped to an arc segment's center ties to it too. A radius or diameter
on an arc segment converts into a dimensional constraint on that segment
(`drafting_convert_dimensions`: a Radius or Diameter constraint on the
polyline's `segment`).
