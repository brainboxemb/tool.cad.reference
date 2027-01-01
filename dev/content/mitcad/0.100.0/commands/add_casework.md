{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "add_casework",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/add_casework.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/add_casework.json)

Casework

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/add_casework.json)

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
| ` door_gap ` | ` number \| string ` | No | cabinet with doors or drawers: the gap round each door or drawer front (default 2 mm): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` doors ` | ` integer ` | No | cabinet: 0 (default), 1 or 2 doors over the front | minimum: ` 0 ` |
| ` drawers ` | ` integer ` | No | cabinet: drawers stacked in the opening instead of shelves and doors (default 0, at most 20): each a drawer box between the sides less slide\_clearance on each side, with a face over the front | minimum: ` 0 ` |
| ` front_overlay ` | ` number \| string ` | No | drawer: how far the front reaches past the box on each side, at the top and the bottom (default 10 mm): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` front_thickness ` | ` number \| string ` | No | drawer: the front's thickness (default the panels' thickness): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` hinges ` | ` object ` | No | cabinet with doors: a library's hinge placed by its first mount frame on each door's back (insert\_component's library: id, url, rev, component, config), two to four per door by its height |  |
| ` joint_depth ` | ` number \| string ` | No | The dados', rabbets' and grooves' depth (default a third of the thickness): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` lid ` | ` string ` | No | box: none (default), lift\_off or hinged (a panel on top), sliding (in grooves of the sides and the back, sliding out over the lower front) | enum: ` ["none", "lift_off", "hinged", "sliding"] ` |
| ` lid_offset ` | ` number \| string ` | No | box with a sliding lid: its groove's distance below the top edge (default half the thickness): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` lid_thickness ` | ` number \| string ` | No | box with a lid: its thickness (default 6 mm sliding, else the panels' thickness): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` material ` | ` string ` | No | Every panel's material, as set\_body\_material takes it (wood\_birch, plywood\_birch, mdf\_raw, ...) |  |
| ` name ` | ` string ` | No | Its component's name (default Cabinet, Box or Drawer, made free) |  |
| ` shelf_joint ` | ` string ` | No | cabinet: dado (fixed shelves, each end in a dado; default) or pins (loose shelves on pins in System 32 rows of 5 mm holes in the sides) | enum: ` ["dado", "pins"] ` |
| ` shelves ` | ` integer ` | No | cabinet: how many shelves, spaced evenly between the bottom and the top (default 2, at most 50) | minimum: ` 0 ` |
| ` slide_clearance ` | ` number \| string ` | No | drawer, or cabinet with drawers: the room for a slide on each side (default 12.7 mm); a drawer's slides' outer faces are construction planes: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` slides ` | ` object ` | No | drawer, or cabinet with drawers: a library's drawer slide placed by its first mount frame on each side of each drawer, at the front and halfway up the drawer (insert\_component's library) |  |
| ` thickness ` | ` number \| string ` | No | The panels' (default 18 mm a cabinet's, 10 mm a box's, 12 mm a drawer's): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |


### Structure: ` hinges `

- ` component ` — ` string ` (required in this object)
- ` config ` — ` string `
- ` id ` — ` string ` (required in this object)
- ` rev ` — ` string `
- ` url ` — ` string `

### Structure: ` slides `

- ` component ` — ` string ` (required in this object)
- ` config ` — ` string `
- ` id ` — ` string ` (required in this object)
- ` rev ` — ` string `
- ` url ` — ` string `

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
      "description": "cabinet with doors or drawers: the gap round each door or drawer front (default 2 mm): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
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
    "drawers": {
      "description": "cabinet: drawers stacked in the opening instead of shelves and doors (default 0, at most 20): each a drawer box between the sides less slide_clearance on each side, with a face over the front",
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
    "hinges": {
      "description": "cabinet with doors: a library's hinge placed by its first mount frame on each door's back (insert_component's library: id, url, rev, component, config), two to four per door by its height",
      "properties": {
        "component": {
          "type": "string"
        },
        "config": {
          "type": "string"
        },
        "id": {
          "type": "string"
        },
        "rev": {
          "type": "string"
        },
        "url": {
          "type": "string"
        }
      },
      "required": [
        "id",
        "component"
      ],
      "type": "object"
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
      "description": "drawer, or cabinet with drawers: the room for a slide on each side (default 12.7 mm); a drawer's slides' outer faces are construction planes: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "slides": {
      "description": "drawer, or cabinet with drawers: a library's drawer slide placed by its first mount frame on each side of each drawer, at the front and halfway up the drawer (insert_component's library)",
      "properties": {
        "component": {
          "type": "string"
        },
        "config": {
          "type": "string"
        },
        "id": {
          "type": "string"
        },
        "rev": {
          "type": "string"
        },
        "url": {
          "type": "string"
        }
      },
      "required": [
        "id",
        "component"
      ],
      "type": "object"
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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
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

## Ground first component

Preferences › Design › Ground first component (off by default) grounds the first component of a design, so that it is not
dragged away from the design origin by mistake. Two places use it:

- **Not the Build tab's commands** (`build_place` and the other `build_…`
  commands, `add_casework`, `add_gear_drive`): they ground what they place
  by their own rule, the flag on or off
  (`Document::with_own_grounding`). The first part placed without
  `at.geometry` is grounded; one on a plane, a point or a face is held by
  its joint and follows it; a timber frame, a casework and a gear drive
  are not grounded.

### BUILD: profile assemblies > Classes

- `build_remove`, `build_upgrade`, `build_end_cap`, `build_trim`,
  `build_panel_joint`, `add_casework`, `set_body_grain` and the queries are
  class `model`.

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

### Casework > A cabinet's drawers

`add_casework`'s cabinet takes `drawers` (0 by default, at most 20),
drawers stacked in its opening instead of shelves and doors:

```json
{"cmd": "add_casework", "type": "cabinet", "width": 600, "depth": 500, "height": 720, "drawers": 2}
```

- **The boxes.** Each drawer is a Drawer's box (its two sides, front,
  back and bottom, 12 mm, the corners in box joints, the bottom in a
  groove 6 mm thick and half the thickness above the bottom edge) with
  parameters of its own, `<base>_Drawer<i>_Width` and so on, which follow
  the cabinet's: as wide as between the sides less `slide_clearance`
  (default 12.7 mm, a parameter `<base>_SlideClearance`) on each side,
  10 mm shallower than the inside in front of the back, and 10 mm lower
  than its share of the height between the bottom and the top, 5 mm
  above that share's bottom; drawer 1 lowest. The bodies are named
  `Drawer 1 Left Side`, `Drawer 1 Bottom` and so on.

- **The faces.** A front over the cabinet's face for each drawer (`Drawer
  1 Face`), as thick as the drawer's panels, in front of y = 0, `door_gap`
  (default 2 mm) round each as round doors: the width less two gaps, the
  height less one gap more than drawers, shared.

- **Parametric.** Changing the cabinet's size or the slide room sizes and
  moves every drawer and its joints again. The drawers' own parameters
  are not listed under the result's `parameters` (they follow the
  cabinet's).

- **Refused, in words:** drawers with doors ("a cabinet has doors or
  drawers in front, not both") or shelves ("a cabinet's drawers fill it:
  it has no shelves"), `slide_clearance` without drawers, more than 20
  drawers, a negative gap or slide room, and drawers too low or narrow
  for their boxes (a Drawer's own checks: "the drawer is too low for its
  bottom").

### Casework > Hinges and drawer slides

`add_casework` takes `hinges` and `slides`, each a library part as
`insert_component`'s `library` (`{id, url, rev, component, config}`,
[Library parts](linked-designs.md#library-parts)):

| Field | Type | Where the parts go |
| --- | --- | --- |
| `hinges` | a cabinet with `doors` | each door's back (y = 0), the cup's centre 22.5 mm in from its hinged edge (a single door and the left one on the left, the right one on the right), the first and the last hinge 100 mm from its bottom and top, the others evenly between; two hinges up to 900 mm of door, three up to 1500 mm, four above (counted from the door's height when the casework is made) |
| `slides` | a cabinet with `drawers`, a drawer | a pair for each drawer at its front (y = 0) and halfway up its box: a cabinet's on its sides' inside faces, a drawer's on its slides' planes (`slide_clearance` out from its sides) |
