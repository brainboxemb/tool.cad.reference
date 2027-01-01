{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "nest_wing_production",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/nest_wing_production.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/nest_wing_production.json)

Wing parts

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/nest_wing_production.json)

## Native command JSON Schema

Nests the flat parts of a Wing Structure on sheets, one nest for each material, thickness and grain, named by them; the grain runs along the sheet's width. Run again after an edit it nests the same nests again and deletes those of groups that are gone. Result: nests (each as nest\_parts gives it, with name and marks) and removed (names). Its reference: model\_reference \{"command": "nest\_wing\_production"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "nest_wing_production" ` | Yes |  |  |
| ` height ` | ` number \| string ` | Yes | The sheets' height, mm or an expression |  |
| ` uid ` | ` string ` | Yes | The Wing Structure, by uid (F2) |  |
| ` width ` | ` number \| string ` | Yes | The sheets' width, along the grain, mm or an expression |  |
| ` edge ` | ` number \| string ` | No | Between a part and the sheet's edge; 10 mm when left out |  |
| ` spacing ` | ` number \| string ` | No | Between parts; 6 mm when left out |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "nest_wing_production",
    "height": 300,
    "uid": "F2",
    "width": 1000
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Nests the flat parts of a Wing Structure on sheets, one nest for each material, thickness and grain, named by them; the grain runs along the sheet's width. Run again after an edit it nests the same nests again and deletes those of groups that are gone. Result: nests (each as nest_parts gives it, with name and marks) and removed (names). Its reference: model_reference {\"command\": \"nest_wing_production\"}.",
  "examples": [
    {
      "cmd": "nest_wing_production",
      "height": 300,
      "uid": "F2",
      "width": 1000
    }
  ],
  "properties": {
    "cmd": {
      "const": "nest_wing_production"
    },
    "edge": {
      "description": "Between a part and the sheet's edge; 10 mm when left out",
      "type": [
        "number",
        "string"
      ]
    },
    "height": {
      "description": "The sheets' height, mm or an expression",
      "type": [
        "number",
        "string"
      ]
    },
    "spacing": {
      "description": "Between parts; 6 mm when left out",
      "type": [
        "number",
        "string"
      ]
    },
    "uid": {
      "description": "The Wing Structure, by uid (F2)",
      "type": "string"
    },
    "width": {
      "description": "The sheets' width, along the grain, mm or an expression",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "required": [
    "cmd",
    "uid",
    "width",
    "height"
  ],
  "title": "nest_wing_production",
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

## Wing parts

| Query | Fields | Answer |
|---|---|---|
| `wing_production` | `uid`, a computed Wing Structure | `structure` (its name), `parts`, `groups`, `stock`, `totals` and `left_out`, below. Nothing changes in the design |

```json
{"query": "wing_production", "uid": "F2"}
```

It lists the bodies the structure has now, so an edit leaves no part of before:

- `parts`: `mark`, `name`, `body`, `kind` (`rib`, `spar`, `joined`, `edge`,
  `skin`, `joint`, `control`, `hinge`), `side` (`left`, `right`, seen from the
  seat, or `both`), `panel`, `quantity` (how often the design places it),
  `material` and `material_name` (null without one), `form`, `size` (`12 x 1
  mm`), `thickness`, `length`, `end_angles` (radians), `grain`, `volume`,
  `mass` (kg; null without a material), `output` (`dxf`: cut from its outline,
  or `3d`) and `reason`, why it has no outline;
- `groups`: the flat parts by `material`, `thickness` and `grain`, with
  `material_name`, `marks` and `quantity`;
- `stock`: bars, rods, tubes and blocks by `material`, `form` and `size`, with
  `marks`, `lengths` and `total_length`;
- `totals`: `parts`, `volume`, `mass` and `without_material`, the marks of the
  parts whose mass is not counted;
- `left_out`: the wing that is only the shape, and bodies that a later feature
  used up.

The **mark** is made of the rib's or the part's key and its side, `R1-P1.3-L`,
so it stays with its part when others come and go, and two ribs of one size
have two.

```json
{"cmd": "export_wing_production", "uid": "F2", "directory": "wing"}
```

`export_wing_production` writes into a folder that is there: a DXF in
millimeters of each flat part, with its openings and its mark as a text on the
layer `LABEL`; a STEP file of each other part; and `<structure> Parts.csv`, the
list with every part's file. `marks` takes only some of them. A file that is
there is written over only with `"replace": true`. The answer has `files`
(`name`, `kind`, `mark`, `body`), `stale` (files that the folder's earlier list
names and the wing no longer has; they are not deleted) and `warnings`.

```json
{"cmd": "nest_wing_production", "uid": "F2", "width": 1000, "height": 300}
```

`nest_wing_production` nests the flat parts on sheets of `width` along the
grain and `height`, a [nest](manufacturing.md) for each group, with
`spacing` and `edge` as `nest_parts` has them. Called again after an edit it
nests the same nests again and deletes those of groups that are gone. The
answer: `nests`, each as `nest_parts` gives it with `name` and `marks`, and
`removed`. One undo step.
