{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "build_panel_joint",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/build_panel_joint.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/build_panel_joint.json)

Panel joints

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/build_panel_joint.json)

## Native command JSON Schema

Joins a BUILD panel's edge that lies on another BUILD part's face: the other part loses a dado, a rabbet or a groove (kept in its cuts), and the panel's width or height grows by the depth so that the part in the joint is part of its size (a tongue: the panel also loses the shoulders beside it); the panel's other edges stay where they are. One undo step. Result: kind, panel, into, parameter, size (the new value), depth, cut (kind, size, depth), shoulders, features. Refusals in words (an edge that does not meet the other part, a fixed size, a joint through the other part, a tongue as thick as the panel). model\_reference \{"section": "Panel joints"\}. Its reference: model\_reference \{"command": "build\_panel\_joint"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "build_panel_joint" ` | Yes |  |  |
| ` depth ` | ` number \| string ` | Yes | How far the joint goes into the other part, greater than 0: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` into ` | ` string ` | Yes | The part it goes into (uid or name) |  |
| ` kind ` | ` string ` | Yes | dado: the whole edge in a housing; rabbet: the same at the other part's edge, open there; tongue\_and\_groove: a tongue along the edge in a groove | enum: ` ["dado", "rabbet", "tongue_and_groove"] ` |
| ` panel ` | ` string ` | Yes | The panel whose edge goes into the joint (uid or name) |  |
| ` clearance ` | ` number \| string ` | No | The gap on each side of what goes into the cut (default 0.1 mm): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` offset_thickness ` | ` number \| string ` | No | tongue\_and\_groove: the tongue's middle from the panel's middle, across it (default 0): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` thickness ` | ` number \| string ` | No | tongue\_and\_groove: the tongue's thickness, less than the panel's: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "build_panel_joint",
    "depth": 6,
    "into": "C3",
    "kind": "dado",
    "panel": "C4"
  },
  {
    "cmd": "build_panel_joint",
    "depth": 8,
    "into": "C3",
    "kind": "tongue_and_groove",
    "panel": "C5",
    "thickness": 6
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Joins a BUILD panel's edge that lies on another BUILD part's face: the other part loses a dado, a rabbet or a groove (kept in its cuts), and the panel's width or height grows by the depth so that the part in the joint is part of its size (a tongue: the panel also loses the shoulders beside it); the panel's other edges stay where they are. One undo step. Result: kind, panel, into, parameter, size (the new value), depth, cut (kind, size, depth), shoulders, features. Refusals in words (an edge that does not meet the other part, a fixed size, a joint through the other part, a tongue as thick as the panel). model_reference {\"section\": \"Panel joints\"}. Its reference: model_reference {\"command\": \"build_panel_joint\"}.",
  "examples": [
    {
      "cmd": "build_panel_joint",
      "depth": 6,
      "into": "C3",
      "kind": "dado",
      "panel": "C4"
    },
    {
      "cmd": "build_panel_joint",
      "depth": 8,
      "into": "C3",
      "kind": "tongue_and_groove",
      "panel": "C5",
      "thickness": 6
    }
  ],
  "properties": {
    "clearance": {
      "description": "The gap on each side of what goes into the cut (default 0.1 mm): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "cmd": {
      "const": "build_panel_joint"
    },
    "depth": {
      "description": "How far the joint goes into the other part, greater than 0: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "into": {
      "description": "The part it goes into (uid or name)",
      "type": "string"
    },
    "kind": {
      "description": "dado: the whole edge in a housing; rabbet: the same at the other part's edge, open there; tongue_and_groove: a tongue along the edge in a groove",
      "enum": [
        "dado",
        "rabbet",
        "tongue_and_groove"
      ],
      "type": "string"
    },
    "offset_thickness": {
      "description": "tongue_and_groove: the tongue's middle from the panel's middle, across it (default 0): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "panel": {
      "description": "The panel whose edge goes into the joint (uid or name)",
      "type": "string"
    },
    "thickness": {
      "description": "tongue_and_groove: the tongue's thickness, less than the panel's: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "required": [
    "cmd",
    "panel",
    "into",
    "kind",
    "depth"
  ],
  "title": "build_panel_joint",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Panel joints

| Command | Fields | Result |
| --- | --- | --- |
| `build_panel_joint` | `panel` (the panel whose edge goes into the joint: a BUILD panel, uid or name), `into` (the part it goes into: any BUILD part made from a library part), `kind` (`dado`, `rabbet` or `tongue_and_groove`), `depth` (mm, greater than 0), `thickness` (a tongue's, needed for and only for `tongue_and_groove`), `offset_thickness` (the tongue's middle from the panel's middle, across it; default 0), `clearance` (per side, default 0.1 mm) | `kind`, `panel`, `into`, `parameter` (the panel's size that grew: its width or height parameter), `size` (its new value), `depth`, `cut` (`{kind, size, depth}`: the other part's cut, `size` along the edge, across the panel and into the part), `shoulders` (a tongue's cuts in the panel, likewise), `features` (the two derived parts changed); undo step `Wood Joint Dado` (`Rabbet`, `Tongue and Groove`) |

## Panel joints

```json
{"cmd": "build_panel_joint", "panel": "C4", "into": "C3", "kind": "dado", "depth": 6}
{"cmd": "build_panel_joint", "panel": "C5", "into": "C3", "kind": "tongue_and_groove", "depth": 8,
 "thickness": 6, "clearance": 0.2}
```

## Panel joints' volumes on the geometry kernel

Step 2's test of `build_panel_joint` (section *Panel joints*):
`cli.build_panel_joint` (`tools/cli/tests/build_panel_joint.json`,
opened on `tools/cli/tests/build_panels.mitcad`, a synthetic 48 x 148
board and plywood sheet) places three joists, a sheet on their tops and
a sheet on the middle one's side, and checks the design's total volume
exactly after a dado (the standing sheet 6 mm higher, the lying one's
dado 18.2 x 6.1 x 2000), its undo, and a tongue and groove (the standing
sheet 8 mm higher less the shoulders, the groove 6.4 x 8.2 x 2000); a
rabbet away from the lying sheet's edge is refused. A rabbet that is made:
`core/model-tests/build-timber/src/panel_joint_tests.rs`
(`a_panel_flush_with_the_other_sheets_edge_goes_into_a_rabbet`): a sheet
laid on two joists' tops only (`faces`), so that its edge is flush with
the outer face of a sheet standing on a third joist's side; the standing
sheet grows by the depth and the lying sheet's rabbet runs on open past
its edge.
