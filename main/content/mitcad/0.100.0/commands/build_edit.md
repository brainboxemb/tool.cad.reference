{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "build_edit",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/build_edit.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/build_edit.json)

BUILD: profile assemblies \> Commands

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/build_edit.json)

## Native command JSON Schema

Edits a placed part, or changes several to another part at once (part with components). Result: changed (offset, from, rotate, flip, slot, fasteners, detached, length, bound, tilt, ends, config, parameters, machining, limits, joint, along, part, frame, corners, connection; with part or components also components, each with what changed and its warnings, and unmatched: what named the old part's geometry and found none on the new, with the feature, its field and the reason; a frame along sketch lines edited with set: frame with its members, and warnings for the joints its corners or connection could not make as asked; warnings and clashes when a connector's fasteners touch after flip, slot, fasteners or a fastener's new size). model\_reference \{"section": "BUILD: profile assemblies"\} (its Commands and Placement); another part: model\_reference \{"section": "Another part for placed profiles"\}. Its reference: model\_reference \{"command": "build\_edit"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "build_edit" ` | Yes |  |  |
| ` along ` | ` object ` | No | A member along an edge: its edge, face and offsets; along a sketch line also its align |  |
| ` at ` | ` object ` | No | Its place again: offset, from (a, b, middle, gap), point (a member by two points: its start), across (in parallel: middle, slot) |  |
| ` component ` | ` string ` | No | The part's component (uid or name); or components |  |
| ` components ` | ` array ` of (` string `) | No | Instead of component: several placed parts changed together, in one undo step, all or none, with part, config and parameters only |  |
| ` config ` | ` string ` | No | Its configuration row |  |
| ` connection ` | ` object \| null ` | No | With set (or the frame's own component): a library's connection at every joint of the frame along sketch lines in place of what connects it now, null for none; a joint that cannot take it is named in the warnings (mitcad#7472) |  |
| ` corners ` | ` string ` | No | With set (or the frame's own component): every joint of the frame along sketch lines treated anew as a placing with these corners treats it, alone or with part or config (mitcad#5893) | enum: ` ["mitre", "butt", "none"] ` |
| ` cuts ` | ` string ` | No | refit: its joinery cut anew from where the members are | enum: ` ["refit"] ` |
| ` edge_banding ` | ` object \| null ` | No | A panel's edge banding: its banded edges (width\_1, width\_2 along its width; height\_1, height\_2 along its height) and the band's thickness in mm (default 1, at most 10); null or no edges: none (mitcad#2604) |  |
| ` ends ` | ` object ` | No | Its end cuts: \{"a": \{"angle", "tilt"\}, "b": ...\}; null squares an end, left out keeps it |  |
| ` fasteners ` | ` boolean ` | No | A connector's, on its own: false takes its nuts and screws off, true puts them into it anew where it stands (read from its library, which MCP refuses) |  |
| ` flip ` | ` boolean ` | No | Which end meets; a slot connector: its legs swapped between the two profiles from where the default puts them (its side wall on the other edge) |  |
| ` frame ` | ` object ` | No | The timber frame it is in, laid out again with these fields |  |
| ` grade ` | ` string \| null ` | No | Its own grade; null clears it |  |
| ` grain ` | ` string \| null ` | No | A panel's grain: along its width or height; null: along its longer side (mitcad#2604) | enum: ` ["width", "height", null] ` |
| ` joint ` | ` object ` | No | On its own: the condition of the joint an end of a profile along a sketch line is in, kept with the joint (the build\_end\_meets query reports it); the reference's Joint conditions |  |
| ` length ` | ` number \| string \| object ` | No | Its length: a value detaches, a bind binds: a value, or \{"bind": \{"occurrence", "geometry"\}, "mode": "face"/"centre"/"through", "add"\}, or to a picked face \{"mode": "to\_face", "face": \{"occurrence", "geometry"\}, "offset"\}, or in parallel the target's \{"match": "target"\}; geometry is a text ("xy", "F4" a plane or a joint origin) or an object: \{"mount": "F7:mount(end\_b)"\} a placed part's frame, \{"body": "F7.b0", "face": "F7:end\_b"\} a face, \{"body", "edge"\} an edge |  |
| ` lie ` | ` object ` | No | A member by two points: its lie again |  |
| ` limits ` | ` object ` | No | A part that slides on another (a carriage on its rail): its travel limits again, both sent (each null for its default) |  |
| ` machining ` | ` array ` of (` object `) | No | The part's own end machining, replacing the whole list (\[\] takes it away): \[\{"end": "a"/"b", "hole": \{"diameter", "depth", "thread"\}\}\] |  |
| ` parameters ` | ` object ` | No | Other source parameters by name: values or expressions |  |
| ` part ` | ` object ` | No | Another part for placed profiles cut to length, wherever they stand (on a plane, a side, an end, by two points, in parallel, in a spacing set, along a line or an edge): the components stay with their joints, places, lengths, end cuts and what is on them, and the size may be another. The new part's options are its defaults, then parameters. A timber frame's member is changed with frame: \{"source": "S\<n\>", "config"\} reuses a source of the design; \{"library", "component", "config"\} takes a component of a library installed in MitCad |  |
| ` rotate ` | ` number \| string ` | No | Its turn about its axis: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` set ` | ` boolean ` | No | Every member of the frame along sketch lines the part is in, edited together: their part, config and parameters (mitcad#5579); the frame's own component as component does the same |  |
| ` shared_mitre ` | ` string ` | No | On its own: the shared miter at this end with the profile end it meets, as a corner placement makes; of two profiles along sketch lines kept as the joint's condition "mitre" | enum: ` ["a", "b"] ` |
| ` slot ` | ` integer ` | No | A slot connector on a side with two or more slots: the slot it goes on, counted from 1 by the slot frames' numbers | minimum: ` 1 ` |
| ` spacing ` | ` object ` | No | The spacing set it is in: its fields changed |  |
| ` tilt ` | ` number \| string ` | No | A part on a side: its tilt again; 0 squares it: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` to ` | ` object ` | No | A member by two points: its end again |  |


### Structure: ` at `

- ` across ` — ` string `: enum: ` ["middle", "slot"] `
- ` from ` — ` string `: enum: ` ["a", "b", "middle", "gap"] `
- ` offset ` — ` number \| string `: The offset: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg")
- ` point ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `

### Structure: ` components `

- ` Array item ` — ` string `

### Structure: ` connection `

- ` flip ` — ` boolean `: The other way round: the hole across the profile from its other side; default: ` false `
- ` id ` — ` string ` (required in this object): The connection's id, or a connector component's
- ` library ` — ` string `: The library that lists it
- ` mounted ` — ` boolean `: Ordered mounted in the profile (a quick connector): the cut list gives the profile's code for it; default: ` false `
- ` rev ` — ` string `: The library's version; left out: the newest on this computer
- ` standards_region ` — ` string `: Names it by the first standard of this region that its row has, kept with it; left out, or none of the region: the row's first standard. A part already placed keeps its own as long as it is of the same component; enum: ` ["international", "europe", "north_america", "japan", "korea", "china", "india"] `
- ` url ` — ` string `: The library's address

### Structure: ` edge_banding `

- ` edges ` — ` array ` of (` string `)
    - ` Array item ` — ` string `: enum: ` ["width_1", "width_2", "height_1", "height_2"] `
- ` thickness ` — ` number `: maximum: ` 10 `; exclusiveMinimum: ` 0 `

### Structure: ` joint `

- ` condition ` — ` string ` (required in this object): An L: "mitre", "butt" or "square"; a T: "near\_side", "far\_side" or "square"; either, and an end that passes beside the other member: "cope" (cut to its outer surface); enum: ` ["mitre", "butt", "square", "near_side", "far_side", "cope"] `
- ` end ` — ` string ` (required in this object): enum: ` ["a", "b"] `
- ` through ` — ` string `: A butt: the profile that runs through (this one or the other); left out, the one that does now, else the one placed first

### Structure: ` limits `

- ` max ` — ` number \| string `: Max: the farthest, from end A; null or left out: flush with end B, following the rail's length: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg")
- ` min ` — ` number \| string `: Min: where its frame may slide to nearest the rail's end A, from end A; null or left out: flush with end A: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg")

### Structure: ` machining `

- ` Array item ` — ` object `

### Structure: ` part `

- ` component ` — ` string `: The component's id in the library
- ` config ` — ` string `: Its configuration row (a size); left out: the source's default
- ` library ` — ` string `: The library's id (the installed\_libraries query)
- ` parameters ` — ` object `: Values of its options by name (expressions of the design's parameters); the command's own parameters win
- ` rev ` — ` string `: The library's version, a tag or a commit; left out: the newest installed
- ` source ` — ` string `: A source of the design; pattern: ` "^S[0-9]+$" `
- ` standards_region ` — ` string `: Names it by the first standard of this region that its row has, kept with it; left out, or none of the region: the row's first standard. A part already placed keeps its own as long as it is of the same component; enum: ` ["international", "europe", "north_america", "japan", "korea", "china", "india"] `
- ` url ` — ` string `: The library's address; left out: any installed library of that id

### Upstream examples (not replay-verified)

```json
[
  {
    "at": {
      "from": "a",
      "offset": 100
    },
    "cmd": "build_edit",
    "component": "C2"
  },
  {
    "cmd": "build_edit",
    "component": "C2",
    "ends": {
      "a": null
    },
    "length": 600
  },
  {
    "cmd": "build_edit",
    "component": "C2",
    "config": "60x40x3",
    "part": {
      "source": "S2"
    },
    "set": true
  },
  {
    "cmd": "build_edit",
    "components": [
      "C2",
      "C3"
    ],
    "part": {
      "component": "p20x20",
      "library": "example-profiles"
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Edits a placed part, or changes several to another part at once (part with components). Result: changed (offset, from, rotate, flip, slot, fasteners, detached, length, bound, tilt, ends, config, parameters, machining, limits, joint, along, part, frame, corners, connection; with part or components also components, each with what changed and its warnings, and unmatched: what named the old part's geometry and found none on the new, with the feature, its field and the reason; a frame along sketch lines edited with set: frame with its members, and warnings for the joints its corners or connection could not make as asked; warnings and clashes when a connector's fasteners touch after flip, slot, fasteners or a fastener's new size). model_reference {\"section\": \"BUILD: profile assemblies\"} (its Commands and Placement); another part: model_reference {\"section\": \"Another part for placed profiles\"}. Its reference: model_reference {\"command\": \"build_edit\"}.",
  "examples": [
    {
      "at": {
        "from": "a",
        "offset": 100
      },
      "cmd": "build_edit",
      "component": "C2"
    },
    {
      "cmd": "build_edit",
      "component": "C2",
      "ends": {
        "a": null
      },
      "length": 600
    },
    {
      "cmd": "build_edit",
      "component": "C2",
      "config": "60x40x3",
      "part": {
        "source": "S2"
      },
      "set": true
    },
    {
      "cmd": "build_edit",
      "components": [
        "C2",
        "C3"
      ],
      "part": {
        "component": "p20x20",
        "library": "example-profiles"
      }
    }
  ],
  "properties": {
    "along": {
      "description": "A member along an edge: its edge, face and offsets; along a sketch line also its align",
      "type": "object"
    },
    "at": {
      "additionalProperties": false,
      "description": "Its place again: offset, from (a, b, middle, gap), point (a member by two points: its start), across (in parallel: middle, slot)",
      "properties": {
        "across": {
          "enum": [
            "middle",
            "slot"
          ],
          "type": "string"
        },
        "from": {
          "enum": [
            "a",
            "b",
            "middle",
            "gap"
          ],
          "type": "string"
        },
        "offset": {
          "description": "The offset: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
          "type": [
            "number",
            "string"
          ]
        },
        "point": {
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      },
      "type": "object"
    },
    "cmd": {
      "const": "build_edit"
    },
    "component": {
      "description": "The part's component (uid or name); or components",
      "type": "string"
    },
    "components": {
      "description": "Instead of component: several placed parts changed together, in one undo step, all or none, with part, config and parameters only",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "config": {
      "description": "Its configuration row",
      "type": "string"
    },
    "connection": {
      "additionalProperties": false,
      "description": "With set (or the frame's own component): a library's connection at every joint of the frame along sketch lines in place of what connects it now, null for none; a joint that cannot take it is named in the warnings (mitcad#7472)",
      "properties": {
        "flip": {
          "default": false,
          "description": "The other way round: the hole across the profile from its other side",
          "type": "boolean"
        },
        "id": {
          "description": "The connection's id, or a connector component's",
          "type": "string"
        },
        "library": {
          "description": "The library that lists it",
          "type": "string"
        },
        "mounted": {
          "default": false,
          "description": "Ordered mounted in the profile (a quick connector): the cut list gives the profile's code for it",
          "type": "boolean"
        },
        "rev": {
          "description": "The library's version; left out: the newest on this computer",
          "type": "string"
        },
        "standards_region": {
          "description": "Names it by the first standard of this region that its row has, kept with it; left out, or none of the region: the row's first standard. A part already placed keeps its own as long as it is of the same component",
          "enum": [
            "international",
            "europe",
            "north_america",
            "japan",
            "korea",
            "china",
            "india"
          ],
          "type": "string"
        },
        "url": {
          "description": "The library's address",
          "type": "string"
        }
      },
      "required": [
        "id"
      ],
      "type": [
        "object",
        "null"
      ]
    },
    "corners": {
      "description": "With set (or the frame's own component): every joint of the frame along sketch lines treated anew as a placing with these corners treats it, alone or with part or config (mitcad#5893)",
      "enum": [
        "mitre",
        "butt",
        "none"
      ],
      "type": "string"
    },
    "cuts": {
      "description": "refit: its joinery cut anew from where the members are",
      "enum": [
        "refit"
      ],
      "type": "string"
    },
    "edge_banding": {
      "additionalProperties": false,
      "description": "A panel's edge banding: its banded edges (width_1, width_2 along its width; height_1, height_2 along its height) and the band's thickness in mm (default 1, at most 10); null or no edges: none (mitcad#2604)",
      "properties": {
        "edges": {
          "items": {
            "enum": [
              "width_1",
              "width_2",
              "height_1",
              "height_2"
            ],
            "type": "string"
          },
          "type": "array"
        },
        "thickness": {
          "exclusiveMinimum": 0,
          "maximum": 10,
          "type": "number"
        }
      },
      "type": [
        "object",
        "null"
      ]
    },
    "ends": {
      "description": "Its end cuts: {\"a\": {\"angle\", \"tilt\"}, \"b\": ...}; null squares an end, left out keeps it",
      "type": "object"
    },
    "fasteners": {
      "description": "A connector's, on its own: false takes its nuts and screws off, true puts them into it anew where it stands (read from its library, which MCP refuses)",
      "type": "boolean"
    },
    "flip": {
      "description": "Which end meets; a slot connector: its legs swapped between the two profiles from where the default puts them (its side wall on the other edge)",
      "type": "boolean"
    },
    "frame": {
      "description": "The timber frame it is in, laid out again with these fields",
      "type": "object"
    },
    "grade": {
      "description": "Its own grade; null clears it",
      "type": [
        "string",
        "null"
      ]
    },
    "grain": {
      "description": "A panel's grain: along its width or height; null: along its longer side (mitcad#2604)",
      "enum": [
        "width",
        "height",
        null
      ],
      "type": [
        "string",
        "null"
      ]
    },
    "joint": {
      "additionalProperties": false,
      "description": "On its own: the condition of the joint an end of a profile along a sketch line is in, kept with the joint (the build_end_meets query reports it); the reference's Joint conditions",
      "properties": {
        "condition": {
          "description": "An L: \"mitre\", \"butt\" or \"square\"; a T: \"near_side\", \"far_side\" or \"square\"; either, and an end that passes beside the other member: \"cope\" (cut to its outer surface)",
          "enum": [
            "mitre",
            "butt",
            "square",
            "near_side",
            "far_side",
            "cope"
          ],
          "type": "string"
        },
        "end": {
          "enum": [
            "a",
            "b"
          ],
          "type": "string"
        },
        "through": {
          "description": "A butt: the profile that runs through (this one or the other); left out, the one that does now, else the one placed first",
          "type": "string"
        }
      },
      "required": [
        "end",
        "condition"
      ],
      "type": "object"
    },
    "length": {
      "description": "Its length: a value detaches, a bind binds: a value, or {\"bind\": {\"occurrence\", \"geometry\"}, \"mode\": \"face\"/\"centre\"/\"through\", \"add\"}, or to a picked face {\"mode\": \"to_face\", \"face\": {\"occurrence\", \"geometry\"}, \"offset\"}, or in parallel the target's {\"match\": \"target\"}; geometry is a text (\"xy\", \"F4\" a plane or a joint origin) or an object: {\"mount\": \"F7:mount(end_b)\"} a placed part's frame, {\"body\": \"F7.b0\", \"face\": \"F7:end_b\"} a face, {\"body\", \"edge\"} an edge",
      "type": [
        "number",
        "string",
        "object"
      ]
    },
    "lie": {
      "description": "A member by two points: its lie again",
      "type": "object"
    },
    "limits": {
      "additionalProperties": false,
      "description": "A part that slides on another (a carriage on its rail): its travel limits again, both sent (each null for its default)",
      "properties": {
        "max": {
          "description": "Max: the farthest, from end A; null or left out: flush with end B, following the rail's length: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
          "type": [
            "number",
            "string"
          ]
        },
        "min": {
          "description": "Min: where its frame may slide to nearest the rail's end A, from end A; null or left out: flush with end A: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
          "type": [
            "number",
            "string"
          ]
        }
      },
      "type": "object"
    },
    "machining": {
      "description": "The part's own end machining, replacing the whole list ([] takes it away): [{\"end\": \"a\"/\"b\", \"hole\": {\"diameter\", \"depth\", \"thread\"}}]",
      "items": {
        "type": "object"
      },
      "type": "array"
    },
    "parameters": {
      "description": "Other source parameters by name: values or expressions",
      "type": "object"
    },
    "part": {
      "additionalProperties": false,
      "description": "Another part for placed profiles cut to length, wherever they stand (on a plane, a side, an end, by two points, in parallel, in a spacing set, along a line or an edge): the components stay with their joints, places, lengths, end cuts and what is on them, and the size may be another. The new part's options are its defaults, then parameters. A timber frame's member is changed with frame: {\"source\": \"S<n>\", \"config\"} reuses a source of the design; {\"library\", \"component\", \"config\"} takes a component of a library installed in MitCad",
      "properties": {
        "component": {
          "description": "The component's id in the library",
          "type": "string"
        },
        "config": {
          "description": "Its configuration row (a size); left out: the source's default",
          "type": "string"
        },
        "library": {
          "description": "The library's id (the installed_libraries query)",
          "type": "string"
        },
        "parameters": {
          "description": "Values of its options by name (expressions of the design's parameters); the command's own parameters win",
          "type": "object"
        },
        "rev": {
          "description": "The library's version, a tag or a commit; left out: the newest installed",
          "type": "string"
        },
        "source": {
          "description": "A source of the design",
          "pattern": "^S[0-9]+$",
          "type": "string"
        },
        "standards_region": {
          "description": "Names it by the first standard of this region that its row has, kept with it; left out, or none of the region: the row's first standard. A part already placed keeps its own as long as it is of the same component",
          "enum": [
            "international",
            "europe",
            "north_america",
            "japan",
            "korea",
            "china",
            "india"
          ],
          "type": "string"
        },
        "url": {
          "description": "The library's address; left out: any installed library of that id",
          "type": "string"
        }
      },
      "type": "object"
    },
    "rotate": {
      "description": "Its turn about its axis: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "set": {
      "description": "Every member of the frame along sketch lines the part is in, edited together: their part, config and parameters (mitcad#5579); the frame's own component as component does the same",
      "type": "boolean"
    },
    "shared_mitre": {
      "description": "On its own: the shared miter at this end with the profile end it meets, as a corner placement makes; of two profiles along sketch lines kept as the joint's condition \"mitre\"",
      "enum": [
        "a",
        "b"
      ],
      "type": "string"
    },
    "slot": {
      "description": "A slot connector on a side with two or more slots: the slot it goes on, counted from 1 by the slot frames' numbers",
      "minimum": 1,
      "type": "integer"
    },
    "spacing": {
      "description": "The spacing set it is in: its fields changed",
      "type": "object"
    },
    "tilt": {
      "description": "A part on a side: its tilt again; 0 squares it: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "to": {
      "description": "A member by two points: its end again",
      "type": "object"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "build_edit",
  "type": "object",
  "x-mitcad-restrictions": [
    "component or components, one of them.",
    "part is a source the design has, or a component of a library installed in MitCad (read from this computer, never fetched); a library that is not installed is refused: install it in MitCad first.",
    "MCP refuses the forms that read fasteners from a library: with frame (a timber frame laid out again), with spacing.fastener, or with fasteners true.",
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

BUILD: profile assemblies > Commands

| Command | Fields | Result |
|---|---|---|
| `build_edit` | `part` with `component` or `components` (placed profiles made from another part, [Another part for placed profiles](#another-part-for-placed-profiles)); or `component`, and any of `at.offset`, `at.from` (on a side or a rail: `a`, `b` or `middle`, on a side `gap`; an offset alone is from the part's reference, a `from` alone keeps the part where it is and recomputes its offset; on a plane or a face `at.offset` is off it along its normal as `build_place` takes it, a bound length's ray moving with it, and a `from` is refused), `at.across` (in parallel, [Profiles in parallel](#profiles-in-parallel)), `rotate` (quarter turns on a side or an end, any angle on a plane or a face), `flip` (true or false: which end meets; a slot connector: its legs swapped, [A connector's side and slot: Flip and Slot](#a-connectors-side-and-slot-flip-and-slot)), `slot` (a slot connector's slot, on its own with `flip`), `fasteners` (a connector's, on its own: [A connector's fasteners off and on](#a-connectors-fasteners-off-and-on)), `length` (a value detaches, a `bind` binds, `{"match": "target"}` in parallel), `ends` (`{"a": {"angle", "tilt"}, "b": ...}`; null squares an end; the length stays the long point), `tilt` (a part on a side: its tilt again, its ends recut; 0 squares it), `config`, `parameters` (an option of a closed table chooses its row as `config` does: the part's own values that go with the row it leaves are the new row's), `machining` (`[{"end": "a"/"b", "hole": {"diameter", "depth", "thread"}}]`: the part's own end machining, not a connector's; it replaces the whole list, an empty list takes it away), `shared_mitre` (`a` or `b`, on its own: the shared miter with the end this end meets, *Ends that meet* below), `limits` (a part that slides on another: its travel limits again, as `build_place` takes them, each left out or null for its default; an offset outside the limits is refused), `joint` (`{"end", "condition", "through"}`, on its own: the condition of the joint an end of a profile along a sketch line is in, [Joint conditions](#joint-conditions)), `to`, `at.point` and `lie` (a member by two points, placed anew from them, [Members by two points](#members-by-two-points)), `along` and `lie` (a member along an edge or a sketch line, [Members along an edge](#members-along-an-edge), [Along sketch lines](#along-sketch-lines)), `spacing` (a whole set laid out anew, [Spacing sets](#spacing-sets)), `frame` (a whole timber frame laid out anew, [BUILD: timber frames](#build-timber-frames)), `set`, `part` and `corners` (every member of a frame along sketch lines at once, `corners` every joint of it treated anew; another part for a member along a sketch line or an edge, [A frame along sketch lines](#a-frame-along-sketch-lines)), `connection` (with `set`: how every joint of such a frame is joined, null for none, [Connections](#connections)), `cuts` (`"refit"`: its joinery cut anew, [Joinery](#joinery)), `grade` (text; null clears), `grain` (a panel's: `width`, `height` or null, [Panels in the cut list and wood grain](#panels-in-the-cut-list-and-wood-grain)), `edge_banding` (a panel's, [A panel's grain in the view and edge banding](#a-panels-grain-in-the-view-and-edge-banding)) | `changed` (`offset`, `from`, `rotate`, `flip`, `slot`, `fasteners`, `detached`, `length`, `bound`, `tilt`, `ends`, `config`, `parameters`, `machining`, `limits`, `grain`, `along`, `lie`, `across`, `spacing`, `frame`; a shared miter: `ends`, `length`, `moved`; a joint's condition: `joint`, `along`, `ends`); a set's edit adds `set` and `count`, a frame's answers as `build_frame`, a frame along sketch lines' adds `frame` and, when its `corners` could not make a joint as asked, `warnings` ([A frame along sketch lines](#a-frame-along-sketch-lines)); undo step `Edit <name>`, a shared miter's `Shared miter of <name> and <name>`, a joint's `Joint of <name> and <name>: <condition>`; a part's automatic name follows its new designation in the same step ([A part's automatic name](#a-parts-automatic-name)) |

## Options of inserted components

| Command | Fields | Result |
|---|---|---|
| `set_component_parameters` | `component` (an inserted component with options), or `occurrence` (uid, name or path; `component` may then be left out, and an occurrence of another component than the one given is refused, with nothing changed); `parameters` ({option: expression or number, or `true`/`false` for 1/0; null removes the component's own value, so that the row's holds, and is no error when there is none}); `config` (another row to start from; not for a BUILD part, whose row is `build_edit`'s); `modeled_threads` (a library component's threads modeled or not, [Modeled Threads](linked-designs.md#modeled-threads-of-a-library-component); left out: as they are) | `component`, `name`, `part`, `moves`, `refused` and the component's options as `library_parts` gives them; with its threads modeled `cosmetic_threads` and `cosmetic_threads_message`; with `occurrence` also `occurrence`, `reused`, `removed`. Undo step `Change Options of Shelf board` |
| `set_occurrence_parameters` | `occurrence`, `parameters` (only the source's `per_occurrence` user parameters; null: the row's value) | as `set_component_parameters` with `occurrence`: the occurrence moves to the variant of those values |

**The `configure` query of a component.** With `component` (an inserted
component, a BUILD part or a design linked with its components and
options) and optional `parameters` (values to try, by option, as
`set_component_parameters` takes them) and `config` (a row to try instead
of its own; an unknown row is refused with the rows), the `configure`
query answers as for the design ([Commands and
queries](#commands-and-queries): `options`, `row`, `rows_by_options`,
`designation_values`, `moves`, `refused`, `problems`, `warnings`) for that
component's source with its values, and `designation`, `parameters` (its
values as written) and `error` (as `library_parts` gives them); its bound
options are `driven` and have `bound` true and `parameter` (the
expression). The tried constants may move; nothing changes. For the edit
panel it also gives the rows a derived part may take: `rows` (the
source's configuration rows' names, in the table's order; empty for a
source without rows), `config` (the part's own row, null when it takes
the source's default), `default_row` (that default, null without rows),
`closed` (whether the source's table is closed, so that the panel offers
an open table's options beside its rows, a part cut to length's L beside
its stock rows, and a closed table's by its rows only) and `open` (a
closed table's open options, which the panel offers beside the rows).
With `rows_by_options` true Edit Options offers no row chooser beside the
options. A BUILD part changes its row with `build_edit`'s `config`,
another component with `set_component_parameters`' `config`.

Tests: `core/model-tests/links/src/component_options_tests.rs` (library
parts bound and constant, the cascade's moves, a bound value that breaks
a rule, two components of one source, the parts list's designation, the
`configure` query, a linked design with options),
`core/model-tests/links/src/insert_row_options_6281_tests.rs` (a closed
table's row by its name and by its option: the same box, volume and
designation, inserted and changed; the refusals; a bound option),
`core/model-tests/build-frames/src/options_tests.rs` (a BUILD part's cut
length through `parameters`) and
`core/model-tests/build-frames/src/row_options_6281_tests.rs` (the same
for `build_place`, `build_edit` and a member by two points).

#### Components and occurrences > Component commands and queries > Occurrences and placements in commands

- **What stays when a joint goes.** A joint, a rigid group or a constraint
  set that goes with something else places nothing any more: with a component
  it is on (`delete_occurrence`, `build_remove`), with a feature its geometry
  is of (`delete_feature` with `dependents`), with either in `delete_set`,
  with a mount (`build_mount_remove`), or with a member that an edit of a
  spacing set or a timber frame takes away (`build_edit`). What it placed
  stays where it is; the members that such an edit keeps go where it lays
  them out.

## Convert to Features

**What is lost.** The component no longer follows its library: its BUILD
record, its library record and its link (of a part linked with options)
go, so library updates and configuration rows no longer change it, and the
BUILD tools that need a member (spacing, fitting fasteners by section,
Timber Frame membership, `build_edit`) no longer treat it as one; it is
listed with the other parts. What its lists showed is kept as properties
of the component in the `Library` set (source `library`): `Designation`,
`Supplier`, `Part number`, `Material`, `Grade` (a member's), `Section`
(`45 x 95 mm`) and `Length`; the parts list reads a stored `Designation`
and `Supplier` for a component that is no library part. The cut list
keeps its row as it was listed (the component's `listed`, saved with it:
its row for itself, the section's area and its source's stock), counted
with the part's quantity, and cuts its stock as before the conversion. A
copy of the component made with `paste_new` keeps the row and the stock too,
also when a body was moved into it and it is copied as its bodies. The
component keeps the source's purchased items as the part's values gave
them ([Purchased items of a design](#purchased-items-of-a-design)). A
source no derived part uses any more goes with the last one.

## Replace Component

- **A profile placed with Build** replaced by a library's profile cut to
  length stays that Build part, in its place and at its length: the change
  is `build_edit`'s with `part`
  ([Another part for placed profiles](build.md#another-part-for-placed-profiles)),
  the component keeps its uid, and the answer has `build_part` true and its
  `warnings`. With This One and several occurrences the picked one gets a
  component of its own first. Replaced by anything else it is an ordinary
  component: `build_part` is false, and a warning says that it is not in the
  cut list any more.

### Mount Component > Mounting

`build_mount` (the query `build_mount_preview` takes the same fields and
changes nothing):

- The joint: a slider between the component's face frame and the side's
  frame, flipped (face to face), its slide bound to `from` as Build's
  side placements are (`build_edit` edits it; the assembly tools too),
  `angle` the turn, `x_offset`/`y_offset` the offset across; on rivet
  nuts `offset` the head's height.

### Mount Component > Editing and keeping a mount up to date

- `build_edit` of a mounted component (`at.offset`, `at.from`, `rotate`,
  `flip`) mounts it again: its joint, points and holes edited in place
  (the same uids), its hardware made anew. `build_mount_edit` does so for
  all of its fields, the fields left out kept; null for `side`, `across`,
  `rotate`, `face`, `holes` and `hardware` clears what the record keeps
  (`side` is found from `at`'s pick again, no screws). The application's
  Mount Component panel sends `hardware: null` when Screws is turned off
  and `side: null` with a new side pick, and opens on any feature a mount
  made, loading it from `mount`. A mount done again (`build_mount_edit`,
  Replace's step) first moves its joint, points and holes after the
  component's own features when some of those come later (its setup given
  afterwards), in the same undo step.

### Mount Component > Replacing Build and mounted parts

After `replace_component` re-pointed what held the old component, a Build
part's record moves to the replacement in the same undo step (the
Replace's label), with what it added: a connector's holes and fasteners
stay its own (the fasteners' `added_by` names the replacement). A placed
profile is different: a library's profile cut to length takes its place as
`build_edit` with `part` does it (*Replace Component*), and anything else
is no Build part, so that its record goes.

### BUILD: profile assemblies > Sources

`update_library_parts` takes `{"source": "S1", "rev": "..."}` in its
`changes`. The source takes the other version's design and `build`, and
every derived part made from it recomputes, in one undo step (`Update
Profile 30x30 B8 to v1.1.0`). A change names a source or a component, not
both; one command changes sources or components, not both; a source's
rows are its parts' own (`build_edit`'s `config`). The `library_parts`
query lists each source as an entry of its own ([Library
parts](linked-designs.md#library-parts)).

The parts list (`parts_list`) has `supplier`, `part_number` and
`supplier_url` in every row: a BUILD part's from its source (the row's
own `part_number` first) and its designation with its values. Its
`supplier_parts` are the articles of the row its values match, whether the
row was chosen by `config` or by an option in `parameters`, also after
`build_edit`; none when they match no row (a length that is no row's). An
inserted library part's are as the library gave them when it was inserted
(a component's `library` record keeps them). A configuration row may
have its own `part_number` and `supplier_url`.

### BUILD: profile assemblies > bound_length

- **Detaching** (`build_edit` with a length value) replaces the reference
  with a dimension parameter of the same name, keeps its last value, and
  deletes the feature; the value given is then the length.

### BUILD: profile assemblies > Placement

The component records what BUILD made, in the design file too:

- `adds` lists the components and features a connector added (`"C5"`,
  `"F12"`): its fasteners, and the holes it machined into the profiles; a
  panel's clamps; a part's own end machining (`build_edit`'s
  `machining`).

- **A profile on another profile's side** gets a `slider` joint along the
  slot (`slide_axis` `x`, the slot's direction). The joint is between the
  new profile's `end_a` frame (`end_b` with `flip`) and the slot frame,
  flipped:
  - its `position.tx` is the distance of the new part's frame (its
    centre line, for a profile standing on the slot) from the target's
    end A along the slot, bound to the placement's reference `from`
    (kept in the component's record, *Side placements*
    below), so that the part keeps its place from it when the target's
    length changes:
    - from end A the offset is to the new part's **near face**:
      `tx` is the offset plus the part's reach behind its
      frame (half the section for a profile: offset 0 is flush with end
      A), a number (or the typed expression, shifted);
    - from end B the offset is to its far face (far from end A: its face
      nearer end B): `tx` is `L - offset - reach`, an expression of the
      target's length
      parameter (`d12 - 65` for offset 50 of a 30 profile);
    - from the middle the offset is of the new part's middle from the
      target's, positive towards end B: `tx` is `L / 2 + offset - middle`
      (`d12 / 2 + 15` for offset 30 of a 30 profile, `middle` the part's
      middle from its frame);
  - without an offset the click places it, and its reference and offset
    are stored as if typed (see *Side placements* below);
  - its `angle` is the rotation about the axis: 0, 90, 180 or 270°;
  - a drag does not move it: its slide changes only through Placement
    (`build_edit`), so a frame stays put ([Drags and travel
    limits](#drags-and-travel-limits)).
  - A part that is not a profile (a rail, a plate) mounts with its first
    frame of kind `slot`, `face` or `hole` the same way.

- **The first part,** on a plane, a point or a face, gets a `rigid` joint
  to that geometry, flipped, with a `frame_override` origin at `point`
  (anywhere on the plane, far from its origin too; without `point` at the
  geometry's own origin: the app's Enter on a chosen plane before the
  click that says where);
  without `at.geometry` it has no joint and is grounded at `at.point`
  (the origin when left out; the app's Enter without a pick), along the
  host's +Z. `at.direction` (the app's X, Y and Z buttons)
  turns it: grounded, its axis runs along it; on a plane or face the
  joint's `frame_override` turns the frame's z to it (its first axis that
  is not along it keeps the roll), so the part lies on an XY pick along
  X or Y from the click. The picked geometry may be the host's own (its
  origin planes, construction planes and faces) or any occurrence's
  under it, resolved through the occurrence path as joints resolve it.
  The override's origin and axes (the point, `at.direction`, the face's
  edge alignment and a lying part's lift) are kept in the plane's or the
  face's own frame (`frame_override.relative`), so that the
  part moves and turns with an origin plane, a construction plane or a
  planar face when it moves or turns at a recompute (an offset plane's
  distance edited, a body's height changed); on a planar face they are
  measured from the point of its plane nearest to the component's origin,
  so a face that grows in its plane leaves the part where it is, and only
  the face's movement along its normal (and a turn of its normal) moves
  it. On other geometry (a cylindrical face, an edge, a point) the
  override stays in the host's coordinates. On a plane or a planar face, an
  override in the host's coordinates (`frame_override.origin`, as a
  design may hold it) is read as it is
  and kept until the part's next placement edit
  (`build_edit`'s `at.offset`, `rotate` or `flip`), which writes the
  relative form at the same place; `build_preview`, `build_edit` and
  `build_parts`' `offset` read both.

### BUILD: profile assemblies > Commands

- `build_edit`'s `at.offset` and `at.from` are measured the same way: an
  offset alone is from the part's reference; a `from` alone keeps the part
  where it is and recomputes the offset from the new reference (its
  `changed` has `offset` and `from`).

A part on the side can be centred in a free stretch and stay centred there:

- `build_edit`'s `at.from` `gap` keeps the part in place, centred in the
  free stretch it stands in between the other profiles on its side (its
  offset the distance from that stretch's middle); a profile whose place
  follows the part's (one centred against it, one it carries) is left out,
  so no cycle is made. An offset alone on a part from `gap` is from the
  middle of the stretch it stands in. A wall's `from` (*timber frames*) is
  never `gap` (refused).

- A design saved before the profiles that only touch a side counted opens
  with its parts where they were: `build_parts`' `offset` is then how far
  such a part is from the middle of its free stretch as it is now (-25.4
  for one centred from end A instead of from a 50.8 member across it), and
  `build_edit` with `at.offset` 0 centres it.

- `tilt` and `build_edit`'s `at.offset`, `at.from` and `tilt` work on it
  as on a slot.

**Tilt.** A profile on a side can lean along its host: a
brace. `tilt` (an angle, `build_place`, `build_preview`, `build_edit`;
0 or left out: square) leans it in the plane of the host's axis and the
side's normal, positive towards the host's end B, negative towards end A,
never across the slot. It is from -80° up to 80°; more is refused (`the
tilt is 85 degrees; it is from -80 up to 80`). Only a part on a side
tilts (a profile standing on the slot with an end); on an end its
direction turns it, and a tilted part takes no `mitre`.

- The cuts are ordinary end cuts (`ends`): the cut list shows them and
  `build_edit`'s `ends` changes them. `build_edit`'s `tilt` sets the tilt
  again and cuts both ends anew (0: square, square ends); a turn, a flip
  or a new length of a tilted part keeps its tilt and recuts its ends.

- The cut's `tilt` comes from the two axes at the moment of placing and
  is stored in each part's `ends`: the target's end leans towards the new
  part's axis, the new part's end towards the target's. On a side the new
  part's end leans along the slot. Later rotations do not change it;
  `build_edit` does.

- Every cut (`new`, `existing`, `shared`, the Ends command's and
  `build_edit`'s `ends`) keeps the part's length as its long point
  (*Ends* of the derived part): a mitred part never reaches past its
  length, and `build_cut_list`'s `length` is the length the body has on
  its long side.

**Ends that meet**. Two profiles placed apart (one on the
other's side near its end, a square corner on an end face, two parts
placed on planes) meet in a corner when an end of each touches,
overlaps or comes within 5 mm (`near`) of the other's section, their
axes at an angle and less than 0.5 mm apart across the corner's plane
(`build_end_meets`). `build_edit`'s `shared_mitre` (`a` or `b`) makes
there the shared miter a corner placement makes: both ends cut on the
bisector, each by half the angle between the axes and leaning towards the
other part, and each end moved to the outer corner, its length the long
point:

- a part's free end moves by its length;

- the end it is placed by moves by its joint's frame on the other side
  (`frame_override.shift`, along that frame's axes) and its length, so
  that its other end stays: a part on a side runs through to the other
  part's outer side;

- a grounded part's end A moves its occurrence and its length;

- a member along an edge or a sketch line (*Members along an edge*,
  *Along sketch lines*) moves its end by its edge frame's
  `start` (end A) or `end` (end B) offset, so that it still follows the
  edge or the line (`changed` lists `along`); two members along sketch
  lines of one component get the condition `mitre` kept with their joint
  instead (*Joint conditions*), their ends following the
  lines.

### BUILD: profile assemblies > Queries

| Query | Fields | Result |
|---|---|---|
| `build_preview` | `build_place`'s, `build_panel`'s or `build_connect`'s fields; a frame's with `frame` | what the command would do, without changing anything. A placing: `frame` (the new part's own axes at its end A, z running from A to B), `axis`, `lifted` and `note` ([What a placing answers of the part](#what-a-placing-answers-of-the-part)), `place` (`side`, `end`, `frame`, `geometry`, `grounded`, `points`, `edge`, `lines` or `parallel`, as `auto` decided), `length` (`value`: the length given, else what the part's ray gives in `mode`, else the source's default; `default`; `target`: what the ray meets first, `{occurrence, geometry}` with a frame of another BUILD part facing it, or the `bind` given, null when nothing; and `mode`), `ends` (`a`, `b`: `{angle, tilt}` or null; `target`: the target's end cut), `tilt` (radians), `snaps` (on a side: `{kind, offset, point}` for each place a click snaps to: `kind` `end_a`, `end_b`, `middle`, `gap`, `grid`, `inline` or `flush_face` (with `with`: `{component, occurrence, name}`, the profile it lines up with), `offset` the new part's near face from end A, `point` where its middle then stands on the slot, in the design), `side` (on a side: `{kind, from, offset, point, width, gap, with, across}`: the snap the click took (`end_a`, `end_b`, `middle`, `gap`, `grid`, `inline`, `flush_face`; `with` the profile of a line-up, else null), null between snaps, or `clamped` when the placement was kept within the target; the reference and the offset from it the click resolved to, or the typed ones, as `at.from` and `at.offset` take them; where the part stands; its width along the slot; `across`, how it stands across a side with several slots (`middle`, `slot`; null on a side with one slot); `foot`, where the part's frame meets the slot, a tilted part's foot long point, in the design; null elsewhere), `end` (on an end: `{zone, direction, turns, offset, mitre}`: `zone` `straight` or `edge` (what the click chose) or `given` (`at.direction`); `direction` the new part's axis in the host's coordinates; `turns` the four unit vectors square to the target in the host's coordinates, +x, +y, -x, -y of its end frame; `offset` a corner's offset, null when straight; `mitre` `{cut, angle}` the placement will use, the default resolved (`cut` `none`, `new`, `existing` or `shared`, `angle` in radians or null); null elsewhere), `closing` ([Frames of members](#frames-of-members)), `points` ([Members by two points](#members-by-two-points)), `spacing` ([Spacing sets](#spacing-sets)), `lines` ([Along sketch lines](#along-sketch-lines)), `parallel` ([Profiles in parallel](#profiles-in-parallel)), `host` (as `build_host` answers), `designation`, `warnings`. A panel: `frame`, `fits`, `reason`, `width`, `height`, `bound`. A connector: `frame`, `junction`, `fasteners` (`{frame, at}`), `fastener_parts`, `machining` (`{component, at, point, diameter, depth, thread}`), and a slot connector's `flip`, `flipped`, `flips`, `slot`, `slots`, `slot_frame`, `leans` and `frames` ([A connector's side and slot: Flip and Slot](#a-connectors-side-and-slot-flip-and-slot)); wood fasteners' `size` ([Wood fasteners](#wood-fasteners)); joinery's `cuts` ([Joinery](#joinery)). A frame: [BUILD: timber frames](#build-timber-frames), *Preview*. All: `body` (`"see analysis_shape"`) and `problems` (the refusal the command would give, then nothing else) |
| `build_parts` | | `parts`: for each BUILD component, `component`, `name`, `role`, `source`, `part`, `joint`, `designation`, `supplier`, `part_number`, `config`, `length`, `ends`, `bound` (`{feature, parameter, to: {occurrence, geometry}, mode, add}`, `add` the value in mm, a length to a face's offset; or null), `flip`, `rotate`, `tilt` (radians, 0 square), `machining` (its own, as `build_edit` takes it), `added_by`, `adds`, `junction`, `from` (a part on a side or a rail: `a`, `b`, `middle` or `gap`, else null), `gap` (from `gap`: the two profiles it is centred between, `[a, b]`, null for an end; else null), `offset` (a part on a side or a rail: its offset from `from` in mm, as `build_edit`'s `at.offset` takes it; a part that slides with no `from` recorded, a bearing on a shaft: from end A; a part on a plane or a face: its offset along the normal; else null), `from_ends` (a part whose `from` is set: `{a, b}`, where the axis of the part it is on meets its end A and its end B, in the design, `b` null when that has no length; else null), `ground` (true for a part on a plane or a face), `slides` (true for a part that slides on another by its joint, a carriage on its rail), `limits` (such a part on a part cut to length: `{min, max, default_min, default_max}` in mm from the target's end A to the part's frame, `min` and `max` the joint's, null when its joint has none; else null); and by what the part is: `along` ([Members along an edge](#members-along-an-edge), [Along sketch lines](#along-sketch-lines)), `parallel` ([Profiles in parallel](#profiles-in-parallel)), `kind`, `grade`, `set`, `spacing`, `cuts` and `board` ([Lists](#lists)), `seating` ([Wood fasteners](#wood-fasteners)), `frame`, `member`, `framing` and `frame_component` ([BUILD: timber frames](#build-timber-frames)), `frame_name` and `frame_kind` ([A frame along sketch lines](#a-frame-along-sketch-lines)), `end_cap`, `end_caps`, `cut_back` and `slotted` ([End caps](#end-caps)), `trims` ([Ends trimmed to a face](#ends-trimmed-to-a-face)), `grain` ([Panels in the cut list and wood grain](#panels-in-the-cut-list-and-wood-grain)), `edge_banding` ([A panel's grain in the view and edge banding](#a-panels-grain-in-the-view-and-edge-banding)), `section` (`{sketch, region}` for a profile whose section is a sketch's region, else null, [A sketch's region as a profile's section](#a-sketchs-region-as-a-profiles-section)) |
| `build_junctions` | `components` (optional: only the junctions of these) | `junctions`: `id` (`<a's component>:<a's at>\|<b's component>:<b's at>`, stable while the two parts and their meeting stay), `kind` (`L`, `T`, `cross`, `inline`), `a` and `b` (`component`, `occurrence`, `at` (`end_a`, `end_b`, the slot frame, or `side` on a closed side), `frame` (the part's own axes at its end A), `at_frame` (the `at` frame)), `angle` (between the axes), `systems` (`B8/30`), `space` (the free room in the inner corner: `{"x", "y", "z"}`: along a, along b to its farther end, across), `connectors` (components already there), `connection` (what connects them, or null) and `alike` ([Connections](#connections)), `wood` (two timber members, [Lists](#lists)); *How junctions are found* below |
| `build_end_meets` | `component` (optional: the ends it meets of this part only), `meets` (false: where the ends are only, none met; default true) | `ends`: each end of a profile cut to length: `component`, `occurrence`, `end` (`a`, `b`), `point` (where its axis ends), `out` (its axis out of the part), `leans` (`x`, `-x`, `y`, `-y`: where each tilt leans the cut's outward normal), `meets` (null, or the end it meets in a corner: `component`, `occurrence`, `end`, `angle` (each end's cut, half the corner), `lengthen` and `other_lengthen` (how far each end moves out for the outer corners to meet, negative in), `tilt` and `other_tilt` (the shared miter's, each leaning towards the other part), `away`, `across` (this end's other tilts: away from the other part, across the corner one way and the other), `problem` (why `shared_mitre` would be refused, in words, else null)), `why` (why it meets none, in words), `joint` (null, or the joint it is in: `kind` (`L` or `T`), `component` (the other profile), `end` (an L's other end, a T's null), `condition` (`mitre`, `butt`, `square`, `near_side`, `far_side`), `through` (a butt's profile that runs through, else null), `problem` (why the condition cannot be kept and changed, in words, else null), `warning` (stored member sections that are out of date, in words, else null); *Joint conditions*); `near` (the gap still taken, mm). *Ends that meet* |
| `build_cut_list` | `kerf` (optional, default 3 mm), `allowance`, `prices` and `welds` ([The cut list](#the-cut-list)) | `rows`, one per group of identical results (source, row, length, ends, machining and own features the same): `source`, `designation`, `supplier`, `part_number`, `config`, `length` (the part's length, its long point: the body's length on the long side of its angled ends), `ends` (`a`, `b`: `{angle, tilt}` or null), `machining` (`{at, diameter, depth, thread, connector}`: holes from connectors, and the part's own, `connector` null; a hole's `place` and `own`, [Connections](#connections)), `codes` (how the ends are ordered with their holes, [Connections](#connections)), `features` (how many own features the part has: holes, cuts), `quantity`, `mass` (each, kg; a section of a typed size: the value of its build block's `area_parameter`, the source's parameter of its area in the part's combination, times the density and the length), `components`, and for a section of a typed size, or a part of a source with text options ([Text options of a placed part](#text-options-of-a-placed-part)), `size` (its options' values but the length, `B 76.2, T 4.8`: its rows and stock apart from its source's other sizes). `stock`: per source and row (and typed size, whose `designation` is the source's name with its `size` in parentheses), cut from its longest stock length, `{"source", "designation", "stock_length", "pieces": [lengths in cutting order], "bars" (where each stock piece's cuts end in `pieces`), "needed", "offcut", "too_long"}`, longest pieces first into the first stock piece they fit (a kerf after each). `kerf`. `sheets` and `sheet_totals` (the panels), `plates` (end caps' plates), and with timber, profiled boards, `allowance`, `prices` or `welds` the fields of [The cut list](#the-cut-list). `other`: the parts list's rows of everything not in `rows`, `sheets` or `plates`. `left_out`: each profile or panel it cannot list, empty when it lists them all, `{component, reason}`, the reason in words ([The source of a Build part](#the-source-of-a-build-part)) |
| `build_host` | | the BUILD host (*Where parts go*): `component` (its uid), `name`, `path` (its first occurrence path from the root, uids joined by `/`, `""` for the root) and `active` (the active component); the app gives paths from it and points in its coordinates |

### BUILD: profile assemblies > Classes

- With a library's part, `part.library` and `part.component` (`rev` and
  `config` optional; `rev` left out: the newest version installed), they
  and `build_edit` with `part` are class `model` as well: over MCP they run
  when that library is on this computer, by the rule and with the refusals
  of `insert_component` ([docs/mcp.md](../../../../docs/mcp.md), *Installed
  component libraries*), and never read the network. The `build_preview`
  query likewise.

- `build_edit` is otherwise class `model`; with `frame` (a timber frame laid
  out again drives its fasteners from a library), with a `spacing.fastener`
  or with `fasteners` true it is class `remote`.

### BUILD: profile assemblies > Length to a face

- `build_edit` takes the same `length` (an offset left out is 0); the
  `build_parts` query names the mode `to_face` with the offset as `add`,
  and `build_preview`'s `length.target` is the face given.

### BUILD: profile assemblies > Along sketch lines

- **Corners** (`corners`: `mitre`, the default, `butt` or `none`; `true`
  and `false` read as `mitre` and `none`), in the same undo
  step, each joint's condition kept with it (*Joint conditions*, below):
  where two ends meet alone at a point, not in line (an L), `mitre` gives
  both the shared miter (*Ends that meet*: cut on the bisector, to the
  outer corner) and `butt` runs the member of the line picked first on to
  the outer corner and stops the other at its side (lines `chain` adds
  come after the picked ones, in the chain's order); where an end lies on
  another member's line between its ends (a T), it stops at that
  member's near side. Where three or more ends meet at one point, the
  member of the line picked first runs on to the outer corner (unless
  another end there continues its line) and the others stop at its side
  (one in line with it stays square); two of them that would still
  overlap are left square, named in `warnings`. `none` leaves every end
  square. Each joint changes afterwards with `build_edit`'s `joint`; an
  end to a face is Length's `to_face` (*Length to a face*). A corner that
  cannot be treated is left as it is, said in `warnings`.

- `build_parts` gives a member along a sketch line `along.line`:
  `{"align", "rotate", "flip"}`. `build_edit` takes `along.align`,
  `rotate` and `flip` for it (with `along`'s offsets and `config`), the
  joint's turn and shift worked out again; `lie` is refused for it. The
  joints it is in keep its section anew in the same undo step.

### BUILD: profile assemblies > Joint conditions

How profiles along sketch lines meet (code
`core/model-build/src/conditions.rs`), kept with each joint and changed
afterwards in one undo step for both members:

```json
{"cmd": "build_edit", "component": "C3", "joint": {"end": "b", "condition": "butt", "through": "C4"}}
```

- **Kept**: each end's condition is its edge frame's `start_meets` or
  `end_meets` (*edge_frame*, below): the other member's sketch line and
  both sections across their lines. The edge frame works the end out
  from the lines at every recompute, so an end follows when the member
  it meets moves with its line, and each member keeps following its own
  line (its edge frame's offset, not a detached length). A member edited
  with `build_edit` (any edit but `joint` and `shared_mitre`: `along`,
  `rotate`, `flip`, and a size swap by `config` or `parameters` among
  them) gets its sections kept anew in the joints it is in, the others'
  included, in the edit's undo step: a T's stem at the
  near side of a member swapped to a wider size stops at its new near
  side, and one undo takes both back. Editing the derived part with
  `edit_feature` also refreshes the stored sections in the same undo
  step, and so does an edit of the sketch a member's section is a region
  of (*A sketch's region as a profile's section*). If an edit elsewhere
  leaves a stored section out of date, `build_end_meets` describes it in
  `joint.warning`.

- **A miter follows its corner**: the edge
  frame measures `start_angle` or `end_angle` from both lines at every
  recompute. The derived part uses that angle and leans the cut towards
  the other member, including when it moves to the opposite side. Both
  ends cut on the new bisector and meet at the outer corner. Undo brings
  the old cuts back. An end cut set by hand in `build_edit`'s `ends`
  keeps its angle and tilt, and so does a miter whose cut is a stored
  angle rather than the edge frame's (as a design may hold it) until its
  condition is set again.

### BUILD: profile assemblies > Profiles in parallel

**Editing.** `build_edit` of such a part takes `at.offset`, `at.from` (a
new From alone keeps it where it is), `at.across` (`middle`, `slot`),
`rotate` (quarter turns), `length` (a value, or `{"match": "target"}`),
`config` and `parameters`: the part is placed anew on the same side with
what changed (its joint and its derived part edited), in one undo step
(`Edit <name>`; `changed` lists `offset`, `from`, `across`, `rotate`,
`length`, `config`, `parameters`). `flip`, `tilt`, `to`, `lie`,
`at.point` and a bound length are refused; `ends`, `machining`, `cuts`,
`grade` and `limits` go in a `build_edit` of their own (as for any part).
`at.across` and `{"match": "target"}` on a part that is not placed in
parallel are refused.

Code: `core/model-build/src/parallel.rs` (`plan_parallel`,
`contact_override`, `parallel_of`, `ParallelCrateOps::edit_parallel`),
`place.rs` (`PlaceKind::Parallel`, `LengthInput::Match`), the record's
`parallel` in `core/model/src/build/mod.rs`, `core/model-api/src/build.rs`
(the preview's `parallel`, `build_parts`' `parallel`). Tests:
`core/model-tests/build-frames/src/parallel_tests.rs` (a 20 x 40 on a
400 mm 20 x 20 crossmember: matched and typed lengths, the three
references, above, below and beside, Rotate, a side with two slots
centred and on a slot, the target moved, turned and longer, a reopened
file, `build_edit`, refusals, side and end placements beside them). The
application: app/COMMANDS.md, BUILD, *Parallel*.

### BUILD: profile assemblies > Drags and travel limits

**Drags leave placed parts at their Offset.** The joint BUILD places a
part with (on a side, an end, a plane or a face; a connector's and its
fasteners') keeps its driven values under a drag: its Offset, From and
Rotate change only through Placement (`build_edit`).

**Travel limits for a carriage.** A part placed by its `linear.mate` (a
carriage on its rail, a slider in a slot) whose joint slides along a part
cut to length gets `limits` on its slide (`limits.tx`). A part whose slide
is along its target frame's z (a bearing on a shaft: a slider along z, or
a cylindrical joint) gets them the same way on that slide (`limits.tz`,
from the shaft's end A along the shaft):

- `build_place`'s and `build_edit`'s `limits` (`{"min", "max"}`, lengths
  from end A to the part's frame, each left out or null for its default)
  set them; `limits` for a part that does not slide on another is refused
  (`… does not slide along another part: it has no travel limits`), Min
  greater than Max too;

- a placement offset outside them is refused in words (`the offset puts
  Carriage beyond its travel on Rail: it goes between Min and Max of its
  travel limits`); a click past them puts the part at the nearer one; a
  `build_edit` of the limits that leaves the part outside them is refused;

- a turn (`build_edit`'s `rotate`) takes the new reach's default for each
  limit that was its default.

### BUILD: profile assemblies > Carriages that move together

- **Stored offset.** The follower's offset (its joint's `position`,
  BUILD's Placement Offset) is rewritten from where it is after each
  command (in that command's undo step), so `build_parts` and Placement
  show where it is: a Rigid joint at offset 0 that moves it onto the
  other carriage gives it that carriage's offset. A bearing on a shaft
  (its slide along the shaft frame's z) has no `from` recorded; its
  offset is from end A, in `build_parts` as in `build_edit`; it has
  travel limits along the shaft as a carriage has along its rail
  ([Drags and travel limits](#drags-and-travel-limits)).

- **Moves.** An edit that changes the offset of one carriage of such a
  set (`build_edit`'s `at`, a drag, `drive_joint`, a parameter) moves the
  others with it: their offsets become where the joints put them with
  that carriage at its new offset, solved from where the occurrences
  are. An offset that would take another carriage beyond its travel
  limits is refused: `the offset puts Carriage 15:2 beyond its travel:
  it moves with Carriage 15:1`. A drag of either carriage moves both and
  stops both where the first of them reaches a limit. An edit that
  changes the offsets of two carriages of one set is taken as it is.

### BUILD: profile assemblies > A part's automatic name

A placed BUILD part is named after its designation (`Profile 30x30 B8
L=1000`, the library's pattern with the part's values; a second part of
the same designation `… L=1000 (1)`, as a free component name). The name
follows the designation while it is automatic:

- **When:** every command whose step changes what a part's designation is
  made of: a typed length (`build_edit`'s `length`, Derived Component's
  Length, Press Pull's Edit Instead on its free end), a bound length that
  follows its face (the face's part edited), an along-edge member's edge or
  offsets (or the face it lies on moving), a length formula's parameters
  (`set_parameter`), a row or the options (`build_edit`'s `config`,
  `parameters`). The part takes the new designation, made unique among the
  components (when two parts trade designations in one step, each takes
  the plain name the other leaves).

**Press Pull on a part's end.** The `face_run` query (*Press Pull
continued*) gives a cut-to-length BUILD part's free end a `feature_end`:
`{"uid": <its derived_part>, "name": <the component's name>, "type":
"derived_part", "input": "length"}`. The free end is the one its length
moves: not the end it is placed from (its joint's own frame, `end_b` for a
flipped part, else `end_a`), and neither end while its length is bound (to
a face, or along an edge). Press Pull then offers **Edit <part> Instead**,
which opens Derived Component at its Length; OK sends `build_edit` with
`length`, so the cut length, the cut list and the name follow.

#### BUILD: profile assemblies > A part's automatic name > The standard a part is named by

A size can have a standard of several regions (`ISO 4014` and `JIS B 1180`;
the rows' `standards`, [docs/libraries.md](../../../../docs/libraries.md#standards-and-suppliers-of-rows)).
`standards_region` says by which of them a new part is named:

- A part placed already keeps its own as long as it is of the same component,
  whatever region is given: with `build_edit`, `build_swap_fasteners`, a
  frame's or a set's edit and `build_mount_edit`. In a row that has not the
  kept standard it takes the first of the kept region. Made from another
  component, it takes the region given. `replace_component` with
  `library.standard` names a profile by that standard.

### BUILD: profile assemblies > A connector's side and slot: Flip and Slot

`build_edit` of a placed slot connector takes `flip` (bool) and `slot` (a
number, 1 up) on their own (other fields refuse: "a connector's Flip and
Slot are edited on their own: send the other fields in another
build_edit"): the connector is planned again at its junction with them, a
field left out keeping the record's, its joint moved to the new slot and
mate, its holes placed again where it has them, and the fasteners it
brought placed anew in its holes over slots where it then stands (as
`build_connect` places them). One undo step; the answer's `changed` names `flip` and `slot`.
`slot` on a part that is no connector refuses ("… is no connector: Slot is
a connector's"), on a connector not placed at a junction too.

The record keeps them (`connector_flip`, written only when true;
`connector_slot`, the number chosen, written only when one was), so a save
and reopen and `build_upgrade` leave the connector where it is.
`build_parts` gives a connector's `flip` from its record (another part's:
its `end_b` first), so `build_edit` with the opposite turns it and turns it
back.

`build_preview` of a connector (the `build_connect` fields with
`"query": "build_preview"`) answers, beside a connector's other fields:

```json
{"cmd": "build_connect", "junction": "J3", "part": {"library": "…", "component": "bracket20x40-i5"}, "slot": 2, "flip": true}
{"cmd": "build_edit", "component": "C12", "flip": false}
```

Code: `core/model-build/src/connect.rs` (`SlotChoice`, `plan_connects`,
`plan_connect_by`, `edit_connector`, `make_connector`),
`core/model-build/src/place.rs` (`EditInput::slot`),
`core/model/src/build/mod.rs` (`BuildRecord::connector_flip`,
`connector_slot`), `core/model-api/src/build.rs` (the preview's fields).
Test: `core/model-tests/build-frames/src/connector_side_slot_tests.rs`
(a bracket with a side wall at an L of coincident ends and at a butt in
both orders; Flip, Flip again and undo, and `build_parts`' `flip` with
each; Slot 1, Slot 2 and Each on a side of two slots; eleven slots by
number; an edited connector through a save, a reopen and `build_upgrade`;
a nut that stays on its connector's frame when it flips; a bracket's nuts
and screws in its holes over the slots, placed anew when Flip and Slot
move it, and back with an undo).

### BUILD: profile assemblies > End caps

**Refusals, in words.** A part that is no profile cut to length; an end
that is mitered (an end cap goes on a square end: square it with Ends
first; `build_edit`'s `ends` and `shared_mitre` refuse to miter an end
that has a cap); an end another BUILD part is placed on (a library cap,
a profile on its end); an inset that leaves nothing of the section, or
that splits a closed section's outline into parts; a chamfer less than
the corners' round, or one that leaves nothing of a straight or curved
side; a chamfer of a section without corners (round, oval, elliptical);
an inward cap as long as the member.

### BUILD: timber construction > Face sides

A `face` frame of a member (`role: "profile"`) is a side as a slot frame
is: `build_place` (and `build_preview`, `build_edit`, `build_junctions`,
bound lengths) treat it as one, with these differences:

- `at.geometry` may be a face frame (`{"mount": "F7:mount(face_yp)"}`) or
  a side face of the member with `at.point`: the face frame of that side
  (the one on the face's plane when the kernel tells it, else the nearest
  to `at.point`). A side with a slot frame takes the slot; a
  face frame is taken only where a side has no slot frame.

- The new part sits anywhere along the side: no grid snaps (a member has
  no system); the end and middle snaps, `at.offset` and `at.from` (`a`,
  `b`, `middle`), keeping within the length, `rotate`, `flip`, `tilt`,
  `mitre` (`new`), bound lengths (`face`, `centre`, `through`), corners
  and shared mitres on an end work as for profiles.

- Across the side the new part stands centred on the side's centre line.

- No systems are checked between members (a part without `systems` fits
  any); a slot connector or nut is refused on a member (`a member has no
  slots`).

- A bound length's ray meets a member's face frames as it meets a
  profile's slot frames.

### BUILD: timber construction > Members by two points

`build_place` takes `to` and `lie`:

- `build_edit` of a member by two points takes `to` (`{"point"}`), `at`
  (`{"point"}`) and `lie` again: it is placed anew from them (the same
  component, derived part and junctions).

- **Between members**: without `length` (and without
  `spacing`), an end whose point is inside another member cut to length
  (a timber member or a profile; its box), while the other point is not
  on that member, is cut back to where the member's axis meets that
  member's face: a square butt there, so that a member clicked between two
  studs (on their centre lines, as the app's snaps give them) fits between
  them, not into them. A free member (no `at.geometry`: its axis through
  the points) is cut so too where its point is on a member's face and its
  axis runs through that member (a click on its far side); on the near
  face it ends there already. A member lying on a plane has its axis off
  the points: only a point inside a member counts (members lapped on a
  plane stay so). The far end so cut that meets a member end to end closes
  the corner (*Frames of members*: a square butt, `closing`). Ends that
  would meet leave nothing between them: refused (`nothing is left between
  them`). The member keeps the points given (`build_edit` places it anew
  from them, cut again). `build_preview` answers `points`: `{"start":
  {"on", "name", "cut"}, "end": {...}, "lies": "plane" | "free"}`, the
  member each point is on or in (its component and name, or null), whether
  that end was cut back, and whether the member lies on `at.geometry` or
  is free; its `length.value` is the length after the cuts.

### BUILD: timber construction > Members along an edge

`build_place` takes `along`: a member laid along a straight edge, lying
on a face beside it (a batten along a plate's edge, flush with it):

- **Editing** (`build_edit`): `along` (`{"occurrence", "edge", "face",
  "inset", "start", "end", "lift"}`, each left out kept) changes the edge
  frame; `lie` turns the member; `config` changes its row. With any of
  them the joint's turn and the shift that keeps the member flush and on
  the face are worked out again for the lie and the row's section, and
  `parameters` and `ends` may come along; one undo step (`Edit <name>`),
  `changed` lists `along`, `lie`, `config`, `parameters`, `ends`. The
  edge, the face and the offsets are checked as when placing. `length`,
  `rotate`, `flip`, `at`, `tilt`, `machining`, `cuts`, `to` and `grade`
  are refused with them (edit them apart); `along` on a member not placed
  along an edge is refused.

### BUILD: timber construction > Spacing sets

`spacing` is `{"mode", "distance", "count", "from", "to", "along",
"length", "fit"}`:

- The span is from the first member's near face to the last one's far
  face. With `w` the member's width along the set (its box along it):
  - `centre`: the members at 0, d, 2d, ... and the last at `span - w`;
    the count is `ceil((span - w) / d) + 1` (the last space is at most
    `d`);
  - `gap`: the step is `w + gap`; with `fit` `cut` (the default) the count
    is `ceil(span / (w + gap))` and the last board is ripped to
    what is left (a `rip` cut, *Joinery*, when less than `w`); with `fit`
    `spread` the count is `floor((span + gap) / (w + gap))` and the gaps
    are widened so that the last board ends at the span. Profiled boards
    that join are laid edge to edge instead (*Profiled boards* below).
  - `count` (optional) fixes the count instead: `centre` spreads the
    members evenly over the span, `gap` spreads the gaps; `0` (in
    `build_edit`) goes back to the count from the span.

- **Editing the set**: `build_edit` with `spacing` (any of its fields; `{}`
  lays the set out again from where the members are, after the host or
  the span changed) and optionally `config` acts on the whole set, through
  any of its members: the members are laid out anew in one undo step. The
  first `min(old, new)` members keep their components (their joints,
  bound lengths and lengths are made anew; connectors and junctions on
  them stay), new ones are added after them, extra ones removed as by
  `build_remove` (what is joined to them stays where it is, with what is
  joined to that). `changed` has `spacing` (and `config`); the answer adds
  `set` and `count`.

### BUILD: timber construction > Joinery

The cuts are kept in the members' derived parts, in `cuts` (beside
`ends`):

- **Bound to the members.** The coordinate along the member is an
  expression: of the other member's slide when it slides on this one
  (`d20 + 24`), else of this member's length when the cut is nearer end B
  (`d12 - 148`), else a number. So a cut follows a joist moved along its
  beam and a member's end when its length changes. `build_edit` with
  `"cuts": "refit"` cuts the member's joinery anew from where the members
  are at that moment.

### BUILD: timber construction > Lists

Timber adds to the other answers (the cut list's timber rows: [The cut list](#the-cut-list)):

- `build_place`, `build_edit` take `grade` (text; null clears): the
  part's own grade, else its row's `material.grade`.

### BUILD: timber construction > Resting, lying as the host, typed corners

Four more rules (code `build/place.rs`, `build/spacing.rs`; tests
`build/close_tests.rs`, `build/timber_tests.rs`):

- **A member lying on a plane rests on it.** A part placed on the ground
  (`place` `grounded`: on the host's XY plane; `geometry`: on a picked
  plane or planar face) with `at.direction` along the plane is lifted
  along the plane's normal until its box's lowest point is on the plane:
  it lies on the normal's side (+Z on XY, +Y on XZ, +X on YZ, a face's
  outward side), not centred on the plane, timber and slot profiles
  alike, as `lie`, `rotate` and `flip` turn it. On a picked plane or face
  the lift is in the joint's override's origin (its `relative` one, or
  `frame_override.origin` where a design holds that), and a bound
  length's ray starts from the lifted axis; `build_edit`'s `rotate` and
  `flip` lift it anew, so it keeps resting. A part standing along the
  normal (or without `at.direction`) stands on its end. An
  `at.offset` lifts it further, as the override's `shift`
  apart from the rest.

## BUILD: timber frames

- **A wall** (`kind: wall`): `start` and `end`, its centre line at its
  base (made level with the start); `height` (default 2400 mm, the
  underside of the bottom plate to the top of the top plate); `spacing`
  (the studs' centre distance, default 600); `plates` `{bottom, top}`
  (1 or 2 each, default 1); `plate` and `header` (parts, default `part`);
  `openings` `[{offset, width, height, sill}]` (`offset` from the start
  along the wall to the rough opening's near side, `sill` its underside's
  height above the base; 0 or left out: a door); `joins` `{start, end,
  start_on}`: the wall frames (any member of each) its ends butt against,
  `start_on: end` when instead that wall's end face butts
  against this wall's side at its start (left out: `side`); `corner`:
  how they meet those walls, `butt`, `lapped` or `straight` (a start on
  an end face continues in line, its ends otherwise butting); left out:
  `lapped`. It is kept in the definition and changed with `build_edit`.
  - The plates lie flat, the studs stand with the larger section size
    across the wall: the wall's depth is the stud's larger size. The end
    studs stand flush with its ends; the others at `k × spacing` from its
    start (centres), one that would touch the end stud left out.
  - **Spliced plates**: a bottom or top plate longer than the
    plate's timber's longest (its `length.max`, else its longest stock
    length) is made of pieces butted end to end, from end A each as long as
    the longest stock length allows (at most its longest), the last one the
    remainder; each piece at least the timber's least length (and two stud
    thicknesses). Each joint lies over the centre of a stud that bears on
    the plate (one reaching the top plates for a top plate, one standing
    on the bottom plates for a bottom plate: studs, king studs, junction
    studs, trimmer and cripple studs), the farthest that keeps the piece
    within the stock length; where no stud is in reach a **backing stud**
    goes in (full height, `stud.splice.<n>`, as far along as the piece may
    run, beside the openings' framing and the other studs). The joints of
    a second plate (`plates.top: 2` or `plates.bottom: 2`) are at least a
    stud spacing from the first's (else a warning, `Wall 1: the joints of
    its top plates are less than a stud spacing apart`). A bottom plate is
    cut at its doors first, each run spliced alone. A plate's first piece
    keeps its place (`plate.top.0`, so a top plate leads the frame),
    the others `plate.top.0.1`, `plate.top.0.2`, ...; a bottom plate's
    pieces are `plate.bottom.0.0`, `plate.bottom.0.1`, ... as at its doors.
    The pieces are ordinary members: the cut list lists each, cut from the
    stock. A frame's `fastener` goes at the junction of each piece with
    the stud under the joint (each piece's end over half the stud); the
    pieces' own butt joint is an `inline` junction, which takes no wood
    fastener (`an inline joint takes a plate`), so it gets none. The wall is
    refused only when a piece cannot be made at all (no stud and no room
    for a backing stud within reach: `Wall 1: its top plate from 0 to
    7819 mm is longer than its timber's longest, 6000 mm, and no stud can
    take a joint between ...`) or another member is longer than its
    timber (a stud taller than the stock: `Wall 1: the stud stud.start:
    the length 6904 mm is longer than the part's longest, 6000 mm`).
    A plate no longer than the timber's longest stays one piece.
    Tests: `core/model-tests/build-timber/src/wall_splice_tests.rs`.
  - An opening: king studs (full height) and trimmer studs (the bottom
    plate to the header) on each side; a header on edge between the king
    studs on the trimmers, of as many plies as the wall's depth takes
    (`floor(depth / thickness)`, two 48 mm plies in a 98 wall); a window's
    sill flat between the trimmers; cripple studs at the stud places in
    the opening, above the header and below the sill. A door cuts the
    bottom plates. The studs at the opening's place give way. Refused:
    an opening that does not fit between the end studs, openings whose
    studs overlap, a header above the top plate, a sill below the bottom
    plate.
  - **Load-bearing or not** (`load_bearing`; kept in the
    definition and changed with `build_edit`): `true` or left out
    frames the openings as above; `false` (a
    partition, the app's default for a new wall) leaves the trimmer studs
    out: the king studs stand at the opening's sides (`opening.<n>.king.a`
    from `offset - thickness`, `.king.b` from `offset + width`), and one
    header lies flat between them, its wide face down as a plate
    (`opening.<n>.header`, role `flat header`, the `header` part, from
    `offset` to `offset + width`); the cripple studs above start at its
    top, the sill and the cripple studs below are as above. The opening's
    framing is a stud narrower on each side, so an opening fits nearer the
    end studs. The preview's `roles` and the cut list follow it.
  - **Butting** (`corner: butt`): a wall's end in `joins`
    stops at the face of the wall it names (on the side the wall is on),
    its end stud and plates square against it, neither lapped nor notched.
    That wall is neither run on, lapped nor notched; it gets a backing
    stud on each side of the joining wall (its keys as at a T,
    `junction.<wall>.<end>.a` and `.b`), one that would take its end
    stud's place left out, so the sheathing of both walls has a stud
    behind its edges at the junction. With `joins.start_on: end` that
    wall's end face butts against this wall's side: that wall is not
    changed at all, this one runs from its own start and gets the backing
    studs on each side of that wall's centre line where they fit
    (`junction.<that wall>.0.a`, `.b`). Either way the walls stay joined:
    editing one lays the other out again.
  - **Corners and T-junctions** (`corner: lapped`, left out): a wall's end
    in `joins` stops at the face of the wall it names (on the side the
    wall is on); that wall gets a stud for each wall that joins it: where
    the joining wall's centre line
    meets it within that wall's depth of its end, a corner (it runs on to
    the joining wall's outer face, the stud just inside the corner), else
    a T (a stud on each side of the joining wall). A wall that joins
    another one lays that one out again with it. At a corner the plates
    lap: where each wall has one plate (at the top, and at
    the bottom), both run to the corner's outer faces and are half-lapped
    over the other wall's depth (a `half_lap` cut each, no `junction`,
    `with` the other wall's lead), the joining wall's half outside (the
    upper half of a top plate, the lower half of a bottom plate); with two,
    the joining wall's outer plate (the upper top plate, the lower bottom
    plate) runs over the corner to the other wall's outer face and the other
    wall's stops at the joining wall's inner face, the inner plates as at a
    butt. At a T the plates butt.
  - **A wall started on another wall's side**: with `square:
    true` and `joins.start`, `start` is a point on that wall's side (a
    click; within its depth of its ends) and the wall starts square to it,
    at its base, towards the side the point is on (the end's side when the
    point is on its centre line, else its left). With `corner: butt`:
    - **from the side** (`side`): its centre line starts at the point's
      place along the wall (snapped, or From and Offset, below), but at
      least half its own depth from the wall's end faces (it never hangs
      past an end: its outer face at most flush with the end face); it
      butts against that wall's side, which gets the backing studs;
    - **from an end** (`end`): a point on one of the wall's end faces
      (within 0.5 mm of the face and inside its depth, or beyond the end;
      the faces where its plates end) starts it beyond that end, its
      side against the end face: its centre line half its own depth past
      the face, its start flush with the wall's side away from the side it
      runs to (the end's side first here, then the point's). It stays
      joined to the wall (`joins.start_on: end`): that wall is not changed,
      the new wall gets the backing studs where it meets it.

**A frame is a component of its own**. `build_frame` makes
a component named after the frame (`Wall 1`, `Floor 1`, `Roof 1`; `Wall 1
(1)` when a component has that name) in the BUILD host, placed at the
host's origin, and makes the frame's members, their fasteners and the
fasteners' joints inside it: the host gets one component per frame, not
its members, and a frame's Joints are only its own. Joints between frames
(a fastener connected by hand at a junction of two frames' members) stay
in the host, the common parent. Everything that works on a frame takes
its component as well as any member: `build_edit` with `frame` (laid out
again inside the same component, renamed with the frame), `build_preview`
with `frame` and `component`, `build_remove` with `set` (the members,
their fasteners and the component when nothing else is left in it; the
answer's `components` lists the parts, not the component),
`joins` and a roof's `walls`. The definition's points (`start`, `end`,
`outline`, `direction`) are in the component's coordinates, the host's
until the component is moved: a frame moved as one (its occurrence
moved) is laid out again where it is, and the frames around it read it
there; a frame edit's points are in the component's coordinates too.
`build_parts` gives each member `frame_component`; the lead's record keeps
it with the definition (`framing.component`). **A frame without its
own component** (a lead whose `framing` has no `component`) keeps its
members flat in their host: laid out again (MODIFY Timber Frame, or as a
frame another one depends on) they stay in the host, their fasteners
there too; nothing is re-parented, so paths other parts' joints and
bound lengths name stay valid. `build_frame` always makes a frame's
component. **The cut list** goes by frame: a frame's members are grouped
only with members of the same frame, each row names its frame (`frame`,
null for parts in no frame), the rows of parts in no frame first, then
each frame's by name; the stock is worked out over all of them. Tests:
`core/model-tests/build-frames/src/frame_component_tests.rs`.

**Editing a frame.** `build_edit` with `frame` (any of the fields above;
`{}` lays it out again as it is) and optionally `config` (the members'
row) through any member: the frame laid out again with these fields over
its definition, in one undo step `Edit Wall 1`. A wall's `length` moves
its end along it. The members whose place stays keep their components
(placed anew, their length, row and cuts; connectors on them stay), new
places are made, the others removed as by `build_remove` (what is joined
to them stays where it is, with what is joined to that); the frame's
fasteners are taken away and driven anew. The frames that depend on it
are laid out again too: the walls it joins and those that join it
(before and after the edit), and the roofs on any of these walls; one
that cannot be laid out stays as it was, with a warning. The
answer as `build_frame`'s, with `changed` (`frame`, `config`).
Members of a frame are otherwise ordinary parts: a member edited alone
(its length, ends) keeps its change until the frame is laid out again.

## BUILD: choosing and swapping fasteners

**A frame's fastener.** `build_frame` (and a frame's `build_edit`) takes
`fastener` (a wood screw or nail, *Wood fasteners*) and `fastener_count`
(how many at each junction, default 2). With a row in `fastener.config`
every junction gets that size (a nail `3.1x90`); without one each
junction's are sized from its members, as `build_connect` sizes them. The
definition keeps both: a frame laid out again drives the same fastener,
size and count. The warnings are `build_connect`'s (the first ten). The
fasteners of all the junctions are placed together and the design is
computed once for them; a frame, or a spacing set, that is cancelled while
they are computed is not placed at all.

**A spacing set's fasteners.** `build_place` with `spacing` takes
`spacing.fastener` and `spacing.fastener_count` (as a frame's; none: no
fasteners, the default). Each member is then fastened to its hosts: at
every junction of a member with a part outside the set that has no
connector (a joist on the beams it stands on and reaches, a deck board on
each joist it crosses), `fastener_count` of them as `build_connect` drives
them, in the same undo step as the set. The answer adds `fasteners`, the
junctions fastened, and its `warnings` the fasteners'. The set keeps them
in its definition: `build_edit` with `spacing` (which may change
`fastener` and `fastener_count`) takes the set's fasteners away and
drives them anew with the members, in its one undo step, and answers
`fasteners` too; `build_remove` with `"set": true` removes them with the
set. A set's fasteners are the wood fasteners at junctions of exactly one
of its members with another part; one connected there by hand is taken
away with them when the set is laid out again.

## Panels in the cut list and wood grain

| Field of a `sheets` row | Value |
| --- | --- |
| `source`, `designation`, `supplier`, `part_number`, `config` | as a cut row's |
| `width`, `height`, `thickness` | mm: the panel's box along its design's x, y and z, so its size as cut, the parts in its joints included (a panel grown into a dado or with a tongue, [Panel joints](#panel-joints)) |
| `grain` | `width` or `height`: which way the grain runs; the part's own (`build_edit`'s `grain`), else along its longer side (its width on a tie) |
| `grain_set` | whether the grain is the part's own |
| `material` | `{species, product}` of its source's material |
| `machining` | its joinery as the cut rows' machining: `{kind, size, with, depth}` of the dados, rabbets and grooves cut into it and a tongue's shoulders (`tongue`) |
| `quantity`, `components` | as a cut row's |
| `area` | m², width × height over the quantity |
| `volume` | m³, width × height × thickness over the quantity |
| `board_feet` | the volume in board feet (144 cubic inches each, 423.776 per m³) |
| `mass` | each, kg: the material's density × its volume; null without a density |

**Grain.** `build_edit` takes `grain` for a panel: `"width"` (along its
design's x) or `"height"` (y), kept in its component's BUILD record;
`null` (or an empty text) takes it back to along its longer side. Another
direction is refused ("the grain runs along the panel's width or
height"), and so is a part that is no panel ("only a panel has a grain
to set"). `build_parts` gives each part `grain`: `{along, set}` for a
panel, null for other parts. A timber member's grain runs along its
length.

### Panels in the cut list and wood grain > A panel's grain in the view and edge banding

**A panel's grain in the view.** The `bodies` query gives a body of a
BUILD panel whose grain is set (`build_edit`'s `grain`) `grain`: the way
the grain runs as a unit vector in the body's coordinates, its design's
x `[1, 0, 0]` for `width`, y `[0, 1, 0]` for `height`
(`Document::body_grain`, `core/model/src/build/part_info.rs`). Other
bodies, and a panel whose grain runs along its longer side, have none,
unless the body has a grain direction of its own, which comes first
([A body's grain direction](#a-bodys-grain-direction)).
Textures laid along the grain (`projection` `grain`, [Built-in wood and
panel textures](app-and-agents.md#built-in-wood-and-panel-textures)) follow it by a
seventh rule (`appearance::grain_axes_along`,
`core/model-base/src/appearance/grain.rs`): on a face of such a body, u
and v come from the six rules, then where the body's direction seen in
the plane of u and v keeps at least 0.5 of its length (`GRAIN_ALONG`:
within 60° of the plane), u is that direction seen in the plane and v =
(u × v) × u, so the face is not mirrored. The faces across it (a panel's
end grain) keep u and v. A panel's big faces and the edges along the
grain then show it the way it is set, whatever their longest side. The
application follows the rule exactly (`app/render/GrainProjection.hpp`)
in the shaded view, the rendered view, Render Image, `mitcad-cli render`
and the web page's glTF; the USDZ export reads `body_grain` itself.

**Edge banding.** `build_edit` takes `edge_banding` for a panel:

```json
{"cmd": "build_edit", "component": "C5",
 "edge_banding": {"edges": ["width_2", "height_1", "height_2"], "thickness": 2}}
```

| Field | Value |
| --- | --- |
| `edges` | the banded edges: `width_1` and `width_2` along the panel's width (its design's x) at its lower and upper y, `height_1` and `height_2` along its height (y) at its lower and upper x; kept each once in this order |
| `thickness` | the band's thickness, mm, more than 0 and at most 10; 1 when left out |

## A frame along sketch lines

```json
{"cmd": "build_place", "part": {"source": "S1"}, "lines": {"curves": [{"sketch": "F1"}]}}
{"cmd": "build_edit", "component": "C3", "set": true, "config": "50x50x4"}
{"cmd": "build_edit", "component": "C1", "part": {"source": "S2"}, "config": "60x40x3"}
{"cmd": "build_remove", "component": "C3", "set": true}
```

- **One edit.** `build_edit` with `set: true` on any member, or on the
  frame's own component (no `set` needed), gives every member `config`
  (another row), `part` (another part: `{source}` or a library reference
  as `build_place`'s, its row `config`) or `parameters`, in one undo step
  `Edit <frame>`. Each member is edited as one member's `part` or
  `config` edits it, below: it stays along its line with its alignment,
  turn and direction, its bound length and its joint's conditions
  (`start_meets`, `end_meets`, a shared miter's angles); once all of them
  changed, the joints keep their sections anew (a miter's outer corners
  meet at the new size, a T's stem stops at the new near side). A source
  no part uses any more goes in the same step, so no component, parts
  list row or source is left over. The answer: `changed` (`frame`, then
  `part`, `config`, `parameters`, `corners` as given) and `frame` (`name`,
  `lead`, `component`, `members`, `count`, `corners`). Refused in words,
  nothing changed: another field (edited on one member), no `part`,
  `config`, `parameters` or `corners`, a part that is no profile cut to
  length, a row a member's source does not have; `set` on a part in no
  such frame; a timber frame's `frame` on it.

- **Another part for one member.** `build_edit` with `part` on a member
  along a sketch line or an edge, alone, gives it that part: the derived
  part's source, row (`config`, else the one `part` names, else the
  source's default) and option values (the new part's defaults, then
  `parameters`), its length the bound length's under the new part's own
  name for it, its section's alignment and turn worked out anew; its
  automatic name follows the new designation. A part that is no profile
  cut to length is refused; another part is refused for a part not
  placed along a line or an edge. Derived Component's Row still changes
  one member's row.

## A sketch's region as a profile's section

```json
{"cmd": "build_place", "part": {"section": {"sketch": "F1", "region": "r{c3,c4,c5,c6,c7,c8}"}},
 "at": {"point": [0, 0, 0]}, "length": "1000 mm"}
{"cmd": "build_place", "part": {"section": {"sketch": "F1", "region": "r{c3,c4,c5,c6,c7,c8}"}},
 "lines": {"curves": [{"sketch": "F9", "curve": "c3"}, {"sketch": "F9", "curve": "c4"}]}}
{"cmd": "build_edit", "component": "C3", "part": {"section": {"sketch": "F1", "region": "r{c3,c4}"}}}
```

- **Everything else as for a profile.** Preview (`build_preview`) and
  `build_place` use the same section and placement; Along sketch lines
  puts it on each line; `build_edit` changes its Length, Placement and
  Ends, and `part` with `section` gives a member along a line or an edge,
  or every member of a frame along sketch lines (`set`), that section
  (a sketch drawn after the member moves to just before it in the
  timeline, before the member's timeline group, with the later sketches
  and construction geometry it lies on, in the same undo step; refused,
  in words, when it needs anything else made after the member or follows
  a later change of a body);
  the cut list groups members by section, length and ends. A copy of a
  member brought from another design (Insert Component as a copy) keeps
  the shape its section had there, no longer following a sketch. Discard
  History and its Flatten keep the sketch, as they keep the members.

### A sketch's region as a profile's section > Connector fasteners kept clear

Which commands check, and what:

- a connector's fasteners placed anew: `build_edit` with its `flip`,
  `slot` or `fasteners` true;

- all fasteners of the connector when one of them gets another size:
  `build_edit` of the fastener with `config` or `parameters`, and
  `build_swap_fasteners`;

Each moves them as below and answers `clashes` for those no move clears.
A new size works the places of all the connector's fasteners out anew from
their holes' centres, so they stand as if placed in that size (back in the
middle when a smaller head needs no move), in the command's own undo step.
When a later step of `build_edit` or `build_swap_fasteners` fails or is
cancelled (these moves, or the joints of a member along a sketch line kept
anew), the design, Undo and Redo are as before the command.

### A sketch's region as a profile's section > A connector's fasteners off and on

`build_edit` of a placed connector with `fasteners`, on its own (other
fields refuse), one undo step `Edit <name>`; `changed` names `fasteners`:

- `true`: the fasteners its library lists are put into it, planned as
  `build_connect` plans them at its junction with the Flip and Slot of its
  record; those it has now are replaced. The connector stays as it is and
  where it is: its component, name, source, joint and holes (holes it needs
  are cut when it has none). `warnings` and `clashes` as `build_connect`
  gives them. When no fastener can be read, or the connector lists none, it
  refuses and nothing changes; a post base, which stands at no junction,
  refuses too.

- `false`: its fasteners are removed; none: nothing changes, `changed` is
  empty.

```json
{"cmd": "build_edit", "component": "C12", "fasteners": true}
```

Code: `core/model-build/src/connect.rs` (`refasten`, `plan_refit`,
`make_fasteners`). Tests: `connector_clearance_tests.rs` (a slot
connector's, flipped, alone of its source) and `timber_tests.rs` (a
hanger's screws).

## Text options of a placed part

A library part can have text options (Size `HEB 200`, Material
`Steel S355J2`; [parameters.md](parameters.md)). `build_place` takes them
in `part.parameters`, `build_edit` in `parameters`; everything that
depends on them follows, as in a component inserted with options
([Options of inserted
components](parameters.md#options-of-inserted-components)).

```json
{"cmd": "build_place", "part": {"library": "beams", "url": "https://example.org/beams.git", "rev": "v1.0.0",
  "component": "heb", "parameters": {"Size": "'HEB 200'", "Material": "'Steel S355J2'"}},
 "at": {"point": [0, 0, 0]}, "length": 500}
{"cmd": "build_edit", "component": "C2", "parameters": {"Material": "'Steel S235JR'"}}
```

- **Materials and appearances.** When the library's design binds a
  body's material or appearance, or a face's appearance, to its
  parameters (`material_expr`, `appearance_expr`), each body of the part
  has what its source's body has in the part's options. Else the part's
  material is its bodies' in the library's design, or that of the `build`
  block for the row the options choose. They follow every change of the
  row and options, in its undo step: `build_edit`,
  `set_component_parameters`, another version of the source, and an edit
  of the design's parameter that an option is bound to. A material or an
  appearance set on a body by hand, or bound in this design, stays.

## Connections

- **`build_edit`** with `set` and `connection` joins every joint of a frame
  along sketch lines that way in place of what connects it now; `null` takes
  the connections away. `changed` has `connection`. A joint that cannot take
  it is named in `warnings`.

**A thread on the core bore**. A core bore as wide as a tapped
hole of the size is bored (its basic minor diameter: 4.134 mm for M5) leaves
a Hole feature nothing to cut. Where the profile's body has such a bore on
the hole's axis, open at the end and narrower than the thread, the thread is a
cosmetic Thread feature on the bore's own wall, `depth` long from the end; the
bore keeps its diameter. The bore's size must be within 0.35 mm of the hole's
`diameter`: the `diameter` that the profile lists for its bore frame, else the
drawn one. (The drawn bore can be wider than the listed one.) A core that its
grooves leave in pieces, all within 0.05 mm of one centre, has the thread on
every piece, and the `threads` query lists one for each. A narrower bore is
drilled and threaded by a Hole feature. The same holds for a part's own end
machining (`build_edit`'s `machining`) and for the machining of a connector
component. A hole with a counterbore or a countersink stays a Hole feature.
The answers (`holes`, `machining`, the cut list and its codes) give such a
thread as the drilled hole it stands for, with the drill's `diameter`: the
record of the component that brought it keeps that in `threads`
(`{feature, end, point, diameter}`). When the profile gets another part,
length or end cut, the hole or the thread is made anew as the bore then
needs it.

A design saved before with the failed Hole feature keeps it when it is only
recomputed. Its connection chosen again (`build_connect` with `replace`, or
`disconnect` and connect) makes the thread, and so does a `build_edit` of one
of its profiles; an end machining, when `machining` is set again.

## Another part for placed profiles

`build_edit` with `part` makes placed profiles from another library part in
their places, one (`component`) or several at once (`components`), whatever
way they were placed:

```json
{"cmd": "build_edit", "components": ["C2", "C3"],
 "part": {"library": "example-profiles", "component": "p20x20-b6"}}
{"cmd": "build_edit", "component": "C4", "part": {"source": "S2"}, "parameters": {"finish": "\"black\""}}
```

- **Fields.** `part` is as `build_place`'s. `components` stands beside
  `component`, never with it, and takes `part`, `config` and `parameters`
  for all of them (without `part`: another row or other values of the parts
  they are made from). Any other field goes on one `component`; there it is
  edited after the part, in the same step.

- **All or nothing**, in one undo step (`Edit <name>`, or `Edit <n>
  components`). The order of `components` makes no difference. A member of
  a [spacing set](#spacing-sets) brings the whole set along, with a warning.

- **What changes.** Profiles cut to length: the first one (at a point, on a
  plane or a face), on a side, on an end straight or at a corner, by two
  points, in parallel, in a spacing set, along an edge or a sketch line.

- **What stays.** The components, their occurrences, their places in the
  timeline and their joints with their offsets, `from`, `rotate`, `flip`,
  `tilt` and `limits`; end cuts and shared miters, joint conditions,
  machining, end caps, `grade`; the length with the parameter or the
  expression that drives it; the component's own properties and a name you
  gave. An automatic name follows the new designation. The other options
  start from the new part's defaults, then take `parameters`.

- **Another section.** Each profile is seated again as it stood: flush with
  an end stays flush, on the middle stays on the middle, a corner closes at
  its outer corner, a lying profile rests on its plane, a bound length ends
  at the new side, and a panel fills the opening. A member by two points
  whose length its points gave is cut back again to the members it runs
  between, also when only those change; its points go with the face it lies
  on. A length typed for it, or given in the command, stays. When the new
  part is not cut to the points' distance, or nothing is left between the
  members, the change is refused as placing it would be. A free one moved
  off its points since stays where it is, with its length.

- **What named the old profile's geometry follows** (joints, bound lengths,
  connectors, panels, mounted components, sketches, holes, cuts, ...): a
  mount frame by its name, as Replace Component pairs them ([How mount
  frames are paired](linked-designs.md#how-mount-frames-are-paired)), else
  by its side; a face by what it is in the section (its side, its slot and
  which of the slot's faces, a corner, an end), else by its place.

## The source of a Build part

A placed part is made by its derived part, whose `source` says from what;
the record's `source`, and so `build_parts`, the cut list and the parts
list, is always that one. `edit_feature` that gives the derived part another
`source` changes the record in the same undo step, and answers a warning:
the lists are right, but the joints, the lengths and what is placed on the
part stay as they were for the old section, which `build_edit` with `part`
carries over. A source the design does not have is refused. A design saved
with the two apart lists right when it is opened.

## Joining profiles placed earlier

- **The answer** adds `existing`, the earlier members joined, and the notes
  to `warnings` and `notices`. One undo step takes back the new members and
  the earlier ones' ends. The new members are a frame of their own; the
  earlier ones stay in theirs, and `existing` is not kept with the frame: the
  joints are
  kept with the ends, as every joint is (*Joint conditions*), so they
  follow the sketch and change with `build_edit`'s `joint`; the ends left
  by a removed member become square.

## Frame plates

**Refusals, in words.** A mitered end without `level`; a plate that would
be inside another component of the frame; members that do not meet, or run
in line (a gusset); a gusset longer than its member from the corner on; a
splice on a round member; an end with an end cap or a cope; holes that do
not fit on the plate or run into each other; a part that is no profile cut
to length. `build_edit` refuses to miter an end that has a plate which is
not level.

## Copes

A coped end is cut to the outer surface of the member it meets, so that a
tube sits on another tube. `build_edit`'s `joint` has the condition
`cope`, for an end in a T, in an L (its members need not lie in one
plane), and for one that passes beside the other member's axis:

```json
{"cmd": "build_edit", "component": "C4", "joint": {"end": "b", "condition": "cope", "gap": "1 mm"}}
```

- `gap`: the room left for the weld, the same all round; left out, the
  one the end has, else 0. `with`: the member it is cut to; left out, the
  one it is cut to now, else the nearest the end comes to.

- Round on round, round on square and square on round are cut at any angle
  from 5 degrees up and any offset at which they still touch. An open
  section (a beam, an angle) against an open one is cut to its real
  outline: the flanges are cut so that the web reaches the web.

- The end first reaches past the other member's middle: along sketch
  lines by the joint's condition `far_side`, which keeps it there when the
  lines move, else by the member's own length. Its miter goes.

- **It follows** both members: the cut is made anew where they stand
  whenever they move, turn or change size. The end keeps its frame and its
  face's name (`<F>:end_a`, `<F>:end_b`).

- **Several members coped at one member** near each other: each is cut to
  the ones before it, in the order of the frame's components, where they
  run into each other.

- Another condition takes the cope off, and so does removing the member it
  is cut to.

## Ends trimmed to a face

**What ends it.** The end then stays as it was cut last, until it is changed:

- `build_edit` with that end's `ends`, a joint's condition, a shared miter or
  a cope for it, or for a profile that is not along a line its `length`;

`build_edit`'s `flip` of a profile along a line keeps the trim, at the end
that now has the other letter. Deleting the operation (`kind` `ends`,
`detail` `trim`, [Deleting Build operations](#deleting-build-operations))
leaves a square end.
