{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "insert_component",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/insert_component.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/insert_component.json)

Components and occurrences \> Component commands and queries

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/insert_component.json)

## Native command JSON Schema

Inserts a library's component into the active component, linked (read only, default) or as an editable copy, with its options set by parameters and placed by transform or on a mount frame. One undo step, Insert \<name\>. The installed\_libraries query lists the libraries and components it can name. Result: component, occurrence, name, bodies, frames, joint and joint\_name (a mount placement's), mount; with parameters also moves and refused. The configure query with library reads its options before; after it, set\_component\_parameters changes them and configure with component reads them. Its reference: model\_reference \{"command": "insert\_component"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "insert_component" ` | Yes |  |  |
| ` base ` | ` string ` | No | The folder of a relative path (refused through MCP) |  |
| ` config ` | ` string ` | No | The configuration row of a linked design file (path) to start from (refused through MCP); a library's row is library.config |  |
| ` copy_into_project ` | ` boolean ` | No | A design file copied into the project first (refused through MCP) | default: ` false ` |
| ` library ` | ` object ` | No | The library's component: the library's id, its version and the component's id (as the library lists them), and a configuration row |  |
| ` link ` | ` boolean ` | No | Linked (read only, its bodies read again from the version recorded); false: a copy of its design with its history | default: ` true ` |
| ` mount ` | ` object ` | No | Placed by one of its mount frames instead of transform: \{"frame", "at": \{"occurrence", "geometry", "point", "toward"\}, "rotate", "offset", "flip"\}; model\_reference \{"section": "Mount frames"\}. The mount\_preview query with the same fields shows the placement first |  |
| ` name ` | ` string ` | No | The component's name; default its designation |  |
| ` parameters ` | ` object ` | No | Its options by name: a number (mm or rad), true or false for a boolean, a text option's text, or an expression of this design's parameters, so that the component follows them; \{\} still makes a component whose options can be set later |  |
| ` parts ` | ` object ` | No | Chosen parts of a linked design file (refused through MCP) |  |
| ` path ` | ` string ` | No | A design file instead of library (refused through MCP) |  |
| ` show_origins ` | ` boolean ` | No | The new component's origin and joint origins shown; left out: hidden for a library's component, shown for a design file's |  |
| ` transform ` | ` array ` of (` array ` of (` number `)) \| ` object ` | No | Where it is placed; default at the origin: 3 or 4 rows of 4 numbers (a rotation and a translation in mm), or \{"translation": \[x, y, z\] (mm, default 0), "rotation": \{"axis": \[x, y, z\], "angle": radians, right-handed\}\} (the rotation about an axis through the origin, applied first) |  |


### Structure: ` library `

- ` component ` — ` string ` (required in this object): The component's id in the library
- ` config ` — ` string `: The configuration row to start from; left out: the design's default row
- ` id ` — ` string ` (required in this object): The library's id
- ` rev ` — ` string `: A version: a tag or a commit; left out: the newest installed
- ` standard ` — ` string `: The standard the part is named by when its row names several
- ` url ` — ` string `: The library's address; left out: any installed library of that id

### Structure: ` transform `

- ` oneOf 1 ` — ` array ` of (` array ` of (` number `)): minItems: ` 3 `; maxItems: ` 4 `
    - ` Array item ` — ` array ` of (` number `): minItems: ` 4 `; maxItems: ` 4 `
        - ` Array item ` — ` number `
- ` oneOf 2 ` — ` object `
    - ` rotation ` — ` object `
        - ` angle ` — ` number ` (required in this object)
        - ` axis ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
            - ` Array item ` — ` number `
    - ` translation ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "insert_component",
    "library": {
      "component": "cable-box",
      "id": "example-boxes",
      "rev": "v1.0.0"
    },
    "parameters": {
      "Lid": true,
      "Width": "120 mm"
    }
  },
  {
    "cmd": "insert_component",
    "library": {
      "component": "cable-box",
      "config": "Small",
      "id": "example-boxes"
    },
    "link": false,
    "name": "Spare box",
    "transform": {
      "translation": [
        0,
        0,
        100
      ]
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Inserts a library's component into the active component, linked (read only, default) or as an editable copy, with its options set by parameters and placed by transform or on a mount frame. One undo step, Insert <name>. The installed_libraries query lists the libraries and components it can name. Result: component, occurrence, name, bodies, frames, joint and joint_name (a mount placement's), mount; with parameters also moves and refused. The configure query with library reads its options before; after it, set_component_parameters changes them and configure with component reads them. Its reference: model_reference {\"command\": \"insert_component\"}.",
  "examples": [
    {
      "cmd": "insert_component",
      "library": {
        "component": "cable-box",
        "id": "example-boxes",
        "rev": "v1.0.0"
      },
      "parameters": {
        "Lid": true,
        "Width": "120 mm"
      }
    },
    {
      "cmd": "insert_component",
      "library": {
        "component": "cable-box",
        "config": "Small",
        "id": "example-boxes"
      },
      "link": false,
      "name": "Spare box",
      "transform": {
        "translation": [
          0,
          0,
          100
        ]
      }
    }
  ],
  "properties": {
    "base": {
      "description": "The folder of a relative path (refused through MCP)",
      "type": "string"
    },
    "cmd": {
      "const": "insert_component"
    },
    "config": {
      "description": "The configuration row of a linked design file (path) to start from (refused through MCP); a library's row is library.config",
      "type": "string"
    },
    "copy_into_project": {
      "default": false,
      "description": "A design file copied into the project first (refused through MCP)",
      "type": "boolean"
    },
    "library": {
      "additionalProperties": false,
      "description": "The library's component: the library's id, its version and the component's id (as the library lists them), and a configuration row",
      "properties": {
        "component": {
          "description": "The component's id in the library",
          "type": "string"
        },
        "config": {
          "description": "The configuration row to start from; left out: the design's default row",
          "type": "string"
        },
        "id": {
          "description": "The library's id",
          "type": "string"
        },
        "rev": {
          "description": "A version: a tag or a commit; left out: the newest installed",
          "type": "string"
        },
        "standard": {
          "description": "The standard the part is named by when its row names several",
          "type": "string"
        },
        "url": {
          "description": "The library's address; left out: any installed library of that id",
          "type": "string"
        }
      },
      "required": [
        "id",
        "component"
      ],
      "type": "object"
    },
    "link": {
      "default": true,
      "description": "Linked (read only, its bodies read again from the version recorded); false: a copy of its design with its history",
      "type": "boolean"
    },
    "mount": {
      "description": "Placed by one of its mount frames instead of transform: {\"frame\", \"at\": {\"occurrence\", \"geometry\", \"point\", \"toward\"}, \"rotate\", \"offset\", \"flip\"}; model_reference {\"section\": \"Mount frames\"}. The mount_preview query with the same fields shows the placement first",
      "type": "object"
    },
    "name": {
      "description": "The component's name; default its designation",
      "type": "string"
    },
    "parameters": {
      "additionalProperties": {
        "type": [
          "number",
          "string",
          "boolean"
        ]
      },
      "description": "Its options by name: a number (mm or rad), true or false for a boolean, a text option's text, or an expression of this design's parameters, so that the component follows them; {} still makes a component whose options can be set later",
      "type": "object"
    },
    "parts": {
      "description": "Chosen parts of a linked design file (refused through MCP)",
      "type": "object"
    },
    "path": {
      "description": "A design file instead of library (refused through MCP)",
      "type": "string"
    },
    "show_origins": {
      "description": "The new component's origin and joint origins shown; left out: hidden for a library's component, shown for a design file's",
      "type": "boolean"
    },
    "transform": {
      "description": "Where it is placed; default at the origin: 3 or 4 rows of 4 numbers (a rotation and a translation in mm), or {\"translation\": [x, y, z] (mm, default 0), \"rotation\": {\"axis\": [x, y, z], \"angle\": radians, right-handed}} (the rotation about an axis through the origin, applied first)",
      "oneOf": [
        {
          "items": {
            "items": {
              "type": "number"
            },
            "maxItems": 4,
            "minItems": 4,
            "type": "array"
          },
          "maxItems": 4,
          "minItems": 3,
          "type": "array"
        },
        {
          "additionalProperties": false,
          "properties": {
            "rotation": {
              "additionalProperties": false,
              "properties": {
                "angle": {
                  "type": "number"
                },
                "axis": {
                  "items": {
                    "type": "number"
                  },
                  "maxItems": 3,
                  "minItems": 3,
                  "type": "array"
                }
              },
              "required": [
                "axis",
                "angle"
              ],
              "type": "object"
            },
            "translation": {
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            }
          },
          "type": "object"
        }
      ]
    }
  },
  "required": [
    "cmd"
  ],
  "title": "insert_component",
  "type": "object",
  "x-mitcad-restrictions": [
    "MCP runs it only with library, a component of a library installed in MitCad (read from this computer, never fetched); path, base, copy_into_project and parts read a design file and are refused, and a library that is not installed is refused: install it in MitCad first.",
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Components and occurrences > Component commands and queries

| Command | Fields | Result |
|---|---|---|
| `insert_component` | `path` or `library` ([Component libraries](commands-2.md#library-parts)), `link` (default true), `transform`, `name`, `base` (directory of relative paths), `mount` (placed by a mount frame instead of `transform`, [Mount frames](commands-2.md#mount-frames)), `parameters` (linked with options, [Options of inserted components](commands-2.md#options-of-inserted-components)), `config` (with `path`, linked: a row of the design's configuration table, alone or with `parameters`; an unknown row is refused with the rows; not with `library`, whose row is `library.config`), `copy_into_project` (default false: a linked file outside the project copied into it first, [Linked designs from outside the project](commands-2.md#linked-designs-from-outside-the-project-mitcad1719)) | `component`, `occurrence`, `name`, `bodies` (the new component's), `frames` (its mount frames: `name`, `kind`, `joint`, `pitch`, `cells`, `footprint`, `feature` (the joint origin), `occurrence`), `joint` and `joint_name` (a mount placement's, else null), `mount` (what the placement did, as `mount_preview` answers); with `parameters` also `moves` and `refused`; with `copy_into_project` also `copied` |

Options of inserted components

| Command | Fields | Result |
|---|---|---|
| `insert_component` | `parameters` ({option: expression or number}) beside `path` or `library`; with `path` also `config` (a row; alone it is `parameters: {}`) | as without, plus `moves` and `refused` |
| `insert_component` | (mitcad#2691) with options, as above | `reused` true: another occurrence of the component of the same source, version and values (bound values compared by expression; with `name`, only one of that name) |

Linked parts of a design

| Command | Fields | Result |
|---|---|---|
| `insert_component` | `parts` (`occurrences`: paths, `bodies`: uids) besides its other fields | as without, plus `parts` (below) |

#### Feature definitions > extrude > Assembly scope for Extrude Cut

**Inserted designs** (mitcad#1667). An automatic scope found its targets in
the design the cut was made in. `insert_component` with `"link": false` and
a library part inserted as a copy turn it into an explicit scope: the
context, then the other copied components (the inserted design's root among
them) that are placed once, not linked, made before the cut and not
excluded, at their paths in the new design; excluded bodies stay. The cut
then reaches nothing of the design it is inserted into, wherever the copy is
placed; the Affected components list shows the new design's components it
intersects unchecked, to be chosen. Paste New and other copies within one
design keep an automatic scope automatic. Before this, an inserted part's
cuts also cut every body of the new design they overlapped, and a design
saved so keeps automatic scopes: its parts that move through joints are left
alone by the rule above.

## Components and occurrences

- **External components.** `insert_component` places another design
  file in the active component: linked (default) as a read-only
  component whose bodies are a base feature holding the file's visible
  bodies as that design places them (its link: `path`, a digest of the
  text and the feature), or with `"link": false` as a copy of the file's
  design with its history (its root becomes the new component; its user
  parameters come along, renamed `name_1` when the name is taken). A
  whole design that has components keeps them, with its joints and
  grounding, read only ([A whole design linked with its
  components](#a-whole-design-linked-with-its-components-mitcad2209)).
  A design whose root holds nothing of its own and one component, as a
  new design does, comes in as that component, without the root's level,
  linked or a copy ([A design of one component inserted as that
  component](#a-design-of-one-component-inserted-as-that-component-mitcad2429)).
  Linked components cannot be activated or edited. `update_links` (with the
  design file's directory as `base` for relative paths) reads the linked
  files again and takes the bodies of those that changed; a missing file
  keeps the saved bodies. Callers run it when they open a design (no
  undo step; what changed is a load warning). Only files in the design's
  project are followed (mitcad#929; for a design in no project, its
  folder and the folders in it): a link whose path is absolute outside it,
  or whose `..` leads out of it, is not read at all, and its component
  keeps the saved bodies with the message "<component>: the file is
  outside the project, so the link is not followed and it keeps the
  bodies saved with the project; to follow it, move the file into the
  project, or make the folder that holds both a project (File ›
  New Project…), then Update Link" (mitcad#1719: in words, no path).
  Without `base` no link is followed ("…: the design is not saved yet, so
  the link is not followed…"). So that links stay followed,
  `insert_component` records a file in the project by its path relative
  to `base` (`../parts/plate.mitcad`, with `/`), whatever form `path`
  had; a file outside the project keeps `path` as given, and its link is
  not followed when the design opens again, unless `copy_into_project`
  copies it in first ([Linked designs from outside the
  project](commands-2.md#linked-designs-from-outside-the-project-mitcad1719)).
  Linked or a copy, the inserted bodies are made of the materials their
  source design gives them and show its appearances, and a linked one
  follows a change of them when it is read again ([Materials of inserted
  components](commands-2.md#materials-of-inserted-components-mitcad1921)).

## Saving a component as a design

- **Replace with a link** (`replace`): after the file is written, the
  component in this design becomes a linked component of it (as
  `insert_component` links one), in one undo step (`Replace Box with a
  Link to Box.mitcad`): its features and the components only it holds go,
  with the occurrences placed in it; a base feature where its first
  feature was holds the bodies it shows (the visible bodies of it and of
  the components inside it, where its first occurrence places them, in
  its coordinates, keeping their materials and appearances); the feature
  of another component that made it goes (a new-component operation) or
  takes its bodies out of the design (`remove_body`, for Create
  Components from Bodies), and so does a body transfer's source. Its
  occurrences, their placements, grounding and visibility stay. What
  refers to its bodies from outside (joints and their origins, links of
  other components' sketches and features, the picks of annotations,
  mitcad#1150; print plate items of its bodies, comment targets and the
  drawings' recorded view bodies and picks, mitcad#1318) follows: body
  ids become the
  base feature's, face, edge and vertex names its faces', and an
  occurrence path through it ends at its occurrence. The body link maps
  of features outside it (`object_links`, `body_links`, `tool_links`, a
  derive's and a construction feature's `links`) are re-keyed to the
  base feature's bodies where their link is seen in it, and their links'
  `source` and `target` through it end at its occurrence too
  (mitcad#1144). Refused while a feature of it is after the timeline
  marker, for a component a combine made, for one without bodies to
  show, while a component inside it is placed in it more than once (`Box
  cannot be replaced by a link while Pin is placed in it more than once`:
  the references to its body name no placement, so they could not follow
  the right base body), and while a construction plane, axis or point
  outside it is on its sketches or construction geometry or those of the
  components in it (`datum_links` seen in it: `Box cannot be replaced by a
  link while Plane4 is on Plane2 in it: …`), since a linked component
  keeps none; nothing is written then. The links of linked components
  inside it are read from `base` as well (mitcad#1150: a design never
  saved has no folder of its own). The link's path is relative
  to `base` when the file is in the design's project (or, for a design
  in no project, in its folder), so that it is followed when the design
  opens ([Components and occurrences](#components-and-occurrences)).

### Import and export > Design files of other formats as components

An `.ipt` part, an `.iam` assembly, an `.f3d`/`.f3z` design or a FreeCAD
document is imported with its history by the application's import
process into a design of its own (`import_ipt`, `import_f3d`,
`import_fcstd`, ...). Brought into the open design instead of opening as
a new one (the app's **Where to Import**, `app/COMMANDS.md`), that design
becomes a component through the commands that already exist, no command
of its own:

- `insert_component` with `"link": false` of the imported design written
  to a temporary file named after the imported file (`name`: the file's
  name without its extension): a copy with its history, its parameters,
  its bodies' materials and an assembly's components (an `.iam` file's
  structure as a subassembly); or, in a project with versions, with
  `"link": true` and `base` of the design written as a `.mitcad` file of
  its own next to the open design, linked so that several designs share
  it. A `transform` places it where a file was dropped.

## A whole design linked with its components

`insert_component` linked (the default) of a whole design that has
components (no `parts`, not a library part; with `parameters` or
`config` too, see Options below) keeps the design's structure, read only, so that its occurrence can be made
Flexible ([Flexible subassemblies](#flexible-subassemblies-mitcad1793))
and moves as a flexible copy does:

- **The linked component** holds the bodies of the design's root as its
  base feature (the link's `feature`; it may hold none, as the root of an
  assembly often has no bodies of its own: the base feature's
  `linked_tree` is then true), and the design's mount frames as before.

- **Each component of the design** becomes a component of its own, named
  as in the design (made unique), holding the component's own visible
  bodies as a base feature (`linked_tree`, in its own coordinates), with
  the materials and appearances the design gives them. Each occurrence of
  the design is placed where the design places it at its marker (in the
  linked component, or in another of these components), grounded,
  shown and see-through as there; a flexible one keeps its values.

- **The design's joints, as-built joints and rigid groups** come along as
  features of the components they belong to (a joint of the design's root
  is one of the linked component), named as in the design where the name
  is free. A joint's origins are fixed planes at the frames the design
  gives them (`{"origin", "normal", "x_axis"}` on the same occurrence
  path), its offset, angle, limits and position numbers: nothing of it
  depends on the design's history. Relationships that do not hold in the
  design and suppressed or rolled-back ones are left out.

- **Read only.** Every one of these components is refused as the linked
  component is ("Key is part of Slider, which is linked from
  slider.mitcad; it changes only with that file"): activating it, adding
  or editing its features, `drive_joint` of their joints,
  `set_occurrence_transform`, `set_occurrence_grounded`, deleting an
  occurrence in it, and making an occurrence in it flexible. A drag moves
  a part of it only inside a flexible occurrence of the linked component,
  for that occurrence alone; otherwise it is refused. Shown and
  see-through stay this design's own.

- **Flexible.** The linked component has components in it, so its
  occurrence can be made flexible (`set_occurrence_flexible`): the
  design's joints then move in the parent for it alone (`drive_joint` with
  `occurrence`, drags, Animate), and the parent's joints may join the
  design's parts (`"occurrence": "O1/O3"`).

- **Read again** (`update_link`, `update_links`, opening the design):
  everything is updated in place: the bodies, the occurrences'
  placements and grounding, the joints (whose uids stay, so that a
  flexible occurrence keeps its own values of them, within their new
  limits), and a component renamed in the design is renamed. New
  components, occurrences and joints come in. Those the design no longer
  has go, with the features that depend on them, but a part that a
  feature of this design uses (a joint of the parent on it) stays where
  it was with its saved bodies and the line "Key:1 is no longer in
  slider.mitcad; it stays where it was, as this design uses it". A
  flexible occurrence's own values of a joint gone are dropped with the
  line "Slider:1: its own value of Joint1 is dropped, as slider.mitcad no
  longer has the joint". The lines are `update_link`'s `messages` (load
  warnings for `update_links`).

- **At rest (mitcad#2695).** The design is read with its joints at
  rest: each free motion at its rest value, else at 0 within its limits
  (the lower limit when 0 is below it, the upper when above), the
  joint's drive (`position`) left out and the value written as `start`;
  an as-built joint is held at its rest value or that limit. The
  placements, frames and motion link values read are those of that pose,
  so that a drive or a drag saved in the file moves no link. A flexible
  occurrence's own values still place it. A mechanism of the design
  (relationships joined through the occurrences they join, other than
  grounded ones and those a rigid group joins to one, and through motion
  links) with a joint, as-built joint, constraint set or motion link that
  does not hold at rest but holds as the file has it keeps its joints'
  drives and drags as the file has them (mitcad#2902, GitHub
  mitcad/Mitcad#929): rest values that cannot hold together, such as a
  closed loop that cannot close with every free motion at rest, would
  otherwise leave those relationships out and the parts they place
  loose. The other mechanisms stay at rest. The read then has the line
  "Some joints of slider.mitcad do not hold together at their rest
  values, so they keep the positions the file was saved with; give them
  rest values at which they hold together to bring them in at rest"
  (`update_link`'s `messages`). A display envelope is made of the same
  pose.

- **Order (mitcad#2902).** Read again, the joints, rigid groups,
  constraint sets and motion links made for the design keep the order of
  the design's timeline: one the design added goes just after the one
  before it (before the features this design added after the link), and
  one that stands after the next one here (moved earlier in the design)
  goes just before that one, unless it would pass a feature it uses. A
  rigid group joins its members for the joints after it only, so a group
  the design added before its joints holds its members for them here
  too. (A group with its members' placements recorded also puts them
  back together where the joints before it moved them apart,
  mitcad#2946; the read keeps that record.)

- **Visibility by condition (mitcad#2695).** An occurrence the design
  shows by a condition (`visible_when`) takes the condition's
  visibility each time the design is read; the others keep the
  visibility this design gives them.

- **Options (mitcad#2695).** With `parameters` (values of the design's
  user parameters, expressions of **this** design's parameters or
  constants) or `config` (a row; alone it is `parameters: {}`) the design
  is kept as a source in `library_sources` (as a design linked with
  options without components is) and read configured: its row, the
  values, the cascade of its rules (constants move, `moves`), a closed
  table's row setting its other parameters, its bindings settled; then
  read as above. The link's `tree.options` records `source`, `config`
  (null: the default row), `parameters` (option → expression text, after
  the cascade's moves; a number given is written in the parameter's unit,
  `450 mm`), `values` (the values they had, numbers as mm or rad, texts as
  they are) and `error` (null, or why the design is not read in the
  values now). The first component of a file is named after it (`slide`);
  an insert of the same file (the same link path) in the same `config`
  and `parameters` texts places another occurrence of that component;
  other options make a new component named after the row (`slide (L450)`,
  made unique). A copy with options is refused as before. Chosen parts
  with options, and `set_link_parts` of a design linked with options, are
  read in the options since mitcad#3958
  ([Chosen parts in a preset](#chosen-parts-of-a-design-linked-in-a-preset-mitcad3958)).
  - `set_component_parameters` (`component`, `parameters` with null
    dropping a value, so that the row's holds, no error when there is
    none; `config`) configures the kept source again (a design linked
    without options yet reads its file and keeps it) and updates the tree
    in place as Update Link does: uids stay, so a flexible occurrence's
    own values stay within the new limits and joints of this design on
    its parts hold. One undo step, `Change Options of slide`; the answer
    as for a derived part, `part` being the linked component's base
    feature.
  - **Bound values.** An edit of this design's parameters that changes
    the values of a design linked with options reads it again in its
    options in that undo step. A value its rules or closed table do not
    allow (or one that cannot be evaluated) leaves the tree as it was and
    sets `error` (the rule in words, `refused`'s `text`); the edit itself
    goes through (decision 11). A later value that is allowed reads it
    again and clears the error.
  - **Read again** (Update Link, Update All Links, opening): a changed
    file becomes the kept source and is read in the options; when a
    bound value breaks its rules now the tree stays, the options take the
    new source with the `error`, and `messages` says so.
  - **Queries.** The `components` query gives the linked component of a
    tree `link_options`: `config`, `parameters`, `row` (the row its values
    match, null when none), `closed` (mitcad#2691: whether the source's
    rows are its only combinations; an open table's rows are presets) and
    `error`; null for a tree without options.
    `configure` with `component` (and an optional `config` to try),
    `library_parts`' and `parts_list`'s `options` give its options as a
    derived part's (`part` its base feature). `link_parts` gives a file's
    `rows` and `default_row`. `links` gives it `options` true.

- **The flat form stays.** A design without components, chosen parts
  ([Linked parts of a design](commands-2.md#linked-parts-of-a-design-mitcad2130)),
  designs without components linked with options, library parts (but
  those whose components are joined, [Joints inside a library
  design](#joints-inside-a-library-design-mitcad2911)) and every link
  saved before
  keep the design's bodies as one base feature, also when they are read
  again; chosen parts made whole again by `set_link_parts` with `null`
  stay flat too.

- **Choose Linked Parts** (mitcad#2252). `set_link_parts` prunes the linked
  tree at the selected occurrence paths or root bodies. It preserves the
  ids of retained parts and relationships. A relationship whose endpoints
  are left out is dropped and named in `messages`. A part used by a
  parent feature stays in place as on update. `parts: null` restores the
  whole tree. A link initially inserted with chosen parts stays flat.
  Retained placements of a source component can have different nested
  selections. Their definitions and relationships are then copied
  separately, and parent joints and constraints follow their new paths.
  A choice that would detach an existing parent relationship on one of
  those placements is refused; the message names the relationship.

- **Show as Envelope** (mitcad#2252). `set_link_envelope` presents one body
  for the selected occurrence, or for each occurrence of the component
  with `all: true`. Its component and the linked tree stay in the document
  to keep parent relationships and flexible joint values. Showing the
  occurrence in full removes the presentation override. The `components`
  query gives the detail size as `envelope` and the body id as
  `envelope_body` on the occurrence.

- **More read-only relationships.** Constraint sets are copied when each
  reference can be represented by a fixed point, axis or plane. Sets that
  require cylinders, spheres or circles are left out because the fixed
  references carry no radii or curve kinds. Motion links with numeric
  coupling sizes whose both joints come along are copied and follow the
  remapped joints (their uids kept on update, read only, removed when
  gone), so that they move with them, also in a flexible occurrence.
  Picked sizes
  and cam profiles depend on source topology and are left out. Machined
  occurrences are shown with their component's plain bodies.

## A design of one component inserted as that component

Every new design keeps its work in Component1 under the root, so an
inserted design used to arrive with a level of its own: the inserted
component, then Component1 inside it. `insert_component` (GitHub
mitcad/Mitcad#618) now places such a design's one component directly:

- **Which designs.** The design's root holds no feature of its own (no
  body, sketch, feature or construction geometry, none suppressed or
  rolled back either), no drawing of its own, and exactly one occurrence,
  of a component placed
  only there that is neither linked, a library part nor made by a
  feature. A new design with its work in Component1 is one. A design with
  root content or with two components or more keeps its root as before,
  and so do chosen parts (`parts`, [Linked parts of a
  design](commands-2.md#linked-parts-of-a-design-mitcad2130)) and a design linked with
  options.

- **What comes in.** One occurrence of a component named after the
  design (`name`, else the file's name), holding Component1's content: a
  copy (`"link": false`) has its features, parameters, the components
  placed in it and their joints; linked, its bodies are the linked
  component's base feature and the components placed in it come along
  inside it, with their joints and grounding, as [A whole design linked
  with its components](#a-whole-design-linked-with-its-components-mitcad2209)
  describes (the link is kept in that form, also when Component1 holds no
  components). Chosen parts of such a link keep their paths from the
  design's root (`Component1:1/Key:1`; choosing `Component1:1` chooses
  all of it) and prune what is below Component1; its envelopes are made
  in Component1's coordinates. The component takes Component1's policy; a copy also takes its
  material and properties, as a copied component does.

- **Where.** The occurrence's placement is the insert's (`transform`)
  composed with Component1's placement in the design: a part the design's
  root places at (0, 0, 10) inserted at (5, 0, 0) is at (5, 0, 10), where
  it was in the design. A mount placement (`mount`) uses the design's
  mount frames in Component1's coordinates.

- **References.** Joints, parameters and references into the inserted
  design go as they went into Component1 before, without the wrapper
  level: a joint of the parent on a part inside it names
  `"part:1/Key:1"`, not `"part:1/Component1:1/Key:1"`. The link records
  what it stands for in its `tree`'s `top` (`component` and `occurrence`,
  the design's uids, and `placement`, Component1's placement there).

- **Read again** (`update_link`, `update_links`, opening the design, Edit
  in Place taken back): while the design keeps that shape it is read as
  its one component again; a new placement of the component in the design
  moves the occurrences of the linked component with it, moves made here
  kept. Once the design has root content or a second component, its whole
  structure comes in: the linked component stands for the design's root
  again (its occurrences move by the inverse of Component1's old
  placement, so nothing moves in the view), Component1 and the other
  components come in inside it, and the references to its parts follow
  them (mitcad#2441, below). The update's messages say `part changed its
  structure: part.mitcad now holds more than its one component, so it
  comes in with its root and components as the file has them; the
  references to its parts follow them`; when some could not follow, the
  line ends `the references to its parts follow them except these, which
  may need to be picked again: …`, naming each with why. A link that came
  in with its root stays so when the design later has one component
  again.

- **The references follow** (mitcad#2441). Component1 gets a component
  of its own inside the linked one, placed where the design places it;
  the base feature of its bodies and the joints made for its own go into
  it as they are (their uids, bodies and face names stay), and the linked
  component gets a new base feature for the root's bodies. Every path of
  this design through an occurrence of the linked component then takes
  Component1's occurrence after it, so that it names the same part and
  the same geometry:
  - a path to a part placed in Component1: `"part:1/Key:1"` becomes
    `"part:1/Component1:1/Key:1"`, as Reparent Occurrence rewrites a path
    through a moved occurrence (`plan_reparent`): joints, joint origins,
    as-built joints, constraint rows, bound lengths and edge frames;
    sketch planes and projections, links of modelling features (extrude,
    revolve, sweep, split, combine, derive, body transfer, construction
    geometry, seats, Flex), cut scopes, Envelopes; section and draft
    analyses, Isolate, contact sets, annotations, drawings' views and
    picks, print plate items, comments, selection set members, point
    clouds and explode views; and, as nothing leaves its component here
    (mitcad#2466), also what Reparent Occurrence itself refuses: Pattern
    at Points' sources, target and anchor points and context, with the
    occurrences it made (they keep their uids, so the same copies stay at
    the same points), the points and axes a Move, a Move of occurrences or
    a Move Face picked in occurrences, and motion links' picked geometry;
  - a path that ends at the linked occurrence and names the geometry of
    its own bodies (Component1's): `"part:1"` becomes
    `"part:1/Component1:1"`, as Move History into Component makes such
    references follow (sketch planes and projections, modelling features'
    links, joint origins, Isolate, comments, drawings' recorded bodies and
    picks, selection sets, explode views, cut scopes);
  - a joint origin, constraint row, bound length or motion link on a
    fixed point, axis or plane or an origin plane of the linked occurrence
    (in Component1's coordinates until then) likewise;
  - a Pattern at Points' target or anchor point and a move's picked point
    or axis on the linked occurrence (`"part:1"`) that is fixed, an origin
    plane, axis or point, or on its own bodies' geometry, and a motion
    link's picked geometry on those bodies, likewise (mitcad#2466,
    `deepen_picked_points`); a pattern's copies keep their uids.

## A copy brings its library sources

A copy of another design's components (`insert_component` with
`"link": false`, and the importers' copies of other documents) brings the
library sources its derived parts are made from: a source the design
already has with the same library record, design and `build` is used,
else the source is added under the next free id (`S2`, …) and the
copied parts refer to that. Before, the sources stayed behind: the
copied derived parts (a frame's profiles) failed with `library source S1
is not in the design` and the design, once saved, could not be opened
again. Undo takes an added source out with the copy.

## Library designs of several parts

```json
{"cmd": "insert_component", "library": {"id": "test-cases", "url": "https://example.org/cases.git",
 "rev": "v1.0.0", "component": "case"}}
{"cmd": "insert_component", "library": {"id": "test-cases", "url": "https://example.org/cases.git",
 "rev": "v1.0.0", "component": "case", "part": "lid"}}
```

- **One component per part.** A linked `insert_component` of such a
  design makes a component of each part, or of the one `library.part`
  names (its id). Each component is made by a derived part of the one
  library source the design keeps, with the part's bodies only
  (`derived_part`'s `bodies`), the same row and the same options (the
  insert's `parameters`, none when left out). Each is named after the
  whole and the part (`Carry case Lid`); its designation likewise. A part
  the design does not have is refused with the parts it has; so is a
  `part` of a design without parts.

## Joints inside a library design

A library design whose parts are components joined by joints (a box
whose lid turns on a revolute hinge with limits, a folding stand, a
clamp) keeps its components and joints when it is inserted, so that its
hinge opens and closes in the design with Drive Joint and Animate Joint
and its limits hold. It is the mechanism of [A whole design linked with
its components](#a-whole-design-linked-with-its-components-mitcad2209),
extended to library parts:

- **Linked** (`insert_component` with `library`, the default): a library
  design that has components placed in its root and at least one joint
  or as-built joint that is not suppressed comes in as a linked file with
  components does: the linked component (named after the designation, as
  before, with its `library` record) holds the root's own bodies (often
  none: `linked_tree`), each component of the design becomes a read-only
  component of its own placed as the design places it and grounded as
  there, and the design's joints, as-built joints, rigid groups and
  supported constraint sets and motion links are features of the
  components they belong to, on fixed frames, with their limits. The
  design is read at rest, in its row. Its mount frames work as before.
  A design of one component in an empty root comes in as that component
  ([mitcad#2429](#a-whole-design-linked-with-its-components-mitcad2209)).

## Joints of library parts with options and between parts

```json
{"cmd": "insert_component", "library": {"id": "test-hinges", "url": "https://example.org/hinges.git",
 "rev": "v1.0.0", "component": "hinge-box"}, "parameters": {"Open": "60 deg"}}
```

- **With options.** A linked `insert_component` with `library` and
  `parameters` of a design whose components are joined (components in
  its root and a joint or as-built joint that is not suppressed) comes in
  as a design file with components linked with options does ([A whole
  design linked with its
  components](#a-whole-design-linked-with-its-components-mitcad2209),
  mitcad#2695): the library's component is kept as a library source of
  the design, configured in the row (`library.config`) and the values,
  and read with its components, joints, as-built joints, rigid groups,
  constraint sets and motion links, read only, at rest. A limit given by
  a parameter (`"limits": {"rz": {"max": "Open"}}`) is the options'
  value. No derived part makes it: its base feature holds the root's own
  bodies (often none). Its component is named and recorded as a library
  part with options is (its designation and row in those options; the
  record's `rev` the version read). Each insert makes a component of its
  own.

## One part of a library design inserted alone

Insert from Library offers, for a library design of several parts
([Library designs of several parts](#library-designs-of-several-parts-mitcad2909)),
every part or one part alone: the application's choice goes as
`insert_component`'s `library.part` (app/COMMANDS.md, "A design of several
parts").

## Designs without bodies linked for their sketches and construction geometry

`insert_component` linked whole (no `parts`, `parameters` or `config`) of
a design whose features before its marker make no bodies (only
sketches and construction planes, axes and points; a linked design of
that kind inside it too) and that has at least one sketch or construction
feature takes it as a skeleton instead of refusing it as having no bodies
(`document/link_references.rs`):

- The linked component is read only like any linked design, its
  `ExternalLink::feature` a base feature without bodies
  (`linked_tree: true`). After it, each sketch and construction feature of
  the design (the root's and those of every shown occurrence of its
  components, in timeline order) is a feature of the linked component
  with the design's name and light bulb: a sketch on `xy` with its own
  `frame` where the design solved it, its curves and points with the
  design's ids and `fixed`, without constraints, dimensions, projections,
  patterns, offsets, blocks or equations (texts stay); a construction
  plane, axis or point as a `fixed` one. Coordinates are the design's
  root's, or its one component's when the design is inserted as that
  component (mitcad#2429). The design's mount frames come as for any link.

- The link records them in `references`:
  `{"top": bool, "items": [{"occurrences": ["O2"], "source": "F1",
  "feature": "F9", "gone": bool}]}` (`occurrences` the design's path to the
  feature's component, empty for the root's or the one component's own).
  Other features pick them through the rules for geometry of other
  components (`sketch.create` and `sketch.project` with `occurrence`,
  intersections, policies).

- `update_links`, `update_link` and Edit in Place read the file again
  as for other links: each recorded feature takes its new definition,
  name and light bulb in place (same uid); a feature the design gained
  is added after the linked component's last feature; one it lost is
  removed unless a feature outside the linked component refers to it
  (`References::features`), when it keeps its definition and `gone`;
  a sketch so referred to keeps the curves and points the design lost
  (a curve only with its points), `gone` too. Each such feature gives
  the line `<component>: <feature> is not in <path> as this design uses
  it; it keeps its last geometry until the features that use it are
  given other geometry` at every read, also of an unchanged file. A file
  that cannot be read keeps everything (`… it keeps the sketches and
  construction geometry saved with the project`). Bodies the design
  gains come into the base feature.

- Unchanged: a design with bodies (one that shows sketches or
  construction geometry: mitcad#3800, below), chosen parts, options, a copy
  (`link: false`, its history) and a design with nothing to link (`has no
  bodies to show`); `link_check` finds a skeleton link back as any link.

## Saving an assembly as a single body

- **The file.** A single-file design (version 2), written atomically; it
  opens, and inserts with `insert_component`, as a design with one
  component (the root) and one body, which drawings draw as any body.

## A new linked subassembly starts Flexible

`insert_component` with `link` (its default) of a design with
components, with or without `config` and `parameters`, and another
placement of a linked component the design already has in the same
options (`reused`), make the new occurrence Flexible
([Flexible subassemblies](#flexible-subassemblies-mitcad1793)) when the
mechanism it keeps can move: a joint or as-built joint of the linked
component, or of a placement nested in it that the design makes
flexible, that is not suppressed (a row's suppression leaves it out of
the link), has a free motion that is not driven and whose limits leave it
travel, and does not join two parts the design holds fixed (grounded,
the component's own bodies, or tied to those or to each other by a
rigid group). Otherwise, and for a copy, a flat link (chosen parts, a
design without components) and a library part, the occurrence is rigid
as before. The default is part of the insert's undo step (`Insert
<file>`), so one undo takes the occurrence and its state away; nested
placements keep the states the design gives them. Nothing sets it later:
existing occurrences, opening a design, `update_link`, `replace_component`
(whose inserted occurrence goes) and copies keep their own state, and
`set_occurrence_flexible` with `false` keeps a new placement rigid
through saving, reopening and updating the link. The answer of
`insert_component` is unchanged; the `components` query's `flexible` of
the occurrence and the `joints` query's `flexible` entry show it.

## Copies' looks and body names of a linked design

A design inserted linked (`insert_component` with `link`, also with its
components, mitcad#2209, in its options, mitcad#2695, or as chosen parts,
mitcad#2130) gives each of its shown bodies what it shows there
([materials of inserted
components](commands-2.md#materials-of-inserted-components-mitcad1921)).
A body that the design made from another one and that has no material or
appearance of its own there ([mitcad#3103](#new-bodies-take-their-sources-material-and-appearance-mitcad3103):
a Move/Copy copy, a pattern's or a mirror's copy, a split's piece) is
given the material and the appearance of the body it was made from,
read from the evaluated design (`made_from_map`, the chain followed back
as `Document::body_appearance` does); its own, a component's default
material and a face's appearance keep their order and rules. The
library parts and the derived parts of a design linked with options read
their bodies' looks the same way. A later change of the design's source
body reaches the copies through `update_link` and `update_links`, and an
appearance or material set on a linked copy in this design stays, as
for any linked body.

## Casework's hinges and drawer slides

Step 3 of mitcad#2604, a follow-up of [Casework](#casework).
`add_casework` takes two more fields, each a library part as
`insert_component`'s `library` (`{id, url, rev, component, config}`,
[Library parts](commands-2.md#library-parts)):

| Field | Type | Where the parts go |
| --- | --- | --- |
| `hinges` | a cabinet with `doors` | each door's back (y = 0), the cup's centre 22.5 mm in from its hinged edge (a single door and the left one on the left, the right one on the right), the first and the last hinge 100 mm from its bottom and top, the others evenly between; two hinges up to 900 mm of door, three up to 1500 mm, four above (counted from the door's height when the casework is made) |
| `slides` | a cabinet with `drawers`, a drawer | a pair for each drawer at its front (y = 0) and halfway up its box: a cabinet's on its sides' inside faces, a drawer's on its slides' planes (`slide_clearance` out from its sides) |

## Copied features keep their names

A component copied with its history gives each copied feature its
source's name as it is, a chosen name (`ex_cut_dovetail`) and a generated
one (`Extrude3`) alike: a feature's name carries no mark of having been
chosen, so the copier takes it verbatim instead of numbering the copy
afresh. This holds for every caller of the shared history copier:
`paste_new`, `make_unique`, `insert_component` and Insert from Library
with `"link": false` (a design copied with its history), and the imports'
component copies (`add_component_copy`, `fill_component_copy`). Convert
to Features (`convert_derived_part`) copies the same way.

## Skeletons with bodies linked whole: names, ids, sketches

- Names: a linked design's bodies take its names on `insert_component`
  and follow its renames on `update_link` / `update_links`, a name given
  here staying (mitcad#3623, `document/linked_names.rs`); this holds for
  surface and solid bodies alike.

- Sketches and construction geometry: `insert_component` linked whole
  (no `parts`, `parameters` or `config`) of a design that has bodies,
  comes in flat (no component placed in its root, or in its one
  component when read as that, mitcad#2429) and shows at least one
  sketch or construction feature (its light bulb on, set or by default:
  construction features, sketches no feature uses) makes the same link
  as a skeleton without bodies (mitcad#3537): its bodies in the base
  feature (`linked_tree: true`), then every sketch and construction
  feature of it, recorded in `references`, so that a fresh insert and a
  link made before the design had bodies and read again give the same
  linked features. Each linked feature takes the light bulb it has in
  the design: set, or off where the design hides it by default (a sketch
  its features use); this holds for skeletons without bodies too. The
  bodies of such links record their sources (`reference_reread`), so
  their face names are followed as other links' are (mitcad#3643).

## A plain link that starts to bring a skeleton's sketches

- A plain link (no `references`, `parts`, `envelope` or board; no `tree`,
  or the `tree` of a design linked as its one component with nothing
  placed in it, no options) whose design, read again by `update_link`,
  `update_links` (also on open) or Edit in Place, now comes in flat and
  shows a sketch or construction feature is read as `insert_component`
  reads it fresh (`mixed_read`): its bodies in the base feature, which
  becomes `linked_tree: true`, keeping their numbers by their sources
  (`keep_source_numbers`; a link of the one component recorded them in
  that component, `F2.b0`, and they are matched through its occurrence,
  `O1/F2.b0`, as the whole design's read now records them:
  `through_occurrence`), the names given here and their materials as
  any Update Link; every sketch and construction feature of the design
  added after the base feature and recorded in `references` (`top` true
  when the design is read as its one component, the link's `tree` then
  dropped). Its line is `<component> is updated from <path>`. After it
  the link is read as any link with `references`. A design that still
  shows none is read as before.

## Old plain links and chosen parts linked whole again take a skeleton's sketches

- `set_link_parts` without `parts` (the whole design again) of a link of
  chosen parts whose design comes in flat and shows a sketch or
  construction feature links it as `insert_component` links it fresh, in
  the same undo step `Choose Linked Parts of <name>`: the bodies in the
  base feature (`linked_tree: true`), those chosen before keeping their
  numbers by their sources and the gained ones after them, every sketch
  and construction feature after the base feature recorded in
  `references`, `parts` and `tree` dropped. The answer's `parts` is null.

## Systems on mount frames and grid boards edge to edge

[Mount frames](commands-2.md#mount-frames) gain systems, and a placement
by `insert_component`'s `mount` (and `mount_preview`) can put a
component with a grid beside another by their edge frames
([docs/libraries.md](../../../docs/libraries.md#systems-of-mount-frames)).

- Placing a foot on a grid (`insert_component`, `mount_preview`) is
  refused only when the grid names a system, the foot names systems and
  none of them is the grid's: `This component is made for another grid
  system than the grid it is placed on.` A grid or a foot without a system
  keeps the pitch and footprint rule.

- The answers' frames (`mount_frames`, `insert_component`'s `frames`,
  `mount_preview`'s `frames`) give a grid's `system` and a foot's
  `systems` as the names they are now.

The plan (`mount_preview`, `insert_component`'s `mount`) gives `edge`:
`{"frame": "TopEdge", "feature", "occurrence", "path", "cell", "cells",
"shift", "start", "along", "across", "pitch"}` (the target's frame, its
cell along the edge from 0, the edge's cells, whole cells from the frame;
where the cells are, in the design: the first cell's centre at the
frame's height, the way along the edge, the way across the face into the
target from its front, and the pitch along the edge), `null` for any
other placement. A pick of the target's edge frame itself (its joint
origin, `{"occurrence", "geometry": "F12"}`, which lies in the side face)
places as a pick of that face, by that frame; without a `point`, on the
frame's own cell.

**Origins of inserted components.** A component's origin and joint
origins can be hidden for it alone: the display's folder `origins`
(`set_folder_visible` with `"folder": "origins"`, labelled `Show Origins`
/ `Hide Origins`, an undo step that recomputes nothing; the `document`
query's `display.folders.<component>.origins`, saved with the design).
`insert_component` takes `show_origins`: left out, a library component's
are hidden and a design file's shown, as before; `false` hides a file's
too, `true` shows a library component's. The setting is part of the
insert's own undo step and applies to the components the insert makes
(not to another occurrence of one the design had). Hidden, they are not
drawn or picked in the view; placing by them, Joint and the queries work
as before. A design without the setting shows every component's origins.
`mount_preview` takes `show_origins` and does not use it.

**Several cells at once** (Place Component). The app chooses several
cells of one grid before Place and places them as one command array of
`insert_component` with `mount`, one per placement, each `at` aimed at
the middle of its footprint on the grid's plane with `toward` the grid's
z, so that each lands on its cells; the array is one undo step and a
refused entry takes the whole array back. Nothing new in the model: each
entry's cells are checked against the joints already there, those the
entries before it made included, so an overlap is refused as a taken
cell. The app checks its chosen cells among themselves and against
`zones.taken` before Place ([app/COMMANDS-2.md](../../../app/COMMANDS-2.md#component-libraries)).

### Component libraries > Library parts

`insert_component` with `library` instead of `path` inserts a library's
component: `{"id": "<library id>", "url": "<where it was fetched
from>", "rev": "<commit or tag; left out: the newest here>", "component": "<component id>",
"config": "<row>"}` (`config` left out: the table's default), with
`link`, `transform` and `name` as for files. The design is read at that
version, the row applied to a copy of its parameters, and:

- linked (default): its visible bodies in a base feature of a new,
  read-only component (one body is named after the designation), its link
  `path` the design's path in the library; a design whose components are
  joined by joints keeps them and its joints, read only, so that its
  occurrence made Flexible moves them ([Joints inside a library
  design](commands.md#joints-inside-a-library-design-mitcad2911)), also
  when inserted with options ([mitcad#2948](commands.md#joints-of-library-parts-with-options-and-between-parts-mitcad2948));

- a copy (`"link": false`): the design with its history in the row (the
  table is not copied), editable.

### Component libraries > Materials of inserted components

A component inserted with `insert_component`, from a library (`library`)
or a file (`path`), linked or as a copy, has the materials and
appearances its source design gives its bodies, so that its masses,
parts list and looks are those of the source:

- **What a body is made of** is what the source design makes it of: the
  body's own material there, else the default material of the nearest
  component up its path in the source, else the source's root's. Its
  appearance is the body's own there, else the appearance of the
  component whose default material it takes; without either it shows its
  material's look.

- **Built-in materials and library appearances** are taken by their ids.
  **A material of the source design's own** (made there, or brought from
  a material library, with its `reference`) is copied into the design
  once and found again for every further body and insert: the same
  material by its id, else one of the same density and name (a numbered
  copy's name, `Oak (2)`, counts) or of the same material library
  `reference`, the design's own or a built-in, as a BUILD part's library
  material is (mitcad#1817, `core/model/src/build/library_material.rs`).
  A copy brought in gets a free id and name (`oak_2`, `Oak (2)`) when
  the design has another material of that id or name. The source's own
  appearances come the same way (their images from where the source
  keeps them: a library's embedded, a file's by their absolute path);
  one whose image cannot be read is left out, and the body shows its
  material's look.

- **Linked:** each body of the base feature takes its source's material
  and appearance as its own (`material`, `appearance` in the `bodies`
  query), and its entry of the base feature's `bodies` records them.
  When the link is read again (`update_links`, `update_link`,
  `update_library_parts` with another version or row), a body whose
  material is still the one its source gave takes the source's new one;
  a material set on the inserted body by hand (`set_body_material`) or
  by a material binding (`set_body_material` with `expression`) stays.
  Appearances follow the same rule. A link shown by its envelope keeps
  its bodies' materials as they are.

- **Painted faces** (mitcad#2926): a face with an appearance of its own
  in the source design (`set_face_appearance`) shows it in the linked
  body too, when the link is made and when it is read again, also in a
  design linked with its components (mitcad#2209, mitcad#2429). The
  source's face names are found on the body's shape there; each face
  found is the linked face `<feature>:import(<n>)` at the same place
  among the body's faces (`n`: the body's first face plus that place).
  The appearance comes as a body's does, and the base body's entry
  records it (`face_appearances`: appearance ids by `n`, written as text,
  `{"2": "blue"}`). When the link
  is read again, a face whose appearance is still the one its source
  gave (or that has none where the source gave none) takes the new one,
  or loses it when the source's face shows its body's look again; a
  face painted on the linked body by hand (`set_face_appearance`) or
  bound to an expression keeps its own. The other faces show the body's
  appearance. A component linked with options (a derived part,
  mitcad#2940) brings them by the same rules: its part names each face
  of the source's bodies `<part>:part(<name>)` after the name the face
  has there, so each painted face found is the part's face
  `<part>:part(<name>)`; a square end's face of a part cut to length
  (its library's `build` names the length's parameter) is the part's end
  face `<part>:end_a` or `<part>:end_b`, as the part names it. The
  link's `given` records them per body (`faces`: appearance ids by the
  part's face name).

- **A copy** (`"link": false`) brings the materials and appearances with
  its bodies and components as every copy of a design does: a body's own
  material stays the body's, a component's default its copy's (the
  source's root's default the new component's).

- **No material in the source:** a body whose source design names no
  material for it gets none of its own. It is made of the design's
  default material, named as the body's component's or the root's
  (`set_component_material`), and of no material where the design names
  none: no density and no mass, never a silent steel (mitcad#1817).

- **Linked with options** (`parameters`, [Options of inserted
  components](#options-of-inserted-components), mitcad#1923): the derived
  part's bodies take what the source design, in the part's row and
  values, gives them, by the same rules: when it is inserted, when its
  source is read again (`update_library_parts` with another version or
  row, `update_links` and `update_link` for a linked file that changed)
  and when `set_component_parameters` changes its row. To know which
  bodies the source shows, its design is evaluated once more then, unless
  it gives no body a material or an appearance. What it gave each body is
  recorded on the component's link (`given`); a body whose material or
  appearance was set by hand, or by a binding, keeps it. Changed values
  of its options alone do not read the materials again. A copy has the
  design's own parameters and takes no options (`"link": false` with
  `parameters` is refused); it brings its materials as every copy does.

- **Designs saved before** (mitcad#1923): a link whose bodies did not
  take their materials (a link without `looks` in the design file) is
  read again on the design's next `update_links` (and `update_link`) even
  when its source is unchanged, once: its bodies take the source's
  materials and appearances (a design linked with options from the
  source the design keeps), a material set on a body by hand stays, and
  the line `<component> takes the materials of <file>` says so. A source
  that cannot be read, or whose materials cannot be taken, leaves the
  bodies as they are with a line saying why, and is tried again at the
  next update. A link shown by its envelope is not read for this.

### Component libraries > Standards and suppliers of library rows

- **`insert_component`** takes the library's `standard` (`{"id", "url",
  "rev", "component", "config", "standard": "DIN 912"}`): the part is
  named by it when its row has it. The component's `library` records
  `standard` (the standard it is named by) and `supplier_parts` (its
  row's articles, with the suppliers' names); `update_library_parts`
  keeps the standard where the new row has it.

## Options of inserted components

```json
{"cmd": "insert_component",
 "library": {"id": "shelves", "url": "...", "rev": "v1.0.0", "component": "shelf-board", "config": "Standard"},
 "parameters": {"Length": "Shelf_W - 2 * Wall", "Color": "Color"}}
```

- **How it is made.** A component inserted with `parameters` (with
  `library` or with `path`, linked; a copy has the design's own
  parameters and is refused) is made by a `derived_part` feature, the
  feature BUILD's parts have: the design keeps the source's design in
  `library_sources` (a linked file's as a source with an empty `library`
  and its `path`), and the part evaluates it in the row `config` (else the
  default row) with the `parameters` at recompute. A change of a parameter
  the values use recomputes that part only; the design needs no library to
  open. The component is linked (read only, `link.feature` is the derived
  part) and has the source's mount frames as joint origins on the part's
  frames (`F7:mount(name)`), so that they follow its options;
  `insert_component` with `parameters: {}` gives a component that can take
  options later. `derived_part.parameters` is the same field: a value may
  be a number (mm or rad), a text (a text option's, `'Black'`) or any
  expression, in the source's parameter's unit.

| Query | Fields | Result |
|---|---|---|
| `configure` | `component` (an inserted component, a BUILD part or a design linked with its components and options) and optional `parameters` (values to try, by option, as `set_component_parameters` takes them) and `config` (a row to try instead of its own, mitcad#2695; an unknown row is refused with the rows) | the `configure` answer (`options`, `row`, `designation_values`, `moves`, `refused`, `problems`) for that component's source with its values, `designation`, `parameters` (its values as written) and `error` (as `library_parts` gives them); its bound options are `driven` and have `bound` true and `parameter` (the expression). The tried constants may move; nothing changes |
| `configure` | `library` (mitcad#2691: as `insert_component`'s) and `values` (to try) | `library_configure`'s answer, read from the library on this computer; nothing changes |
| `configure` | `component` or `library` | also `warnings` (mitcad#2691), as the design's own |
| `form` | (mitcad#2691) `component` (or `occurrence`) | the source's form in the component's values: a bound field is `driven` with `bound` and `parameter`; `parameters`, `config`, `row`, `designation`, `error`, `variants` |
| `form` | (mitcad#2691) `library`, `values` (as `insert_component`'s `parameters`) | the form before it is inserted, with `moves`, `refused`, `library`, `rev`, `component`; nothing changes |
| `parts_list` | (mitcad#2691) | components with options count in one row by source, values (per-occurrence ones left out) and designation |
| `components` | (mitcad#2691) | a component with options whose source keeps values per occurrence: `per_occurrence` ({parameter: text}); one with variants: `variants` (`name`, the Browser entry's; `components`, the family in the design's order) |
| `library_parts`, `parts_list` | | a component with options has `options`: `part`, `source`, `config`, `parameters` (its values as written: the part's own expression, or the name of the design's parameter), `row`, `designation`, `error` (the rule a bound value breaks, or why the source cannot be made; null) and `options` (as the `configure` query's) |

### BUILD: profile assemblies > Sources

A source is read from the library when it is first used (class `remote`,
as `insert_component` with `library`). After that the design needs no
library to open or recompute. A source that no derived part uses any more
is removed with the last one, in the same edit; a source no derived part
has used yet (one a file brings along) stays until one uses it and that
one goes.

## Mount frames

**Inserted parts keep their frames.** `insert_component` (a file or a
library part):

- linked: the design's frames become joint origins of the new component
  on fixed planes where the design has them (in its row), each with its
  `mount`, named `mount:<name>` (`mount:<name> (2)` when the name is
  taken); `update_links` and `update_library_parts` move them with a new
  version or row (one the design no longer has stays where it was);

- a copy: the copied joint origins are the frames (a `mount:<name>` one
  gets its `mount` and its name back).

**Placing by a frame.** `insert_component` with `mount`:

```json
{"cmd": "insert_component", "library": {"id": "test-mounts", "url": "...", "rev": "v1.0.0", "component": "bin1x1"},
 "mount": {"frame": "foot",
           "at": {"occurrence": "Baseplate:1", "geometry": "F9", "point": [68, 21, 5], "toward": [0, 0, 1]},
           "rotate": "90 deg", "offset": 0, "flip": false}}
```

- `frame`: the part's frame (its name; the first frame when left out).

- `at`: what was picked, as a joint's origin from the active component:
  `occurrence` (a path, uids or names; empty: its own geometry),
  `geometry`, the click's `point` and the way `toward` the viewer, both in
  the active component's coordinates.

- `rotate` (an angle about the frame's z; a number is radians), `offset`
  (a length along it: a gap) and `flip` (the target turned over: a
  plane's other side, a hole's other end).

| Query | Fields | Result |
|---|---|---|
| `mount_frames` | `occurrence` (a path from the active component; empty: its own) | `component`, `frames`: the mount frames at the marker of the component the path ends in and of those placed in it, each `name`, `kind`, `joint`, `pitch`, `cells`, `footprint`, `height` (when given; the number its value gives now), `feature`, `occurrence` (its path name), `path`, `frame` (`{origin, x_axis, y_axis, z_axis}` in the design) |
| `mount_preview` | `insert_component`'s fields (`link`, `name`, `transform` taken, not used; `parameters` and `config` configure the part as the insert does, so that its frames, their cells and its shape follow the options) | the part's `name` and `frames` (each `frame` in the part's coordinates, in those options); with `mount` what the placement would do: `frame`, `kind`, `joint`, `target` (`occurrence`, `path`, `geometry`, `frame_override` and `name`: side `b`), `at` (where the frame goes, in the design), `placement` (rows, in the active component), `world` (4x4, in the design), `grid` (a foot's: `feature`, `occurrence`, `path`, `pitch`, `cells`, `cell`, `footprint`, `turns`, `covers`: its cells, `height`: the grid's free height (the number its value gives now) or null, `part_height`: how high the part reaches above its foot, its foot's `height` or measured, or null), or `problems` with the refusal (a part too tall for the grid's `height` too); nothing changes |

`analysis_shape` with `{"shape": "mount_preview", ...}` and the same
fields gives the part's bodies where the placement puts them, in the
design's coordinates; without `mount` where `insert_component` without
`mount` and `transform` drops the part in, at the active component's
origin (mitcad#2868: Place Component's preview before a pick). `mount_frames` is class `model`, `mount_preview`
`file IO` (it reads the part as `insert_component` does); with `library` both are `model`, as `insert_component`'s (mitcad#2691).

## New content under hidden parents is shown

A component that only hidden occurrences place cannot be seen, whatever
its own light bulb and its occurrence's say. A command that adds content
to such a component, `add_feature` (a new body), `create_component`,
`insert_component` (Insert Component, Insert from Library),
`import_file` and `paste_new`, shows those occurrences again as part of
its own undo step, so that what it added can be seen (GitHub
mitcad/Mitcad#430: a part inserted from the web into a component under
a hidden parent stayed invisible with no word why).

## Linked parts of a design

```json
{"cmd": "insert_component", "path": "board.mitcad", "base": "/project/designs",
 "parts": {"occurrences": ["Bracket:1", "Frame:1/Chip:1"], "bodies": ["F3.b0"]}}
```
