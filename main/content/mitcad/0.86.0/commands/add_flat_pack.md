{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "add_flat_pack",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/add_flat_pack.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/add_flat_pack.json)

Sheet process profiles \> Flat Pack

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/add_flat_pack.json)

## Native command JSON Schema

Turns a box body into the six finger-jointed plates of a laser-cut box (a flat\_pack feature) and lays them out on a new cut sheet, nested, in one undo step (mitcad#1939). Result: uid, bodies, drawing, warnings. Its reference: model\_reference \{"command": "add\_flat\_pack"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The box: a rectangular block along the component's axes (its uid, F2.b0) | pattern: ` "^F(0\|[1-9][0-9]*)\\.b(0\|[1-9][0-9]*)$" ` |
| ` cmd ` | ` "add_flat_pack" ` | Yes |  |  |
| ` thickness ` | ` number \| string ` | Yes | The sheet's thickness, mm (or an expression) |  |
| ` clearance ` | ` number \| string ` | No | Each finger's clearance in its slot on each side, mm; 0.1 when left out |  |
| ` finger_width ` | ` number \| string ` | No | The fingers' width, mm; 2.5 times the thickness when left out |  |
| ` height ` | ` number ` | No | The cut sheet's height, mm |  |
| ` inside ` | ` boolean ` | No | The box is the room inside the plates | default: ` false ` |
| ` kerf ` | ` number ` | No | The cut sheet's kerf, mm (0 to 10) |  |
| ` width ` | ` number ` | No | The cut sheet's width, mm |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "body": "F1.b0",
    "cmd": "add_flat_pack",
    "finger_width": 15,
    "height": 600,
    "thickness": 6,
    "width": 1000
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Turns a box body into the six finger-jointed plates of a laser-cut box (a flat_pack feature) and lays them out on a new cut sheet, nested, in one undo step (mitcad#1939). Result: uid, bodies, drawing, warnings. Its reference: model_reference {\"command\": \"add_flat_pack\"}.",
  "examples": [
    {
      "body": "F1.b0",
      "cmd": "add_flat_pack",
      "finger_width": 15,
      "height": 600,
      "thickness": 6,
      "width": 1000
    }
  ],
  "properties": {
    "body": {
      "description": "The box: a rectangular block along the component's axes (its uid, F2.b0)",
      "pattern": "^F(0|[1-9][0-9]*)\\.b(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "clearance": {
      "description": "Each finger's clearance in its slot on each side, mm; 0.1 when left out",
      "type": [
        "number",
        "string"
      ]
    },
    "cmd": {
      "const": "add_flat_pack"
    },
    "finger_width": {
      "description": "The fingers' width, mm; 2.5 times the thickness when left out",
      "type": [
        "number",
        "string"
      ]
    },
    "height": {
      "description": "The cut sheet's height, mm",
      "type": "number"
    },
    "inside": {
      "default": false,
      "description": "The box is the room inside the plates",
      "type": "boolean"
    },
    "kerf": {
      "description": "The cut sheet's kerf, mm (0 to 10)",
      "type": "number"
    },
    "thickness": {
      "description": "The sheet's thickness, mm (or an expression)",
      "type": [
        "number",
        "string"
      ]
    },
    "width": {
      "description": "The cut sheet's width, mm",
      "type": "number"
    }
  },
  "required": [
    "cmd",
    "body",
    "thickness"
  ],
  "title": "add_flat_pack",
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

### Flat Pack

```json
{"cmd":"add_flat_pack","body":"F1.b0","thickness":6,"finger_width":15,"width":1000,"height":600}
```

`add_flat_pack` turns a box solid into the six plates of a laser-cut
box: the `flat_pack` feature (`features/flat_pack.rs`) and a cut sheet with its
plates nested (`add_cut_sheet` with `nest`), one undo step "Flat Pack";
refused, it leaves nothing (mitcad#2527).
The answer has the feature's `uid`, its `bodies`, the cut sheet's
`drawing` and its `warnings`. `width`, `height` and `kerf` are the cut
sheet's.

```json
{"type":"flat_pack","body":"F1.b0","thickness":6,"finger_width":15,"clearance":0.1}
```

The body must be a rectangular block along the component's axes (its
volume that of its box; else refused: "Flat Pack takes a box: …"). Its box
is the outside of the flat pack, or with `inside` the room inside it. The
plates are the bottom, the top, the front (smallest y), the back, the left
(smallest x) and the right, the bodies `F<feature>.b0` to `.b5` in that
order, each drawn to the outside of its edges, with Finger Joint's plan at
every edge (a corner of three plates kept by the first in that order); the
block is removed. `finger_width` defaults to 2.5 times the thickness,
`clearance` to 0.1 mm. A side not longer than twice the thickness is
refused. OCCT: `cli.sheet_flat_pack`.
