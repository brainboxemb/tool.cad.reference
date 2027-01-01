{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_boundary",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_boundary.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_boundary.json)

2D drafting \> Drafting regions \> \`drafting\_boundary\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_boundary.json)

## Native command JSON Schema

Makes the boundary of the area around each point (mitcad#5218), one undo step: the smallest area closed by lines, arcs, circles, polylines, ellipses and splines (regions too) that holds the point, as Hatch finds it, and with islands the islands bordering it, each loop a closed polyline (arcs as bulges, elliptical and spline pieces as arcs within 0.01 mm) or a region of its own, on the current layer with the current properties. A point outside every closed area is refused. Result: drawing, handles (the objects made). Its reference: model\_reference \{"command": "drafting\_boundary"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_boundary" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` points ` | ` array ` of (` array ` of (` number `)) | Yes | Points inside the areas, in the space's unit | minItems: ` 1 ` |
| ` islands ` | ` boolean ` | No | Whether the islands bordering each area make boundaries too; true when left out |  |
| ` object_type ` | ` string ` | No | What each loop becomes; polyline when left out | enum: ` ["polyline", "region"] ` |
| ` sheet ` | ` integer ` | No | A sheet (from 0): its paper space; left out, the model space | minimum: ` 0 ` |


### Structure: ` points `

- ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_boundary",
    "drawing": "D1",
    "points": [
      [
        50,
        30
      ]
    ]
  },
  {
    "cmd": "drafting_boundary",
    "drawing": "D1",
    "islands": false,
    "object_type": "region",
    "points": [
      [
        50,
        30
      ]
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Makes the boundary of the area around each point (mitcad#5218), one undo step: the smallest area closed by lines, arcs, circles, polylines, ellipses and splines (regions too) that holds the point, as Hatch finds it, and with islands the islands bordering it, each loop a closed polyline (arcs as bulges, elliptical and spline pieces as arcs within 0.01 mm) or a region of its own, on the current layer with the current properties. A point outside every closed area is refused. Result: drawing, handles (the objects made). Its reference: model_reference {\"command\": \"drafting_boundary\"}.",
  "examples": [
    {
      "cmd": "drafting_boundary",
      "drawing": "D1",
      "points": [
        [
          50,
          30
        ]
      ]
    },
    {
      "cmd": "drafting_boundary",
      "drawing": "D1",
      "islands": false,
      "object_type": "region",
      "points": [
        [
          50,
          30
        ]
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_boundary"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "islands": {
      "description": "Whether the islands bordering each area make boundaries too; true when left out",
      "type": "boolean"
    },
    "object_type": {
      "description": "What each loop becomes; polyline when left out",
      "enum": [
        "polyline",
        "region"
      ],
      "type": "string"
    },
    "points": {
      "description": "Points inside the areas, in the space's unit",
      "items": {
        "items": {
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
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
    "points"
  ],
  "title": "drafting_boundary",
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

#### `drafting_boundary`

```json
{"cmd": "drafting_boundary", "drawing": "D1", "points": [[50, 30]],
 "object_type": "region"}
```

For each point (in the model space, or `sheet`'s paper space) the
smallest area closed by lines, arcs, circles, polylines, ellipses,
splines and regions that holds it, as Hatch finds it, and with `islands`
(true by default) the islands bordering it: each loop becomes a closed
polyline (`object_type` `polyline`, the default: arcs as bulges, a whole
circle as two, elliptical and spline pieces as arcs no farther than 0.01
mm) or a region of its own (`region`), counter-clockwise, on the current
layer with the current properties. One undo step (`Boundary in
Drawing1`). Refused, nothing changed: no point, a point outside every
closed area (Hatch's words). Answer: `drawing`, `handles`.
