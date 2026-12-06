{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "add_casework",
  "type": "reference",
  "url": "/mitcad/0.82.0/commands/add_casework.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.82.0/commands/add_casework.json)

Casework

[Schema-only JSON](../../../../mitcad/0.82.0/schemas/add_casework.json)

## Native command JSON Schema

Makes a cabinet, a box or a drawer of wooden panels in one undo step (Casework Cabinet, Box or Drawer): each panel a Box feature and a body named after the part (Left Side, Shelf 1, Back, Lid, Drawer Front, ...), joined by wood\_joint features (dados, rabbets, box joints, dovetails) that grow each panel into the other part and cut the other part. Its sizes are parameters of its own in a parameter group (Cabinet1\_Width, Cabinet1\_Thickness, ...), which the panels and joints use: set\_parameter of one updates every panel and joint. The width runs along x, the depth along y (the front at y = 0), the height along z from z = 0. Nothing stays when it is refused (in words: a size too small for the panels, a field the type does not use). Result: type, component, occurrence, name, group, parameters (field: parameter name), panels \[\{name, feature, body\}\], joints \[\{feature, kind, panel, into\}\], pins (a cabinet's shelf-pin pattern), slides (a drawer's slide planes), features. model\_reference \{"section": "Casework"\}. Its reference: model\_reference \{"command": "add\_casework"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "add_casework" ` | Yes |  |  |
| ` depth ` | ` number \| string ` | Yes | Outside, along y, front to back: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` height ` | ` number \| string ` | Yes | Outside, along z: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` type ` | ` string ` | Yes | cabinet: sides, top, bottom, shelves, a back and doors; box: four sides on a bottom, with a lid; drawer: a box without a lid, with a front over it and room for its slides | enum: ` ["cabinet", "box", "drawer"] ` |
| ` width ` | ` number \| string ` | Yes | Outside, along x: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` back ` | ` string ` | No | cabinet: a back between the sides in rabbets (default) or none | enum: ` ["rabbet", "none"] ` |
| ` back_thickness ` | ` number \| string ` | No | cabinet: the back's thickness (default 6 mm): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` bottom ` | ` string ` | No | box or drawer: the bottom in a groove round the inside (default) or in a rabbet round the bottom edge | enum: ` ["groove", "rabbet"] ` |
| ` bottom_offset ` | ` number \| string ` | No | box or drawer with the bottom in a groove: the groove's distance above the bottom edge (default half the thickness): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` bottom_thickness ` | ` number \| string ` | No | box or drawer: the bottom's thickness (default 6 mm): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` component ` | ` boolean ` | No | In a component of its own; false: in the active component | default: ` true ` |
| ` corner ` | ` string ` | No | box or drawer: how the front and the back meet the sides (default box\_joint) | enum: ` ["box_joint", "dovetail_through", "dovetail_half_blind", "rabbet", "butt"] ` |
| ` door_gap ` | ` number \| string ` | No | cabinet with doors: the gap round each door (default 2 mm): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` doors ` | ` integer ` | No | cabinet: 0 (default), 1 or 2 doors over the front | minimum: ` 0 ` |
| ` front_overlay ` | ` number \| string ` | No | drawer: how far the front reaches past the box on each side, at the top and the bottom (default 10 mm): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` front_thickness ` | ` number \| string ` | No | drawer: the front's thickness (default the panels' thickness): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` joint_depth ` | ` number \| string ` | No | The dados', rabbets' and grooves' depth (default a third of the thickness): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` lid ` | ` string ` | No | box: none (default), lift\_off or hinged (a panel on top), sliding (in grooves of the sides and the back, sliding out over the lower front) | enum: ` ["none", "lift_off", "hinged", "sliding"] ` |
| ` lid_offset ` | ` number \| string ` | No | box with a sliding lid: its groove's distance below the top edge (default half the thickness): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` lid_thickness ` | ` number \| string ` | No | box with a lid: its thickness (default 6 mm sliding, else the panels' thickness): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` material ` | ` string ` | No | Every panel's material, as set\_body\_material takes it (wood\_birch, plywood\_birch, mdf\_raw, ...) |  |
| ` name ` | ` string ` | No | Its component's name (default Cabinet, Box or Drawer, made free) |  |
| ` shelf_joint ` | ` string ` | No | cabinet: dado (fixed shelves, each end in a dado; default) or pins (loose shelves on pins in System 32 rows of 5 mm holes in the sides) | enum: ` ["dado", "pins"] ` |
| ` shelves ` | ` integer ` | No | cabinet: how many shelves, spaced evenly between the bottom and the top (default 2, at most 50) | minimum: ` 0 ` |
| ` slide_clearance ` | ` number \| string ` | No | drawer: the room for a slide on each side (default 12.7 mm); the slides' outer faces are construction planes: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` thickness ` | ` number \| string ` | No | The panels' (default 18 mm a cabinet's, 10 mm a box's, 12 mm a drawer's): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "add_casework",
    "depth": 300,
    "height": 1200,
    "material": "plywood_birch",
    "shelves": 3,
    "type": "cabinet",
    "width": 800
  },
  {
    "cmd": "add_casework",
    "depth": 120,
    "height": 80,
    "lid": "sliding",
    "type": "box",
    "width": 200
  },
  {
    "cmd": "add_casework",
    "corner": "dovetail_half_blind",
    "depth": 450,
    "height": 150,
    "type": "drawer",
    "width": 400
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Makes a cabinet, a box or a drawer of wooden panels in one undo step (Casework Cabinet, Box or Drawer): each panel a Box feature and a body named after the part (Left Side, Shelf 1, Back, Lid, Drawer Front, ...), joined by wood_joint features (dados, rabbets, box joints, dovetails) that grow each panel into the other part and cut the other part. Its sizes are parameters of its own in a parameter group (Cabinet1_Width, Cabinet1_Thickness, ...), which the panels and joints use: set_parameter of one updates every panel and joint. The width runs along x, the depth along y (the front at y = 0), the height along z from z = 0. Nothing stays when it is refused (in words: a size too small for the panels, a field the type does not use). Result: type, component, occurrence, name, group, parameters (field: parameter name), panels [{name, feature, body}], joints [{feature, kind, panel, into}], pins (a cabinet's shelf-pin pattern), slides (a drawer's slide planes), features. model_reference {\"section\": \"Casework\"}. Its reference: model_reference {\"command\": \"add_casework\"}.",
  "examples": [
    {
      "cmd": "add_casework",
      "depth": 300,
      "height": 1200,
      "material": "plywood_birch",
      "shelves": 3,
      "type": "cabinet",
      "width": 800
    },
    {
      "cmd": "add_casework",
      "depth": 120,
      "height": 80,
      "lid": "sliding",
      "type": "box",
      "width": 200
    },
    {
      "cmd": "add_casework",
      "corner": "dovetail_half_blind",
      "depth": 450,
      "height": 150,
      "type": "drawer",
      "width": 400
    }
  ],
  "properties": {
    "back": {
      "description": "cabinet: a back between the sides in rabbets (default) or none",
      "enum": [
        "rabbet",
        "none"
      ],
      "type": "string"
    },
    "back_thickness": {
      "description": "cabinet: the back's thickness (default 6 mm): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "bottom": {
      "description": "box or drawer: the bottom in a groove round the inside (default) or in a rabbet round the bottom edge",
      "enum": [
        "groove",
        "rabbet"
      ],
      "type": "string"
    },
    "bottom_offset": {
      "description": "box or drawer with the bottom in a groove: the groove's distance above the bottom edge (default half the thickness): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "bottom_thickness": {
      "description": "box or drawer: the bottom's thickness (default 6 mm): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "cmd": {
      "const": "add_casework"
    },
    "component": {
      "default": true,
      "description": "In a component of its own; false: in the active component",
      "type": "boolean"
    },
    "corner": {
      "description": "box or drawer: how the front and the back meet the sides (default box_joint)",
      "enum": [
        "box_joint",
        "dovetail_through",
        "dovetail_half_blind",
        "rabbet",
        "butt"
      ],
      "type": "string"
    },
    "depth": {
      "description": "Outside, along y, front to back: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "door_gap": {
      "description": "cabinet with doors: the gap round each door (default 2 mm): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "doors": {
      "description": "cabinet: 0 (default), 1 or 2 doors over the front",
      "minimum": 0,
      "type": "integer"
    },
    "front_overlay": {
      "description": "drawer: how far the front reaches past the box on each side, at the top and the bottom (default 10 mm): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "front_thickness": {
      "description": "drawer: the front's thickness (default the panels' thickness): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "height": {
      "description": "Outside, along z: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "joint_depth": {
      "description": "The dados', rabbets' and grooves' depth (default a third of the thickness): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "lid": {
      "description": "box: none (default), lift_off or hinged (a panel on top), sliding (in grooves of the sides and the back, sliding out over the lower front)",
      "enum": [
        "none",
        "lift_off",
        "hinged",
        "sliding"
      ],
      "type": "string"
    },
    "lid_offset": {
      "description": "box with a sliding lid: its groove's distance below the top edge (default half the thickness): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "lid_thickness": {
      "description": "box with a lid: its thickness (default 6 mm sliding, else the panels' thickness): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "material": {
      "description": "Every panel's material, as set_body_material takes it (wood_birch, plywood_birch, mdf_raw, ...)",
      "type": "string"
    },
    "name": {
      "description": "Its component's name (default Cabinet, Box or Drawer, made free)",
      "type": "string"
    },
    "shelf_joint": {
      "description": "cabinet: dado (fixed shelves, each end in a dado; default) or pins (loose shelves on pins in System 32 rows of 5 mm holes in the sides)",
      "enum": [
        "dado",
        "pins"
      ],
      "type": "string"
    },
    "shelves": {
      "description": "cabinet: how many shelves, spaced evenly between the bottom and the top (default 2, at most 50)",
      "minimum": 0,
      "type": "integer"
    },
    "slide_clearance": {
      "description": "drawer: the room for a slide on each side (default 12.7 mm); the slides' outer faces are construction planes: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "thickness": {
      "description": "The panels' (default 18 mm a cabinet's, 10 mm a box's, 12 mm a drawer's): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "type": {
      "description": "cabinet: sides, top, bottom, shelves, a back and doors; box: four sides on a bottom, with a lid; drawer: a box without a lid, with a front over it and room for its slides",
      "enum": [
        "cabinet",
        "box",
        "drawer"
      ],
      "type": "string"
    },
    "width": {
      "description": "Outside, along x: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "required": [
    "cmd",
    "type",
    "width",
    "depth",
    "height"
  ],
  "title": "add_casework",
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

Casework

| Command | Fields | Result |
| --- | --- | --- |
| `add_casework` | `type` (`cabinet`, `box` or `drawer`), `width`, `depth`, `height` (outside; along x, y front to back, z), `thickness` (the panels'; default 18 mm a cabinet's, 10 mm a box's, 12 mm a drawer's), `joint_depth` (the dados', rabbets' and grooves'; default a third of the thickness), `name` (its component's; default `Cabinet`, `Box` or `Drawer`, made free with ` (2)`), `component` (default true: in a component of its own, placed in the active one; false: in the active component), `material` (every panel's, as `set_body_material` takes it: `plywood_birch`, `wood_oak`, `mdf_raw`, ...), and the type's fields below; each size a number in mm or an expression | `type`, `component`, `occurrence` (null without a component of its own), `name`, `group`, `parameters` (field: the parameter's name), `panels` (`[{name, feature, body}]`), `joints` (`[{feature, kind, panel, into}]`), `grooves` (`[{feature, name}]`), `pins` (a cabinet's shelf-pin pattern), `slides` (a drawer's slide planes), `features` (every feature made, in order); undo step `Casework Cabinet` (`Box`, `Drawer`) |

## Casework

```json
{"cmd": "add_casework", "type": "cabinet", "width": 800, "depth": 300, "height": 1200,
 "shelves": 3, "material": "plywood_birch"}
{"cmd": "add_casework", "type": "box", "width": 200, "depth": 120, "height": 80,
 "corner": "box_joint", "lid": "sliding"}
{"cmd": "add_casework", "type": "drawer", "width": 400, "depth": 450, "height": 150,
 "corner": "dovetail_half_blind"}
```

The panels lie with the width along x, the depth along y (the front at
y = 0, the back at y = depth) and the height along z from z = 0, each a
Box on the XY plane or on a hidden construction plane offset from it by
the panel's height above it. Its body is named after the part (`Left
Side`, `Shelf 2`, `Lid`; in the active component, a name taken there gets
` (2)`). A Wood Joint names the panel's end face by the Box's faces
(`side3` at its least x, `side1` at its most x).
