{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_region",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_region.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_region.json)

2D drafting \> Drafting regions \> \`drafting\_region\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_region.json)

## Native command JSON Schema

Makes regions of closed objects (mitcad#5218), one undo step: each closed polyline, circle, full ellipse and closed spline, and each chain of lines, arcs, open polylines, elliptical arcs and open splines meeting end to end that closes, becomes a region on the current layer; the objects used are erased. Refused when nothing closes. Result: drawing, handles (the regions), erased, not\_closed (how many objects form no closed loop). Its reference: model\_reference \{"command": "drafting\_region"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_region" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` handles ` | ` array ` of (` string `) | Yes | The objects, by their handles | minItems: ` 1 ` |
| ` sheet ` | ` integer ` | No | A sheet (from 0): its paper space; left out, the model space | minimum: ` 0 ` |


### Structure: ` handles `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_region",
    "drawing": "D1",
    "handles": [
      "2A",
      "2B"
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Makes regions of closed objects (mitcad#5218), one undo step: each closed polyline, circle, full ellipse and closed spline, and each chain of lines, arcs, open polylines, elliptical arcs and open splines meeting end to end that closes, becomes a region on the current layer; the objects used are erased. Refused when nothing closes. Result: drawing, handles (the regions), erased, not_closed (how many objects form no closed loop). Its reference: model_reference {\"command\": \"drafting_region\"}.",
  "examples": [
    {
      "cmd": "drafting_region",
      "drawing": "D1",
      "handles": [
        "2A",
        "2B"
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_region"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "handles": {
      "description": "The objects, by their handles",
      "items": {
        "type": "string"
      },
      "minItems": 1,
      "type": "array"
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
    "handles"
  ],
  "title": "drafting_region",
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

#### `drafting_region`

```json
{"cmd": "drafting_region", "drawing": "D1", "handles": ["2A", "2B"]}
```

Each closed polyline (or one whose ends meet), circle, full ellipse and
closed spline among `handles`, and each chain of lines, arcs, open
polylines, elliptical arcs and open splines meeting end to end that
closes, becomes a region on the current layer; the objects used are
erased. One undo step (`Region in Drawing1`). Refused when nothing
closes (`The selected objects form no closed loop.`). Answer: `drawing`,
`handles` (the regions), `erased`, `not_closed` (the objects that form
no closed loop).
