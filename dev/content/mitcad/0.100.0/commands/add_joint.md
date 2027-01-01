{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "add_joint",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/add_joint.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/add_joint.json)

Joints \> Joint commands and queries

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/add_joint.json)

## Native command JSON Schema

Adds a joint: origin a on geometry of one occurrence joined to origin b on another's. Result: uid, name, parameters, state, solved. Its reference: model\_reference \{"command": "add\_joint"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` object ` | Yes | The first origin (the occurrence that moves) |  |
| ` b ` | ` object ` | Yes | The second origin |  |
| ` cmd ` | ` "add_joint" ` | Yes |  |  |
| ` kind ` | ` string ` | Yes | The joint's kind: its free motions | enum: ` ["rigid", "revolute", "slider", "cylindrical", "pin_slot", "planar", "ball"] ` |
| ` angle ` | ` number \| string ` | No | An angle about the joint's z axis: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` component ` | ` string ` | No | The component (uid or name) it goes into; the active component when left out |  |
| ` flip ` | ` boolean ` | No | Flips the joint's z axis | default: ` false ` |
| ` gap ` | ` number \| string ` | No | Between two threaded ends (connection points with a thread): how far the outside thread's shoulder stays off the inside thread's rim, 0 or more; left out, the ends' default gap: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` limits ` | ` object ` | No | The free motions' limits, keyed by motion (tx, ty, tz: mm; rx, ry, rz: radians), each a number or an expression ("30 deg"): \{"min", "max", "rest"\} each, all optional |  |
| ` name ` | ` string ` | No | Its name; default the next Joint\<n\> |  |
| ` name_by_kind ` | ` boolean ` | No | Without a name: named after its kind (Revolute1) instead of Joint\<n\> | default: ` false ` |
| ` offset ` | ` number \| string ` | No | An offset along the joint's z axis: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` offset_from ` | ` object ` | No | What x\_offset, y\_offset and offset are measured from, each optional; without one an offset is the plain value along the joint's axis |  |
| ` position ` | ` object ` | No | The values the free motions are driven to, keyed by motion (tx, ty, tz: mm; rx, ry, rz: radians), each a number or an expression ("30 deg") |  |
| ` slide_axis ` | ` string ` | No | A slider's axis in the joint's frame | default: ` "z" `; enum: ` ["x", "y", "z"] ` |
| ` start ` | ` object ` | No | The motions' values where the joint starts, keyed by motion (tx, ty, tz: mm; rx, ry, rz: radians), each a number or an expression ("30 deg") (numbers only) |  |
| ` x_offset ` | ` number \| string ` | No | An offset along the joint's x axis as angle turns it: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` y_offset ` | ` number \| string ` | No | An offset along the joint's y axis as angle turns it: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |


### Structure: ` a `

- ` direction ` — ` object `: Only for an origin on a point (a vertex, a sketch point, the origin point or a construction or fixed point) or on an edge (a straight edge's middle, a circular edge's center): its z axis points along this geometry of the same component, a reference, so the frame turns when that geometry turns. The x axis is then the default for that z; frame\_override applies after it
    - ` geometry ` — ` string \| object ` (required in this object): Geometry with an axis or a plane, named as an origin's geometry is: a straight edge (from its start to its end), a circular edge, a sketch line, an origin, construction or fixed axis, a cylindrical, conical or toroidal face, or a planar face (its outward normal), an origin, construction or fixed plane or a joint origin (its normal); a point or a body is refused
    - ` reverse ` — ` boolean `: The z axis points the other way; default: ` false `
- ` frame_override ` — ` object `: The frame moved or turned: origin, z\_axis, x\_axis, shift (\[x, y, z\] each, all optional); relative: \{origin, z\_axis, x\_axis, nearest\} in the resolved frame's own axes instead (BUILD's parts on a plane or a face); thread\_end: the threaded end of the other side stands in this hole or on this round end (its Gap)
    - ` origin ` — ` array<not specified> `
    - ` relative ` — ` object `
        - ` nearest ` — ` boolean `
        - ` origin ` — ` array<not specified> `
        - ` x_axis ` — ` array<not specified> `
        - ` z_axis ` — ` array<not specified> `
    - ` shift ` — ` array<not specified> `
    - ` thread_end ` — ` boolean `
    - ` x_axis ` — ` array<not specified> `
    - ` z_axis ` — ` array<not specified> `
- ` geometry ` — ` string \| object ` (required in this object): The geometry the frame is on: an origin plane, axis or point ("xy", "z", "origin"), a construction feature ("F5"), or an object naming a face, edge or vertex of a body (\{"body", "face"\}), a sketch's curve or point (\{"sketch", "curve"\}, \{"sketch", "point"\}); model\_reference \{"section": "Joints"\}
- ` occurrence ` — ` string `: The occurrence by a path from the joint's component, uids or names ("O1/O4", "Arm:1"); "" or left out: the component's own geometry; default: ` "" `

### Structure: ` b `

- ` direction ` — ` object `: Only for an origin on a point (a vertex, a sketch point, the origin point or a construction or fixed point) or on an edge (a straight edge's middle, a circular edge's center): its z axis points along this geometry of the same component, a reference, so the frame turns when that geometry turns. The x axis is then the default for that z; frame\_override applies after it
    - ` geometry ` — ` string \| object ` (required in this object): Geometry with an axis or a plane, named as an origin's geometry is: a straight edge (from its start to its end), a circular edge, a sketch line, an origin, construction or fixed axis, a cylindrical, conical or toroidal face, or a planar face (its outward normal), an origin, construction or fixed plane or a joint origin (its normal); a point or a body is refused
    - ` reverse ` — ` boolean `: The z axis points the other way; default: ` false `
- ` frame_override ` — ` object `: The frame moved or turned: origin, z\_axis, x\_axis, shift (\[x, y, z\] each, all optional); relative: \{origin, z\_axis, x\_axis, nearest\} in the resolved frame's own axes instead (BUILD's parts on a plane or a face); thread\_end: the threaded end of the other side stands in this hole or on this round end (its Gap)
    - ` origin ` — ` array<not specified> `
    - ` relative ` — ` object `
        - ` nearest ` — ` boolean `
        - ` origin ` — ` array<not specified> `
        - ` x_axis ` — ` array<not specified> `
        - ` z_axis ` — ` array<not specified> `
    - ` shift ` — ` array<not specified> `
    - ` thread_end ` — ` boolean `
    - ` x_axis ` — ` array<not specified> `
    - ` z_axis ` — ` array<not specified> `
- ` geometry ` — ` string \| object ` (required in this object): The geometry the frame is on: an origin plane, axis or point ("xy", "z", "origin"), a construction feature ("F5"), or an object naming a face, edge or vertex of a body (\{"body", "face"\}), a sketch's curve or point (\{"sketch", "curve"\}, \{"sketch", "point"\}); model\_reference \{"section": "Joints"\}
- ` occurrence ` — ` string `: The occurrence by a path from the joint's component, uids or names ("O1/O4", "Arm:1"); "" or left out: the component's own geometry; default: ` "" `

### Structure: ` offset_from `

- ` offset ` — ` object `: offset measured from b to a along the joint's axis, where the joint places its frame (its free motions at 0): 0 keeps two faces flush whatever the parts' sizes
    - ` a ` — ` object ` (required in this object): On origin A's occurrence: a planar face, an origin, construction or fixed plane, a joint origin, a point, a circular edge (its center) or an axis square to offset's direction
        - ` geometry ` — ` string \| object ` (required in this object): The geometry the frame is on: an origin plane, axis or point ("xy", "z", "origin"), a construction feature ("F5"), or an object naming a face, edge or vertex of a body (\{"body", "face"\}), a sketch's curve or point (\{"sketch", "curve"\}, \{"sketch", "point"\}); model\_reference \{"section": "Joints"\}
        - ` occurrence ` — ` string `: The occurrence by a path from the joint's component, uids or names ("O1/O4", "Arm:1"); "" or left out: the component's own geometry; default: ` "" `
    - ` b ` — ` object ` (required in this object): On origin B's occurrence: a planar face, an origin, construction or fixed plane, a joint origin, a point, a circular edge (its center) or an axis square to offset's direction
        - ` geometry ` — ` string \| object ` (required in this object): The geometry the frame is on: an origin plane, axis or point ("xy", "z", "origin"), a construction feature ("F5"), or an object naming a face, edge or vertex of a body (\{"body", "face"\}), a sketch's curve or point (\{"sketch", "curve"\}, \{"sketch", "point"\}); model\_reference \{"section": "Joints"\}
        - ` occurrence ` — ` string `: The occurrence by a path from the joint's component, uids or names ("O1/O4", "Arm:1"); "" or left out: the component's own geometry; default: ` "" `
- ` x_offset ` — ` object `: x\_offset measured from b to a along the joint's axis, where the joint places its frame (its free motions at 0): 0 keeps two faces flush whatever the parts' sizes
    - ` a ` — ` object ` (required in this object): On origin A's occurrence: a planar face, an origin, construction or fixed plane, a joint origin, a point, a circular edge (its center) or an axis square to x\_offset's direction
        - ` geometry ` — ` string \| object ` (required in this object): The geometry the frame is on: an origin plane, axis or point ("xy", "z", "origin"), a construction feature ("F5"), or an object naming a face, edge or vertex of a body (\{"body", "face"\}), a sketch's curve or point (\{"sketch", "curve"\}, \{"sketch", "point"\}); model\_reference \{"section": "Joints"\}
        - ` occurrence ` — ` string `: The occurrence by a path from the joint's component, uids or names ("O1/O4", "Arm:1"); "" or left out: the component's own geometry; default: ` "" `
    - ` b ` — ` object ` (required in this object): On origin B's occurrence: a planar face, an origin, construction or fixed plane, a joint origin, a point, a circular edge (its center) or an axis square to x\_offset's direction
        - ` geometry ` — ` string \| object ` (required in this object): The geometry the frame is on: an origin plane, axis or point ("xy", "z", "origin"), a construction feature ("F5"), or an object naming a face, edge or vertex of a body (\{"body", "face"\}), a sketch's curve or point (\{"sketch", "curve"\}, \{"sketch", "point"\}); model\_reference \{"section": "Joints"\}
        - ` occurrence ` — ` string `: The occurrence by a path from the joint's component, uids or names ("O1/O4", "Arm:1"); "" or left out: the component's own geometry; default: ` "" `
- ` y_offset ` — ` object `: y\_offset measured from b to a along the joint's axis, where the joint places its frame (its free motions at 0): 0 keeps two faces flush whatever the parts' sizes
    - ` a ` — ` object ` (required in this object): On origin A's occurrence: a planar face, an origin, construction or fixed plane, a joint origin, a point, a circular edge (its center) or an axis square to y\_offset's direction
        - ` geometry ` — ` string \| object ` (required in this object): The geometry the frame is on: an origin plane, axis or point ("xy", "z", "origin"), a construction feature ("F5"), or an object naming a face, edge or vertex of a body (\{"body", "face"\}), a sketch's curve or point (\{"sketch", "curve"\}, \{"sketch", "point"\}); model\_reference \{"section": "Joints"\}
        - ` occurrence ` — ` string `: The occurrence by a path from the joint's component, uids or names ("O1/O4", "Arm:1"); "" or left out: the component's own geometry; default: ` "" `
    - ` b ` — ` object ` (required in this object): On origin B's occurrence: a planar face, an origin, construction or fixed plane, a joint origin, a point, a circular edge (its center) or an axis square to y\_offset's direction
        - ` geometry ` — ` string \| object ` (required in this object): The geometry the frame is on: an origin plane, axis or point ("xy", "z", "origin"), a construction feature ("F5"), or an object naming a face, edge or vertex of a body (\{"body", "face"\}), a sketch's curve or point (\{"sketch", "curve"\}, \{"sketch", "point"\}); model\_reference \{"section": "Joints"\}
        - ` occurrence ` — ` string `: The occurrence by a path from the joint's component, uids or names ("O1/O4", "Arm:1"); "" or left out: the component's own geometry; default: ` "" `

### Upstream examples (not replay-verified)

```json
[
  {
    "a": {
      "geometry": "z",
      "occurrence": "Arm:1"
    },
    "b": {
      "geometry": "z"
    },
    "cmd": "add_joint",
    "kind": "revolute"
  },
  {
    "a": {
      "geometry": "xy",
      "occurrence": "Carriage:1"
    },
    "b": {
      "geometry": "xy"
    },
    "cmd": "add_joint",
    "kind": "slider",
    "limits": {
      "tx": {
        "max": "stroke",
        "min": 0
      }
    },
    "name": "Slide",
    "position": {
      "tx": 10
    },
    "slide_axis": "x"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds a joint: origin a on geometry of one occurrence joined to origin b on another's. Result: uid, name, parameters, state, solved. Its reference: model_reference {\"command\": \"add_joint\"}.",
  "examples": [
    {
      "a": {
        "geometry": "z",
        "occurrence": "Arm:1"
      },
      "b": {
        "geometry": "z"
      },
      "cmd": "add_joint",
      "kind": "revolute"
    },
    {
      "a": {
        "geometry": "xy",
        "occurrence": "Carriage:1"
      },
      "b": {
        "geometry": "xy"
      },
      "cmd": "add_joint",
      "kind": "slider",
      "limits": {
        "tx": {
          "max": "stroke",
          "min": 0
        }
      },
      "name": "Slide",
      "position": {
        "tx": 10
      },
      "slide_axis": "x"
    }
  ],
  "properties": {
    "a": {
      "additionalProperties": false,
      "description": "The first origin (the occurrence that moves)",
      "properties": {
        "direction": {
          "additionalProperties": false,
          "description": "Only for an origin on a point (a vertex, a sketch point, the origin point or a construction or fixed point) or on an edge (a straight edge's middle, a circular edge's center): its z axis points along this geometry of the same component, a reference, so the frame turns when that geometry turns. The x axis is then the default for that z; frame_override applies after it",
          "properties": {
            "geometry": {
              "description": "Geometry with an axis or a plane, named as an origin's geometry is: a straight edge (from its start to its end), a circular edge, a sketch line, an origin, construction or fixed axis, a cylindrical, conical or toroidal face, or a planar face (its outward normal), an origin, construction or fixed plane or a joint origin (its normal); a point or a body is refused",
              "type": [
                "string",
                "object"
              ]
            },
            "reverse": {
              "default": false,
              "description": "The z axis points the other way",
              "type": "boolean"
            }
          },
          "required": [
            "geometry"
          ],
          "type": "object"
        },
        "frame_override": {
          "additionalProperties": false,
          "description": "The frame moved or turned: origin, z_axis, x_axis, shift ([x, y, z] each, all optional); relative: {origin, z_axis, x_axis, nearest} in the resolved frame's own axes instead (BUILD's parts on a plane or a face); thread_end: the threaded end of the other side stands in this hole or on this round end (its Gap)",
          "properties": {
            "origin": {
              "type": "array"
            },
            "relative": {
              "additionalProperties": false,
              "properties": {
                "nearest": {
                  "type": "boolean"
                },
                "origin": {
                  "type": "array"
                },
                "x_axis": {
                  "type": "array"
                },
                "z_axis": {
                  "type": "array"
                }
              },
              "type": "object"
            },
            "shift": {
              "type": "array"
            },
            "thread_end": {
              "type": "boolean"
            },
            "x_axis": {
              "type": "array"
            },
            "z_axis": {
              "type": "array"
            }
          },
          "type": "object"
        },
        "geometry": {
          "description": "The geometry the frame is on: an origin plane, axis or point (\"xy\", \"z\", \"origin\"), a construction feature (\"F5\"), or an object naming a face, edge or vertex of a body ({\"body\", \"face\"}), a sketch's curve or point ({\"sketch\", \"curve\"}, {\"sketch\", \"point\"}); model_reference {\"section\": \"Joints\"}",
          "type": [
            "string",
            "object"
          ]
        },
        "occurrence": {
          "default": "",
          "description": "The occurrence by a path from the joint's component, uids or names (\"O1/O4\", \"Arm:1\"); \"\" or left out: the component's own geometry",
          "type": "string"
        }
      },
      "required": [
        "geometry"
      ],
      "type": "object"
    },
    "angle": {
      "description": "An angle about the joint's z axis: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "b": {
      "additionalProperties": false,
      "description": "The second origin",
      "properties": {
        "direction": {
          "additionalProperties": false,
          "description": "Only for an origin on a point (a vertex, a sketch point, the origin point or a construction or fixed point) or on an edge (a straight edge's middle, a circular edge's center): its z axis points along this geometry of the same component, a reference, so the frame turns when that geometry turns. The x axis is then the default for that z; frame_override applies after it",
          "properties": {
            "geometry": {
              "description": "Geometry with an axis or a plane, named as an origin's geometry is: a straight edge (from its start to its end), a circular edge, a sketch line, an origin, construction or fixed axis, a cylindrical, conical or toroidal face, or a planar face (its outward normal), an origin, construction or fixed plane or a joint origin (its normal); a point or a body is refused",
              "type": [
                "string",
                "object"
              ]
            },
            "reverse": {
              "default": false,
              "description": "The z axis points the other way",
              "type": "boolean"
            }
          },
          "required": [
            "geometry"
          ],
          "type": "object"
        },
        "frame_override": {
          "additionalProperties": false,
          "description": "The frame moved or turned: origin, z_axis, x_axis, shift ([x, y, z] each, all optional); relative: {origin, z_axis, x_axis, nearest} in the resolved frame's own axes instead (BUILD's parts on a plane or a face); thread_end: the threaded end of the other side stands in this hole or on this round end (its Gap)",
          "properties": {
            "origin": {
              "type": "array"
            },
            "relative": {
              "additionalProperties": false,
              "properties": {
                "nearest": {
                  "type": "boolean"
                },
                "origin": {
                  "type": "array"
                },
                "x_axis": {
                  "type": "array"
                },
                "z_axis": {
                  "type": "array"
                }
              },
              "type": "object"
            },
            "shift": {
              "type": "array"
            },
            "thread_end": {
              "type": "boolean"
            },
            "x_axis": {
              "type": "array"
            },
            "z_axis": {
              "type": "array"
            }
          },
          "type": "object"
        },
        "geometry": {
          "description": "The geometry the frame is on: an origin plane, axis or point (\"xy\", \"z\", \"origin\"), a construction feature (\"F5\"), or an object naming a face, edge or vertex of a body ({\"body\", \"face\"}), a sketch's curve or point ({\"sketch\", \"curve\"}, {\"sketch\", \"point\"}); model_reference {\"section\": \"Joints\"}",
          "type": [
            "string",
            "object"
          ]
        },
        "occurrence": {
          "default": "",
          "description": "The occurrence by a path from the joint's component, uids or names (\"O1/O4\", \"Arm:1\"); \"\" or left out: the component's own geometry",
          "type": "string"
        }
      },
      "required": [
        "geometry"
      ],
      "type": "object"
    },
    "cmd": {
      "const": "add_joint"
    },
    "component": {
      "description": "The component (uid or name) it goes into; the active component when left out",
      "type": "string"
    },
    "flip": {
      "default": false,
      "description": "Flips the joint's z axis",
      "type": "boolean"
    },
    "gap": {
      "description": "Between two threaded ends (connection points with a thread): how far the outside thread's shoulder stays off the inside thread's rim, 0 or more; left out, the ends' default gap: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "kind": {
      "description": "The joint's kind: its free motions",
      "enum": [
        "rigid",
        "revolute",
        "slider",
        "cylindrical",
        "pin_slot",
        "planar",
        "ball"
      ],
      "type": "string"
    },
    "limits": {
      "description": "The free motions' limits, keyed by motion (tx, ty, tz: mm; rx, ry, rz: radians), each a number or an expression (\"30 deg\"): {\"min\", \"max\", \"rest\"} each, all optional",
      "propertyNames": {
        "enum": [
          "tx",
          "ty",
          "tz",
          "rx",
          "ry",
          "rz"
        ]
      },
      "type": "object"
    },
    "name": {
      "description": "Its name; default the next Joint<n>",
      "type": "string"
    },
    "name_by_kind": {
      "default": false,
      "description": "Without a name: named after its kind (Revolute1) instead of Joint<n>",
      "type": "boolean"
    },
    "offset": {
      "description": "An offset along the joint's z axis: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "offset_from": {
      "additionalProperties": false,
      "description": "What x_offset, y_offset and offset are measured from, each optional; without one an offset is the plain value along the joint's axis",
      "properties": {
        "offset": {
          "additionalProperties": false,
          "description": "offset measured from b to a along the joint's axis, where the joint places its frame (its free motions at 0): 0 keeps two faces flush whatever the parts' sizes",
          "properties": {
            "a": {
              "additionalProperties": false,
              "description": "On origin A's occurrence: a planar face, an origin, construction or fixed plane, a joint origin, a point, a circular edge (its center) or an axis square to offset's direction",
              "properties": {
                "geometry": {
                  "description": "The geometry the frame is on: an origin plane, axis or point (\"xy\", \"z\", \"origin\"), a construction feature (\"F5\"), or an object naming a face, edge or vertex of a body ({\"body\", \"face\"}), a sketch's curve or point ({\"sketch\", \"curve\"}, {\"sketch\", \"point\"}); model_reference {\"section\": \"Joints\"}",
                  "type": [
                    "string",
                    "object"
                  ]
                },
                "occurrence": {
                  "default": "",
                  "description": "The occurrence by a path from the joint's component, uids or names (\"O1/O4\", \"Arm:1\"); \"\" or left out: the component's own geometry",
                  "type": "string"
                }
              },
              "required": [
                "geometry"
              ],
              "type": "object"
            },
            "b": {
              "additionalProperties": false,
              "description": "On origin B's occurrence: a planar face, an origin, construction or fixed plane, a joint origin, a point, a circular edge (its center) or an axis square to offset's direction",
              "properties": {
                "geometry": {
                  "description": "The geometry the frame is on: an origin plane, axis or point (\"xy\", \"z\", \"origin\"), a construction feature (\"F5\"), or an object naming a face, edge or vertex of a body ({\"body\", \"face\"}), a sketch's curve or point ({\"sketch\", \"curve\"}, {\"sketch\", \"point\"}); model_reference {\"section\": \"Joints\"}",
                  "type": [
                    "string",
                    "object"
                  ]
                },
                "occurrence": {
                  "default": "",
                  "description": "The occurrence by a path from the joint's component, uids or names (\"O1/O4\", \"Arm:1\"); \"\" or left out: the component's own geometry",
                  "type": "string"
                }
              },
              "required": [
                "geometry"
              ],
              "type": "object"
            }
          },
          "required": [
            "a",
            "b"
          ],
          "type": "object"
        },
        "x_offset": {
          "additionalProperties": false,
          "description": "x_offset measured from b to a along the joint's axis, where the joint places its frame (its free motions at 0): 0 keeps two faces flush whatever the parts' sizes",
          "properties": {
            "a": {
              "additionalProperties": false,
              "description": "On origin A's occurrence: a planar face, an origin, construction or fixed plane, a joint origin, a point, a circular edge (its center) or an axis square to x_offset's direction",
              "properties": {
                "geometry": {
                  "description": "The geometry the frame is on: an origin plane, axis or point (\"xy\", \"z\", \"origin\"), a construction feature (\"F5\"), or an object naming a face, edge or vertex of a body ({\"body\", \"face\"}), a sketch's curve or point ({\"sketch\", \"curve\"}, {\"sketch\", \"point\"}); model_reference {\"section\": \"Joints\"}",
                  "type": [
                    "string",
                    "object"
                  ]
                },
                "occurrence": {
                  "default": "",
                  "description": "The occurrence by a path from the joint's component, uids or names (\"O1/O4\", \"Arm:1\"); \"\" or left out: the component's own geometry",
                  "type": "string"
                }
              },
              "required": [
                "geometry"
              ],
              "type": "object"
            },
            "b": {
              "additionalProperties": false,
              "description": "On origin B's occurrence: a planar face, an origin, construction or fixed plane, a joint origin, a point, a circular edge (its center) or an axis square to x_offset's direction",
              "properties": {
                "geometry": {
                  "description": "The geometry the frame is on: an origin plane, axis or point (\"xy\", \"z\", \"origin\"), a construction feature (\"F5\"), or an object naming a face, edge or vertex of a body ({\"body\", \"face\"}), a sketch's curve or point ({\"sketch\", \"curve\"}, {\"sketch\", \"point\"}); model_reference {\"section\": \"Joints\"}",
                  "type": [
                    "string",
                    "object"
                  ]
                },
                "occurrence": {
                  "default": "",
                  "description": "The occurrence by a path from the joint's component, uids or names (\"O1/O4\", \"Arm:1\"); \"\" or left out: the component's own geometry",
                  "type": "string"
                }
              },
              "required": [
                "geometry"
              ],
              "type": "object"
            }
          },
          "required": [
            "a",
            "b"
          ],
          "type": "object"
        },
        "y_offset": {
          "additionalProperties": false,
          "description": "y_offset measured from b to a along the joint's axis, where the joint places its frame (its free motions at 0): 0 keeps two faces flush whatever the parts' sizes",
          "properties": {
            "a": {
              "additionalProperties": false,
              "description": "On origin A's occurrence: a planar face, an origin, construction or fixed plane, a joint origin, a point, a circular edge (its center) or an axis square to y_offset's direction",
              "properties": {
                "geometry": {
                  "description": "The geometry the frame is on: an origin plane, axis or point (\"xy\", \"z\", \"origin\"), a construction feature (\"F5\"), or an object naming a face, edge or vertex of a body ({\"body\", \"face\"}), a sketch's curve or point ({\"sketch\", \"curve\"}, {\"sketch\", \"point\"}); model_reference {\"section\": \"Joints\"}",
                  "type": [
                    "string",
                    "object"
                  ]
                },
                "occurrence": {
                  "default": "",
                  "description": "The occurrence by a path from the joint's component, uids or names (\"O1/O4\", \"Arm:1\"); \"\" or left out: the component's own geometry",
                  "type": "string"
                }
              },
              "required": [
                "geometry"
              ],
              "type": "object"
            },
            "b": {
              "additionalProperties": false,
              "description": "On origin B's occurrence: a planar face, an origin, construction or fixed plane, a joint origin, a point, a circular edge (its center) or an axis square to y_offset's direction",
              "properties": {
                "geometry": {
                  "description": "The geometry the frame is on: an origin plane, axis or point (\"xy\", \"z\", \"origin\"), a construction feature (\"F5\"), or an object naming a face, edge or vertex of a body ({\"body\", \"face\"}), a sketch's curve or point ({\"sketch\", \"curve\"}, {\"sketch\", \"point\"}); model_reference {\"section\": \"Joints\"}",
                  "type": [
                    "string",
                    "object"
                  ]
                },
                "occurrence": {
                  "default": "",
                  "description": "The occurrence by a path from the joint's component, uids or names (\"O1/O4\", \"Arm:1\"); \"\" or left out: the component's own geometry",
                  "type": "string"
                }
              },
              "required": [
                "geometry"
              ],
              "type": "object"
            }
          },
          "required": [
            "a",
            "b"
          ],
          "type": "object"
        }
      },
      "type": "object"
    },
    "position": {
      "description": "The values the free motions are driven to, keyed by motion (tx, ty, tz: mm; rx, ry, rz: radians), each a number or an expression (\"30 deg\")",
      "propertyNames": {
        "enum": [
          "tx",
          "ty",
          "tz",
          "rx",
          "ry",
          "rz"
        ]
      },
      "type": "object"
    },
    "slide_axis": {
      "default": "z",
      "description": "A slider's axis in the joint's frame",
      "enum": [
        "x",
        "y",
        "z"
      ],
      "type": "string"
    },
    "start": {
      "description": "The motions' values where the joint starts, keyed by motion (tx, ty, tz: mm; rx, ry, rz: radians), each a number or an expression (\"30 deg\") (numbers only)",
      "propertyNames": {
        "enum": [
          "tx",
          "ty",
          "tz",
          "rx",
          "ry",
          "rz"
        ]
      },
      "type": "object"
    },
    "x_offset": {
      "description": "An offset along the joint's x axis as angle turns it: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "y_offset": {
      "description": "An offset along the joint's y axis as angle turns it: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "required": [
    "cmd",
    "kind",
    "a",
    "b"
  ],
  "title": "add_joint",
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

Joints > Joint commands and queries

| Command | Fields | Result |
|---|---|---|
| `add_joint` | `kind`, `slide_axis`, `a`, `b` ([origins](#joint-origins): `occurrence` by uids or names from the component, `geometry`, `direction`, `frame_override`), `x_offset`, `y_offset`, `offset`, `angle`, `flip`, `limits`, `position`, `start` (numbers: where the free motions start, as the definition's; `{"tz": 0, "rz": 0}` puts a cylindrical joint's origins together as the Joint command does), `offset_from` (per offset `{"a", "b"}`, origins as `a` and `b` take them: [Offsets measured from faces](#offsets-measured-from-faces)), `gap` (between two threaded ends: [Gap: joints of threaded ends](#gap-joints-of-threaded-ends)), `name` (default the next `Joint<n>`), `component` (uid or name; the active one when left out) | `uid`, `name`, `parameters` (created), `state`, `solved` |

### Joints > Joint origins

An origin is `{"occurrence": "O1/O4", "geometry": <reference>,
"direction": {...}, "frame_override": {...}}`. `occurrence` is a path of
occurrences from the joint's component (uids in definitions; `add_joint`
also takes names, `Arm:1/Pin:2`), empty or left out for the component's
own geometry (which never moves). `geometry` is a
[reference](core.md#references-to-geometry) to geometry of the component
the path ends in, resolved there:

| Geometry | Origin | z axis |
|---|---|---|
| planar face | its middle (`Kernel::face_plane`) | the outward normal |
| cylindrical or conical face | the axis point nearest to the face's middle | the axis (along its largest component) |
| toroidal face | the centre | the axis |
| spherical face | the centre | the component's z |
| circular edge | the centre | the axis (along its largest component) |
| straight edge | the middle | along the edge |
| vertex, sketch point, construction point, the origin, a fixed point | the point | the component's z |
| sketch circle or arc | the centre | the sketch's normal |
| sketch line, construction or origin axis, fixed axis | the start or the axis's origin | along it |
| origin plane, construction plane, joint origin, fixed plane | its origin | its normal (its x axis kept) |

#### Joints > Joint origins > Origins on a point aimed along a direction

A joint's origin on a point (a vertex, a sketch point, a construction
point, the origin point or a fixed point) resolves to the point with its
component's axes. Its `direction` turns that frame, so that a corner is
aimed along one of its edges without a joint origin feature in the part:

- `add_joint` and `add_as_built_joint` take `direction` in an origin; the
  `joint_frame` query takes `direction` beside `geometry`, so that a panel
  shows the turned frame before the joint exists; the `joints` query lists
  each side's `direction`.

#### Joints > Joint features > Joint feature: joint

- **`start`.** Per free motion of the kind, a number (mm, radians): where
  the motion is when the joint places its moving side, instead of the
  value nearest to where that side is. The application's Joint command
  writes 0 for every free motion of a new joint, so that the moving side
  goes where its origin meets the other at the offset and angle (a
  cylindrical joint's offset then moves it), and `drag_occurrence` writes
  the values a drag leaves its free motions at. Unused for a driven
  motion (its `position` or `rest`), for a joint that closes a loop (the
  solver iterates those from where the occurrences are) and when a later
  joint's solve places the joint again where it holds (it starts at the
  values it is at there); kept within the motion's limits. A joint
  without it (designs saved without it, imports, `add_joint` without it) keeps its
  free motions nearest to where the moving side is, so that its offset
  along a free slide only shifts the slide's value.

### Joints > Joint commands and queries

```json
{"cmd": "drive_joint", "joint": "Joint1", "values": {"rz": "crank_angle", "tz": null}}
{"cmd": "drive_joint", "joint": "Joint1", "occurrence": "Hinge:1", "values": {"rz": "90 deg"}}
{"cmd": "add_joint", "kind": "rigid",
 "a": {"occurrence": "Rail:1", "geometry": {"body": "F4.b0", "edge": "E{…|…}"}},
 "b": {"occurrence": "Base:1", "geometry": {"body": "F2.b0", "edge": "E{…|…}"}},
 "x_offset": 6, "y_offset": "4 mm", "offset": -30}
```

### Joints > The component that holds the picks

A joint, an as-built joint, a rigid group or a constraint set moves,
joins or holds only the units of its own component. Made in a
sub-assembly, it cannot place that sub-assembly in its parent; made in
the parent (`add_feature`'s or `add_joint`'s `component`), the same joint
moves the sub-assembly's occurrence whole, its own joints and rigid
groups kept ([What a joint moves in a
sub-assembly](#what-a-joint-moves-in-a-sub-assembly)). The `joint_holder`
query finds the lowest component that holds every pick, so that the
application can offer it (app/COMMANDS.md and app/COMMANDS-2.md, "The
component that holds the picks"):

| Query | Fields | Result |
|---|---|---|
| `joint_holder` | `occurrences` (two or more: each pick's occurrence path from the root, uids or names; `""` for the root's own geometry), `component` (the one compared with it; the active one when left out) | `component` (the holder's uid) and `name`, `path` (the occurrence path from the root that places it, uids; `""` for the root), `active` and `active_name` (the component compared), `relation`, `picks` (per pick, in order: `path` from the holder, `top` the holder's top-level occurrence it lies in, null for the holder's own geometry, `occurrence` its name, `name` its component's name, the holder's for its own geometry), with `inside` also `whole` (a component name) and `whole_occurrence`; `error` when no joint joins the picks even there; `editable`, `linked`, `linked_name` and `flexible` ([The holder in a linked design](#the-holder-in-a-linked-design)) |

- `relation`: `same` (the compared component is the holder), `inside`
  (it is placed under the pick of `whole_occurrence`: a joint made in it
  moves only its own parts, one made in the holder moves `whole` as a
  whole), `above` (it holds the holder: every pick lies in one of its
  top-level occurrences, which a joint made in it moves only whole) or
  `apart`.

- `error`, in words: every pick on one occurrence (`both picks are on
  Pin:1: a joint joins two different components`). A rigid group that
  joins both sides in the holder is not found here: the joint's recompute
  says so (`both sides move as one (a rigid group joins …)`).

- Refused: fewer than two picks, a path that does not lead from the root
  (`no occurrence Frame:1/X`).

```json
{"query": "joint_holder", "occurrences": ["Roller:1/Shaft:1", "Frame:1"]}
{"component": "C0", "name": "Root", "path": "", "active": "C1", "active_name": "Roller",
 "relation": "inside", "whole": "Roller", "whole_occurrence": "O1",
 "picks": [{"path": "O1/O2", "top": "O1", "occurrence": "Roller:1", "name": "Roller"},
           {"path": "O5", "top": "O5", "occurrence": "Frame:1", "name": "Frame"}]}
```

#### Joints > Joint drags > Return to the rest value on release

```json
{"cmd": "add_joint", "kind": "slider", "a": {"occurrence": "Plunger:1", "geometry": {"point": [0, 0, 0]}},
 "b": {"geometry": {"point": [0, 0, 0]}},
 "limits": {"tz": {"min": 0, "max": "40 mm", "rest": 0, "return_on_release": true}}}
```

### Joints > Joints in library designs

A library design whose parts are components joined by joints (a box
whose lid turns on a revolute hinge with limits, a folding stand, a
clamp) keeps its components and joints when it is inserted, so that its
hinge opens and closes in the design with Drive Joint and Animate Joint
and its limits hold. It is the mechanism of [A design linked with its
components](linked-designs.md#a-design-linked-with-its-components),
for library parts:

- **Script-built designs.** A library's generator makes such a design
  with commands alone, in a script (`run_script`, `mitcad-cli run`):
  `create_component` for each part (with its `transform`), the part's
  features while it is active, `activate_component` of `C0`,
  `ground_occurrence`, and `add_joint` with its `kind`, origins on the
  parts (`{"occurrence": "Lid:1", "geometry": {"point": [0, 0, 0]}}`) and
  `limits`; an `expect` of the `joints` query checks that it holds.

## Joints named after their type

A new Joint is named `Joint<n>` and a new Motion Link `MotionLink<n>`
unless the command asks for a name by type. `add_feature`, `add_joint` and `add_motion_link`
take **`name_by_kind`** (default false): without a `name`, a Joint is
named after its kind and a Motion Link after its coupling, with a number:

| Feature | Type | Word |
|---|---|---|
| Joint | `rigid`, `revolute`, `slider`, `cylindrical`, `pin_slot`, `planar`, `ball` | `Rigid`, `Revolute`, `Slider`, `Cylindrical`, `PinSlot`, `Planar`, `Ball` |
| Motion Link | `gear`, `rack_pinion`, `screw`, `ratio`, `cam` | `Gears`, `RackPinion`, `Screw`, `Ratio`, `Cam` |

```json
{"cmd": "add_joint", "kind": "revolute", "a": {"occurrence": "Arm:1", "geometry": "z"},
 "b": {"geometry": "z"}, "name_by_kind": true}
→ {"uid": "F12", "name": "Revolute1", …}
{"cmd": "edit_feature", "uid": "F12", "def": {"type": "joint", "kind": "rigid", …},
 "follow_kind": true}
```

Without the fields every name is as before: the CLI, scripts and saved
designs keep `Joint<n>` and `MotionLink<n>`. The application sends them
from Preferences › Assembly (app/COMMANDS.md, "Joints named after their
type"). A joint BUILD placed a part with keeps BUILD's
name `<part> on <target>`: a new BUILD joint named `Joint<n>` or by its
kind takes it, and a kind edit with `follow_kind` does not rename it.

## Offsets measured from faces

A joint's X Offset, Y Offset and Offset (`x_offset`, `y_offset`,
`offset`) are plain distances along the joint's axes. Each may instead be
measured between two references: `offset_from` gives, per
offset, a reference `a` on origin A's component and `b` on origin B's,
and the offset's value is then the distance from `b` to `a` along the
joint's axis of that offset. 0 mm keeps a face of each component flush,
and it stays flush when a component's size changes, a parameter or an
edit moving the faces:

```json
{"cmd": "add_joint", "kind": "rigid",
 "a": {"occurrence": "Box:1", "geometry": {"body": "F2.b0", "vertex": "V{…}"},
       "direction": {"geometry": {"body": "F2.b0", "face": "F2:bottom"}}},
 "b": {"occurrence": "Plate:1", "geometry": {"body": "F1.b0", "vertex": "V{…}"},
       "direction": {"geometry": {"body": "F1.b0", "face": "F1:top"}}},
 "x_offset": 0,
 "offset_from": {"x_offset": {"a": {"occurrence": "Box:1", "geometry": {"body": "F2.b0", "face": "F2:side3"}},
                              "b": {"occurrence": "Plate:1", "geometry": {"body": "F1.b0", "face": "F1:side3"}}}}}
```

## Gap: joints of threaded ends

- `add_joint`'s and the definition's `gap` (a value like `offset`, mm or an
  expression, 0 or more; 0 is shoulder against rim). Left out, the joint
  takes the outside end's default, else the inside end's, else 0, and
  follows it. `Gap must be 0 or more: at 0 the shoulder stands against the
  rim.`

## Motion study keys for a flexible occurrence

```json
{"cmd": "add_joint", "kind": "rigid", "flip": true,
 "a": {"occurrence": "Rod clevis:1", "geometry": "F31"}, "b": {"occurrence": "Cylinder:1/Rod:1", "geometry": "F27"}}
{"cmd": "add_motion_study", "name": "Out", "steps": 10,
 "keys": [{"joint": "Rod stroke", "occurrence": "Cylinder:1", "motion": "tz", "points": [[0, 0], [10, 80]]}]}
```

## Mount frames

So a part dropped in is joined later with `add_joint` by a frame as by
any joint origin (`"a": {"occurrence": "Lamp:1", "geometry": "F12"}`).
Paste New of a linked part copies its bodies only, not its frames.
