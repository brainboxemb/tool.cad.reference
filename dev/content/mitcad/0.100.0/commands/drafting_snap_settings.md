{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_snap_settings",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_snap_settings.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_snap_settings.json)

2D drafting \> Snaps and tracking \> \`drafting\_snap\_settings\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_snap_settings.json)

## Native command JSON Schema

Sets a drawing's snaps (mitcad#4738) in one undo step: whether the running object snaps are on and which run, object snap tracking, polar tracking and its increment angle, ortho, and snapping to the grid with its spacing. They hold in the drawing's model space and its sheets' paper spaces, for clicks in the view and the drafting\_snap query. Fields left out keep theirs. Result: drawing, snaps. Its reference: model\_reference \{"command": "drafting\_snap\_settings"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_snap_settings" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` grid ` | ` array ` of (` number `) | No | The grid's spacing along x and y, in the space's unit | minItems: ` 2 `; maxItems: ` 2 ` |
| ` grid_snap ` | ` boolean ` | No | Snap to the grid where nothing else holds |  |
| ` object_snaps ` | ` boolean ` | No | The running object snaps are on |  |
| ` ortho ` | ` boolean ` | No | Ortho: points held to the axes through the base point |  |
| ` polar ` | ` boolean ` | No | Polar tracking from the base point |  |
| ` polar_angle ` | ` number ` | No | The polar increment angle, radians | exclusiveMinimum: ` 0 ` |
| ` running ` | ` array ` of (` string `) | No | The running object snaps |  |
| ` tracking ` | ` boolean ` | No | Object snap tracking: points acquired by resting on them send horizontal and vertical paths |  |


### Structure: ` grid `

- ` Array item ` — ` number `: exclusiveMinimum: ` 0 `

### Structure: ` running `

- ` Array item ` — ` string `: enum: ` ["endpoint", "midpoint", "center", "node", "quadrant", "intersection", "apparent_intersection", "extension", "insertion", "perpendicular", "tangent", "nearest", "parallel", "origin"] `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_snap_settings",
    "drawing": "D1",
    "polar_angle": 0.5235987755982988,
    "running": [
      "endpoint",
      "midpoint",
      "intersection"
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Sets a drawing's snaps (mitcad#4738) in one undo step: whether the running object snaps are on and which run, object snap tracking, polar tracking and its increment angle, ortho, and snapping to the grid with its spacing. They hold in the drawing's model space and its sheets' paper spaces, for clicks in the view and the drafting_snap query. Fields left out keep theirs. Result: drawing, snaps. Its reference: model_reference {\"command\": \"drafting_snap_settings\"}.",
  "examples": [
    {
      "cmd": "drafting_snap_settings",
      "drawing": "D1",
      "polar_angle": 0.5235987755982988,
      "running": [
        "endpoint",
        "midpoint",
        "intersection"
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_snap_settings"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "grid": {
      "description": "The grid's spacing along x and y, in the space's unit",
      "items": {
        "exclusiveMinimum": 0,
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "grid_snap": {
      "description": "Snap to the grid where nothing else holds",
      "type": "boolean"
    },
    "object_snaps": {
      "description": "The running object snaps are on",
      "type": "boolean"
    },
    "ortho": {
      "description": "Ortho: points held to the axes through the base point",
      "type": "boolean"
    },
    "polar": {
      "description": "Polar tracking from the base point",
      "type": "boolean"
    },
    "polar_angle": {
      "description": "The polar increment angle, radians",
      "exclusiveMinimum": 0,
      "type": "number"
    },
    "running": {
      "description": "The running object snaps",
      "items": {
        "enum": [
          "endpoint",
          "midpoint",
          "center",
          "node",
          "quadrant",
          "intersection",
          "apparent_intersection",
          "extension",
          "insertion",
          "perpendicular",
          "tangent",
          "nearest",
          "parallel",
          "origin"
        ],
        "type": "string"
      },
      "type": "array"
    },
    "tracking": {
      "description": "Object snap tracking: points acquired by resting on them send horizontal and vertical paths",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "drawing"
  ],
  "title": "drafting_snap_settings",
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

#### `drafting_snap_settings`

```json
{"cmd": "drafting_snap_settings", "drawing": "D1",
 "running": ["endpoint", "midpoint", "intersection"], "polar_angle": 0.5235987755982988}
```

- `drawing`: by id or name. Each field given replaces the drawing's:
  `object_snaps` (the running snaps on or off), `running` (the snap
  names above), `tracking`, `polar`, `polar_angle` (radians, above 0 and
  at most a turn), `ortho`, `grid_snap`, `grid` (`[x, y]`, above 0).
  Defaults: object snaps on with `endpoint`, `center`, `intersection`,
  `extension` and `origin`; a drawing saved with settings of its own
  keeps its running list; tracking and polar on at 90°; ortho and grid snap
  off; grid 10 by 10.
- The settings are the drawing's, saved with it (not written to DXF).
- One undo step, `Change the snaps of Drawing1`; refused, with nothing
  changed, for a polar angle or a grid spacing out of range.
- A drafting command running on the design's command line goes on after
  it, from the same step (the application's toggles F3, F8, F10 and F11
  are pressed during commands; owner's decisions of 14.12.2026); the
  command's one undo step then holds this one.
- Answer: `drawing`, `snaps` (all the settings). The `drawing` query
  gives them too, as `drafting_snaps` (the defaults for a drawing without
  drafting).
