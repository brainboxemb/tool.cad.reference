{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_clip_xref",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_clip_xref.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_clip_xref.json)

2D drafting \> References clipped, opened and edited \> \`drafting\_clip\_xref\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_clip_xref.json)

## Native command JSON Schema

Clips a block reference or an external reference of a drawing's 2D drafting (mitcad#5215), one undo step: a new boundary (two points: a rectangle's corners; three or more: a polygon whose sides do not cross) in the space's coordinates replaces an old one and is kept in the reference's block coordinates, so it moves, turns and scales with the reference; the reference then shows only what lies inside it (outside with invert), curves and fills cut at the boundary. Without a boundary: on turns clipping on or off (the boundary kept), invert inverts the reference's own boundary, delete takes it out, generate\_polyline draws it as a closed polyline on the current layer. Result: drawing, reference, clip (boundary in block coordinates, inverted, on; null without one), polyline. Its reference: model\_reference \{"command": "drafting\_clip\_xref"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_clip_xref" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` reference ` | ` string ` | Yes | The block reference or external reference, by its handle |  |
| ` boundary ` | ` array ` of (` array ` of (` number `)) | No | A new boundary in the space's coordinates: two corners of a rectangle, or three or more points of a polygon | minItems: ` 2 ` |
| ` delete ` | ` boolean ` | No | Take the boundary out |  |
| ` generate_polyline ` | ` boolean ` | No | Draw the boundary as a closed polyline |  |
| ` invert ` | ` boolean ` | No | Keep what lies outside the boundary; without a boundary, the reference's own boundary inverted (true) or not |  |
| ` on ` | ` boolean ` | No | Clipping on or off, the boundary kept |  |
| ` sheet ` | ` integer ` | No | A sheet (from 0): the reference is in its paper space; left out, in the model space | minimum: ` 0 ` |


### Structure: ` boundary `

- ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "boundary": [
      [
        0,
        0
      ],
      [
        40,
        30
      ]
    ],
    "cmd": "drafting_clip_xref",
    "drawing": "D1",
    "reference": "2A0"
  },
  {
    "cmd": "drafting_clip_xref",
    "drawing": "D1",
    "on": false,
    "reference": "2A0"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Clips a block reference or an external reference of a drawing's 2D drafting (mitcad#5215), one undo step: a new boundary (two points: a rectangle's corners; three or more: a polygon whose sides do not cross) in the space's coordinates replaces an old one and is kept in the reference's block coordinates, so it moves, turns and scales with the reference; the reference then shows only what lies inside it (outside with invert), curves and fills cut at the boundary. Without a boundary: on turns clipping on or off (the boundary kept), invert inverts the reference's own boundary, delete takes it out, generate_polyline draws it as a closed polyline on the current layer. Result: drawing, reference, clip (boundary in block coordinates, inverted, on; null without one), polyline. Its reference: model_reference {\"command\": \"drafting_clip_xref\"}.",
  "examples": [
    {
      "boundary": [
        [
          0,
          0
        ],
        [
          40,
          30
        ]
      ],
      "cmd": "drafting_clip_xref",
      "drawing": "D1",
      "reference": "2A0"
    },
    {
      "cmd": "drafting_clip_xref",
      "drawing": "D1",
      "on": false,
      "reference": "2A0"
    }
  ],
  "properties": {
    "boundary": {
      "description": "A new boundary in the space's coordinates: two corners of a rectangle, or three or more points of a polygon",
      "items": {
        "items": {
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "minItems": 2,
      "type": "array"
    },
    "cmd": {
      "const": "drafting_clip_xref"
    },
    "delete": {
      "description": "Take the boundary out",
      "type": "boolean"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "generate_polyline": {
      "description": "Draw the boundary as a closed polyline",
      "type": "boolean"
    },
    "invert": {
      "description": "Keep what lies outside the boundary; without a boundary, the reference's own boundary inverted (true) or not",
      "type": "boolean"
    },
    "on": {
      "description": "Clipping on or off, the boundary kept",
      "type": "boolean"
    },
    "reference": {
      "description": "The block reference or external reference, by its handle",
      "type": "string"
    },
    "sheet": {
      "description": "A sheet (from 0): the reference is in its paper space; left out, in the model space",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "reference"
  ],
  "title": "drafting_clip_xref",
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

#### `drafting_clip_xref`

```json
{"cmd": "drafting_clip_xref", "drawing": "D1", "reference": "2A0", "boundary": [[0, 0], [40, 30]]}
{"cmd": "drafting_clip_xref", "drawing": "D1", "reference": "2A0", "boundary": [[0, 0], [50, 0], [25, 30]], "invert": true}
{"cmd": "drafting_clip_xref", "drawing": "D1", "reference": "2A0", "on": false}
{"cmd": "drafting_clip_xref", "drawing": "D1", "reference": "2A0", "delete": true}
```

`reference`: a block reference or an external reference by its handle,
in the model space or a sheet's paper space (`sheet`). `boundary`, in
the space's coordinates: two points are a rectangle's corners, three or
more a polygon; it replaces an old boundary; `invert` keeps what lies
outside it. Without a boundary: `on` turns clipping on or off, `invert`
inverts the reference's own boundary, `delete` takes it out,
`generate_polyline` draws it as a closed polyline on the current layer
(its handle is `polyline`). Refused in words: a boundary enclosing
nothing or whose sides cross (`The clip boundary's sides cross each
other.`), a reference without a boundary for `on`, `invert` and
`generate_polyline` (`The reference has no clip boundary.`), an entity
that is no block reference. One undo step. Result: `drawing`,
`reference`, `clip` (`boundary` in the block's coordinates, `inverted`,
`on`, the kept `front` and `back`; null without one), `polyline`.
