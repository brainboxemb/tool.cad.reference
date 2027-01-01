{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "build_place",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/build_place.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/build_place.json)

BUILD: profile assemblies \> Commands

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/build_place.json)

## Native command JSON Schema

Places a part: a profile on a side or an end of another, a mate on a frame, or the first part on a plane, point or face. Result: component, occurrence, name, part (its derived part, F7), mounts (its mount frames' names: F7:mount(end\_b) is part, :mount( and the name), features, joint, bound, adds, warnings, place; for a part cut to length axis (start, direction) and, when it was lifted to rest on its plane, lifted (distance in mm, direction) and a note. model\_reference \{"section": "BUILD: profile assemblies"\} (its Commands and Placement). Its reference: model\_reference \{"command": "build\_place"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "build_place" ` | Yes |  |  |
| ` part ` | ` object ` | Yes | The part: \{"source": "S\<n\>", "config"\} reuses a source of the design; \{"library", "component", "config"\} takes a component of a library installed in MitCad |  |
| ` along ` | ` object ` | No | A member along a straight edge, lying on a face beside it, or along one sketch line; the reference's Members along an edge |  |
| ` at ` | ` object ` | No | Where it goes; the fields are in the reference's Placement |  |
| ` both_ends ` | ` boolean ` | No | With connection: also where the other end meets a profile | default: ` true ` |
| ` connection ` | ` object ` | No | A library's connection made with the profile where its end meets another's slot (along sketch lines: at every joint); a place that cannot take it is named in the warnings and the profile is placed without it |  |
| ` flip ` | ` boolean ` | No | The other end first | default: ` false ` |
| ` grade ` | ` string ` | No | The part's own grade (a timber member's) |  |
| ` length ` | ` number \| string \| object ` | No | Its length; left out: the source's default: a value, or \{"bind": \{"occurrence", "geometry"\}, "mode": "face"/"centre"/"through", "add"\}, or to a picked face \{"mode": "to\_face", "face": \{"occurrence", "geometry"\}, "offset"\}, or in parallel the target's \{"match": "target"\}; geometry is a text ("xy", "F4" a plane or a joint origin) or an object: \{"mount": "F7:mount(end\_b)"\} a placed part's frame, \{"body": "F7.b0", "face": "F7:end\_b"\} a face, \{"body", "edge"\} an edge |  |
| ` lie ` | ` object ` | No | How a member by two points lies about its axis |  |
| ` limits ` | ` object ` | No | A part that slides on another (a carriage on its rail): its travel limits |  |
| ` lines ` | ` object ` | No | One member along each picked sketch line (\{"curves": \[sketch lines or sketches\], "chain", "align", "corners": "mitre" (default), "butt" or "none", "existing": true to join profiles placed earlier along lines of the same sketch too\}), the joints' conditions kept with them; the reference's Along sketch lines |  |
| ` mitre ` | ` object ` | No | A miter at the corner: \{"angle", "cut": "new"/"existing"/"shared"/"none"\} |  |
| ` name ` | ` string ` | No | Its name |  |
| ` parameters ` | ` object ` | No | Other source parameters by name: values or expressions |  |
| ` rotate ` | ` number \| string ` | No | Its turn about its axis: 0, 90, 180 or 270 deg: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` spacing ` | ` object ` | No | The member repeated as a spacing set; the reference's Spacing sets |  |
| ` tilt ` | ` number \| string ` | No | On a side: the lean along the host, -80 to 80 deg, positive towards its end B: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` to ` | ` object ` | No | A member by two points: where it ends (at.point its start); the reference's Members by two points |  |


### Structure: ` at `

- ` across ` — ` string `: In parallel: centered on the side picked, or on the slot picked or nearest point; default: ` "middle" `; enum: ` ["middle", "slot"] `
- ` direction ` — ` array ` of (` number `): On an end: the new part's axis; for the first part the axis it runs along (+Z); minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` from ` — ` string `: What offset is measured from on a side; default: ` "a" `; enum: ` ["a", "b", "middle", "gap"] `
- ` geometry ` — ` string \| object `: What was picked, a face or a frame of a placed part, or for the first part a plane, a point or a face; left out: grounded at point: a text ("xy", "F4" a plane or a joint origin) or an object: \{"mount": "F7:mount(end\_b)"\} a placed part's frame, \{"body": "F7.b0", "face": "F7:end\_b"\} a face, \{"body", "edge"\} an edge
- ` occurrence ` — ` string `: A path from the BUILD host (uids or names); "" for its own geometry
- ` offset ` — ` number \| string `: On a side: the offset from \`from\`; on a turned end: the new part's end from the target's outer side: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg")
- ` place ` — ` string `: A side or an end; auto: the pick decides; parallel: along the profile picked, a long face on its side (mitcad#2201); default: ` "auto" `; enum: ` ["auto", "side", "end", "parallel"] `
- ` point ` — ` array ` of (` number `): Where it was picked, in the host's coordinates, mm. A part that lies (its direction along the plane) rests on the point's plane: its axis is half its height above the point, which the answer's lifted and axis say. To have the axis at the point, give the point that much lower, or place it on a frame or by two points (to); minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` snap ` — ` number `: The app's least snap distance, mm

### Structure: ` connection `

- ` flip ` — ` boolean `: The other way round: the hole across the profile from its other side; default: ` false `
- ` id ` — ` string ` (required in this object): The connection's id, or a connector component's
- ` library ` — ` string `: The library that lists it
- ` mounted ` — ` boolean `: Ordered mounted in the profile (a quick connector): the cut list gives the profile's code for it; default: ` false `
- ` rev ` — ` string `: The library's version; left out: the newest on this computer
- ` standards_region ` — ` string `: Names it by the first standard of this region that its row has, kept with it; left out, or none of the region: the row's first standard. A part already placed keeps its own as long as it is of the same component; enum: ` ["international", "europe", "north_america", "japan", "korea", "china", "india"] `
- ` url ` — ` string `: The library's address

### Structure: ` limits `

- ` max ` — ` number \| string `: Max: the farthest, from end A; null or left out: flush with end B, following the rail's length: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg")
- ` min ` — ` number \| string `: Min: where its frame may slide to nearest the rail's end A, from end A; null or left out: flush with end A: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg")

### Structure: ` mitre `

- ` angle ` — ` number \| string `: The miter's angle: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg")
- ` cut ` — ` string `: default: ` "new" `; enum: ` ["new", "existing", "shared", "none"] `

### Structure: ` part `

- ` component ` — ` string `: The component's id in the library
- ` config ` — ` string `: Its configuration row (a size); left out: the source's default
- ` library ` — ` string `: The library's id (the installed\_libraries query)
- ` parameters ` — ` object `: Values of its options by name (expressions of the design's parameters); the command's own parameters win
- ` rev ` — ` string `: The library's version, a tag or a commit; left out: the newest installed
- ` section ` — ` object `: Alone, instead of source: a profile whose section is a closed region of a sketch of the design
    - ` region ` — ` string ` (required in this object): The region's key ("r\{c5,c6,c7,c8\}"), from the profiles query
    - ` sketch ` — ` string ` (required in this object): The sketch
- ` source ` — ` string `: A source of the design; pattern: ` "^S[0-9]+$" `
- ` standards_region ` — ` string `: Names it by the first standard of this region that its row has, kept with it; left out, or none of the region: the row's first standard. A part already placed keeps its own as long as it is of the same component; enum: ` ["international", "europe", "north_america", "japan", "korea", "china", "india"] `
- ` url ` — ` string `: The library's address; left out: any installed library of that id

### Upstream examples (not replay-verified)

```json
[
  {
    "at": {
      "point": [
        200,
        0,
        100
      ]
    },
    "cmd": "build_place",
    "part": {
      "config": "48x148",
      "source": "S1"
    }
  },
  {
    "at": {
      "from": "middle",
      "occurrence": "C3",
      "offset": 100,
      "place": "side"
    },
    "cmd": "build_place",
    "part": {
      "source": "S1"
    },
    "rotate": "90 deg"
  },
  {
    "at": {
      "direction": [
        1,
        0,
        0
      ],
      "point": [
        0,
        0,
        0
      ]
    },
    "cmd": "build_place",
    "length": 500,
    "part": {
      "component": "p30x30",
      "library": "example-profiles"
    }
  },
  {
    "cmd": "build_place",
    "lines": {
      "curves": [
        {
          "curve": "c3",
          "sketch": "F2"
        }
      ]
    },
    "part": {
      "section": {
        "region": "r{c5,c6,c7,c8}",
        "sketch": "F1"
      }
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Places a part: a profile on a side or an end of another, a mate on a frame, or the first part on a plane, point or face. Result: component, occurrence, name, part (its derived part, F7), mounts (its mount frames' names: F7:mount(end_b) is part, :mount( and the name), features, joint, bound, adds, warnings, place; for a part cut to length axis (start, direction) and, when it was lifted to rest on its plane, lifted (distance in mm, direction) and a note. model_reference {\"section\": \"BUILD: profile assemblies\"} (its Commands and Placement). Its reference: model_reference {\"command\": \"build_place\"}.",
  "examples": [
    {
      "at": {
        "point": [
          200,
          0,
          100
        ]
      },
      "cmd": "build_place",
      "part": {
        "config": "48x148",
        "source": "S1"
      }
    },
    {
      "at": {
        "from": "middle",
        "occurrence": "C3",
        "offset": 100,
        "place": "side"
      },
      "cmd": "build_place",
      "part": {
        "source": "S1"
      },
      "rotate": "90 deg"
    },
    {
      "at": {
        "direction": [
          1,
          0,
          0
        ],
        "point": [
          0,
          0,
          0
        ]
      },
      "cmd": "build_place",
      "length": 500,
      "part": {
        "component": "p30x30",
        "library": "example-profiles"
      }
    },
    {
      "cmd": "build_place",
      "lines": {
        "curves": [
          {
            "curve": "c3",
            "sketch": "F2"
          }
        ]
      },
      "part": {
        "section": {
          "region": "r{c5,c6,c7,c8}",
          "sketch": "F1"
        }
      }
    }
  ],
  "properties": {
    "along": {
      "description": "A member along a straight edge, lying on a face beside it, or along one sketch line; the reference's Members along an edge",
      "type": "object"
    },
    "at": {
      "additionalProperties": false,
      "description": "Where it goes; the fields are in the reference's Placement",
      "properties": {
        "across": {
          "default": "middle",
          "description": "In parallel: centered on the side picked, or on the slot picked or nearest point",
          "enum": [
            "middle",
            "slot"
          ],
          "type": "string"
        },
        "direction": {
          "description": "On an end: the new part's axis; for the first part the axis it runs along (+Z)",
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "from": {
          "default": "a",
          "description": "What offset is measured from on a side",
          "enum": [
            "a",
            "b",
            "middle",
            "gap"
          ],
          "type": "string"
        },
        "geometry": {
          "description": "What was picked, a face or a frame of a placed part, or for the first part a plane, a point or a face; left out: grounded at point: a text (\"xy\", \"F4\" a plane or a joint origin) or an object: {\"mount\": \"F7:mount(end_b)\"} a placed part's frame, {\"body\": \"F7.b0\", \"face\": \"F7:end_b\"} a face, {\"body\", \"edge\"} an edge",
          "type": [
            "string",
            "object"
          ]
        },
        "occurrence": {
          "description": "A path from the BUILD host (uids or names); \"\" for its own geometry",
          "type": "string"
        },
        "offset": {
          "description": "On a side: the offset from `from`; on a turned end: the new part's end from the target's outer side: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
          "type": [
            "number",
            "string"
          ]
        },
        "place": {
          "default": "auto",
          "description": "A side or an end; auto: the pick decides; parallel: along the profile picked, a long face on its side (mitcad#2201)",
          "enum": [
            "auto",
            "side",
            "end",
            "parallel"
          ],
          "type": "string"
        },
        "point": {
          "description": "Where it was picked, in the host's coordinates, mm. A part that lies (its direction along the plane) rests on the point's plane: its axis is half its height above the point, which the answer's lifted and axis say. To have the axis at the point, give the point that much lower, or place it on a frame or by two points (to)",
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "snap": {
          "description": "The app's least snap distance, mm",
          "type": "number"
        }
      },
      "type": "object"
    },
    "both_ends": {
      "default": true,
      "description": "With connection: also where the other end meets a profile",
      "type": "boolean"
    },
    "cmd": {
      "const": "build_place"
    },
    "connection": {
      "additionalProperties": false,
      "description": "A library's connection made with the profile where its end meets another's slot (along sketch lines: at every joint); a place that cannot take it is named in the warnings and the profile is placed without it",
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
      "type": "object"
    },
    "flip": {
      "default": false,
      "description": "The other end first",
      "type": "boolean"
    },
    "grade": {
      "description": "The part's own grade (a timber member's)",
      "type": "string"
    },
    "length": {
      "description": "Its length; left out: the source's default: a value, or {\"bind\": {\"occurrence\", \"geometry\"}, \"mode\": \"face\"/\"centre\"/\"through\", \"add\"}, or to a picked face {\"mode\": \"to_face\", \"face\": {\"occurrence\", \"geometry\"}, \"offset\"}, or in parallel the target's {\"match\": \"target\"}; geometry is a text (\"xy\", \"F4\" a plane or a joint origin) or an object: {\"mount\": \"F7:mount(end_b)\"} a placed part's frame, {\"body\": \"F7.b0\", \"face\": \"F7:end_b\"} a face, {\"body\", \"edge\"} an edge",
      "type": [
        "number",
        "string",
        "object"
      ]
    },
    "lie": {
      "description": "How a member by two points lies about its axis",
      "type": "object"
    },
    "limits": {
      "additionalProperties": false,
      "description": "A part that slides on another (a carriage on its rail): its travel limits",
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
    "lines": {
      "description": "One member along each picked sketch line ({\"curves\": [sketch lines or sketches], \"chain\", \"align\", \"corners\": \"mitre\" (default), \"butt\" or \"none\", \"existing\": true to join profiles placed earlier along lines of the same sketch too}), the joints' conditions kept with them; the reference's Along sketch lines",
      "type": "object"
    },
    "mitre": {
      "additionalProperties": false,
      "description": "A miter at the corner: {\"angle\", \"cut\": \"new\"/\"existing\"/\"shared\"/\"none\"}",
      "properties": {
        "angle": {
          "description": "The miter's angle: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
          "type": [
            "number",
            "string"
          ]
        },
        "cut": {
          "default": "new",
          "enum": [
            "new",
            "existing",
            "shared",
            "none"
          ],
          "type": "string"
        }
      },
      "type": "object"
    },
    "name": {
      "description": "Its name",
      "type": "string"
    },
    "parameters": {
      "description": "Other source parameters by name: values or expressions",
      "type": "object"
    },
    "part": {
      "additionalProperties": false,
      "description": "The part: {\"source\": \"S<n>\", \"config\"} reuses a source of the design; {\"library\", \"component\", \"config\"} takes a component of a library installed in MitCad",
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
        "section": {
          "additionalProperties": false,
          "description": "Alone, instead of source: a profile whose section is a closed region of a sketch of the design",
          "properties": {
            "region": {
              "description": "The region's key (\"r{c5,c6,c7,c8}\"), from the profiles query",
              "type": "string"
            },
            "sketch": {
              "description": "The sketch",
              "type": "string"
            }
          },
          "required": [
            "sketch",
            "region"
          ],
          "type": "object"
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
      "description": "Its turn about its axis: 0, 90, 180 or 270 deg: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "spacing": {
      "description": "The member repeated as a spacing set; the reference's Spacing sets",
      "type": "object"
    },
    "tilt": {
      "description": "On a side: the lean along the host, -80 to 80 deg, positive towards its end B: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "to": {
      "description": "A member by two points: where it ends (at.point its start); the reference's Members by two points",
      "type": "object"
    }
  },
  "required": [
    "cmd",
    "part"
  ],
  "title": "build_place",
  "type": "object",
  "x-mitcad-restrictions": [
    "MCP runs it with part.source, a source the design has (\"S1\": the library_parts query lists them), with part.library and part.component, a component of a library installed in MitCad (the installed_libraries query lists them; read from this computer, never fetched), or with part.section, a closed region of a sketch of the design, without spacing.fastener beside it; a library that is not installed is refused: install it in MitCad first.",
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
| `build_place` | `part` (`{"library", "url", "rev", "component", "config", "parameters"}`, or `{"source": "S1", "config", "parameters"}` to reuse a source, or `{"section": {"sketch", "region"}}`, a sketch's closed region as the section, [A sketch's region as a profile's section](#a-sketchs-region-as-a-profiles-section); `part.parameters`, {option: expression}, beside `part.config`: the command's own `parameters` win for a name in both, and the cut length is `length`'s; an option of a closed table in either chooses its row as `config` does, and values no row has together are refused), `at` (below: where it goes; `at.place` `parallel`: [Profiles in parallel](#profiles-in-parallel)), `rotate` (an angle: 0, 90, 180 or 270 deg on a part's side or end, any angle on a plane or a face; a number is radians), `flip` (true: the other end first), `length` (a value, or `{"bind": {"occurrence", "geometry"}, "mode": "face"/"centre"/"through", "add"}`, or to a picked face `{"mode": "to_face", "face": {"occurrence", "geometry"}, "offset"}`, [Length to a face](#length-to-a-face), or `{"match": "target"}` in parallel; left out: the source's default), `mitre` (`{"angle", "cut": "new"/"existing"/"shared"/"none"}`; left out: none on a square corner, `shared` on a corner at another angle at offset 0; every cut keeps the lengths as long points and a shared one makes the outer corners meet; *Mitres* below), `tilt` (on a side: an angle from -80 to 80 deg, positive towards the target's end B; *Tilt* below), `parameters` (other source parameters), `name`, `limits` (a part that slides on another, a carriage on its rail: `{"min", "max"}`, lengths from the target's end A to the part's frame, each left out or null for its default; refused for another part; [Drags and travel limits](#drags-and-travel-limits)), `to` and `lie` (a member by two points, [Members by two points](#members-by-two-points)), `along` (a member along an edge, [Members along an edge](#members-along-an-edge)), `lines` (a member along each sketch line, [Along sketch lines](#along-sketch-lines)), `spacing` (a set of members, with `spacing.fastener` and `spacing.fastener_count`: [Spacing sets](#spacing-sets), [BUILD: choosing and swapping fasteners](#build-choosing-and-swapping-fasteners)), `grade` (a member's own grade, [Lists](#lists)), `connection` and `both_ends` (how it is joined to the profile it meets, [Connections](#connections)) | `component`, `occurrence`, `name`, `features` (everything it added), `joint`, `bound`, `adds`, `warnings`, `part` and `mounts` (its derived part and that part's mount frames), `axis` and for a lying part `lifted` and `note` ([What a placing answers of the part](#what-a-placing-answers-of-the-part)), `place` (`side`, `end`, `frame`, `geometry`, `grounded`, `points`, `edge` or `lines`); a set adds `set`, `count` and `fasteners`, sketch lines `members`, `count` and `frame` ([A frame along sketch lines](#a-frame-along-sketch-lines)); undo step `Place <designation>` (a set's `Place <designation> x<count>`, sketch lines' `Place <part> along sketch lines: <n>`) |

## Options of inserted components

**What options add to other commands and queries.** These are described
in their own entries; with options they take or give (`insert_component`'s `parameters`, `config`, `moves`, `refused` and `reused`: [Component commands and queries](assemblies.md#component-commands-and-queries)):

| Elsewhere | With options |
|---|---|
| `update_library_parts` | a part with options: its `rev` and `config` as for other parts, which can be in the same command; `changes` |
| `build_place` | `part.parameters` ({option: expression}) beside `part.config`; the command's own `parameters` win for a name in both, and the cut length is `length`'s ([BUILD's commands](build.md#commands)) |
| `form` | with `component` (or `occurrence`): the source's form in the component's values, a bound field `driven` with `bound` and `parameter`; `parameters`, `config`, `row`, `designation`, `error`, `variants`. With `library` and `values` (as `insert_component`'s `parameters`): the form before it is inserted, with `moves`, `refused`, `library`, `rev`, `component`; nothing changes |
| `components` | `has_options` ([Which components have options](#which-components-have-options)); a component whose source keeps values per occurrence: `per_occurrence` ({parameter: text}); one with variants: `variants` (`name`, the Browser entry's; `components`, the family in the design's order) |
| `library_parts`, `parts_list` | a component with options has `options`: `part`, `source`, `config`, `parameters` (its values as written: the part's own expression, or the name of the design's parameter), `row`, `designation`, `error` (the rule a bound value breaks, or why the source cannot be made; null) and `options` (as the `configure` query's). `parts_list` counts components with options in one row by source, values (per-occurrence ones left out) and designation |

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

### BUILD: profile assemblies > Commands

**Tilt.** A profile on a side can lean along its host: a
brace. `tilt` (an angle, `build_place`, `build_preview`, `build_edit`;
0 or left out: square) leans it in the plane of the host's axis and the
side's normal, positive towards the host's end B, negative towards end A,
never across the slot. It is from -80° up to 80°; more is refused (`the
tilt is 85 degrees; it is from -80 up to 80`). Only a part on a side
tilts (a profile standing on the slot with an end); on an end its
direction turns it, and a tilted part takes no `mitre`.

**Refusals.** The command changes nothing when:

- the role cannot go there (a panel, a connector or a fastener through
  `build_place`: they have `build_panel`, `build_connect` and their
  connector);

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

- `build_place`, `build_connect`, `build_panel` and `build_swap_fasteners`
  with `part.source` (a source already in the design) need no library and
  are class `model`, which the MCP server allows
  (`classes::command_class_with`, which looks at the fields).
  `build_place` with `part.section` (a sketch's region) is class `model`
  too, but not with a `spacing.fastener`, which is read from a library.
  `build_connect` with `joint` (no `part`) is class `model` too.

### BUILD: profile assemblies > Length to a face

```json
{"cmd": "build_place", "part": {"source": "S1"}, "at": {"point": [200, 0, 100]},
 "length": {"mode": "to_face",
            "face": {"occurrence": "O1", "geometry": {"body": "F2.b0", "face": "F2:end_b"}},
            "offset": 10}}
```

### BUILD: profile assemblies > Along sketch lines

```json
{"cmd": "build_place", "part": {"source": "S1"},
 "lines": {"occurrence": "",
           "curves": [{"sketch": "F1", "curve": "c5"}, {"sketch": "F1", "curve": "c6"}],
           "chain": false, "align": "center", "corners": "mitre"},
 "rotate": "90 deg", "flip": false}
```

- `curves` are sketch lines (`{"sketch", "curve"}`), curves of one sketch
  (`{"sketch", "curves"}`) or whole sketches (`{"sketch"}`: its lines that
  are no construction, no reference geometry and no axis), of a planar
  sketch or a 3D sketch; `occurrence` the path from the BUILD host to the
  component they are in (empty: the host's own). Another component's lines
  are taken where that occurrence shows them, inside a flexible one too, and
  the members follow them there, when that component's sketch changes and
  when the occurrence moves. All the lines are of that one component: a
  sketch of another one is refused, by `build_preview` in the same words as
  by `build_place` (`the line or edge is in another component than the place
  it was picked in`). `chain` adds the
  straight lines of the same sketches joined end to end to the picked
  ones, over and over. Each line is taken once.

### BUILD: profile assemblies > Profiles in parallel

`build_place` with `at.place` `parallel` lays a profile (a part cut to
length) along a target profile: their length axes parallel, a long face of
the new profile against the outer plane of the target's side picked, so
that it rests across the slot opening. The side may be above, below or
beside the target: it is the one of the face picked (`at.geometry` a side
face of the target, `at.point` where on it) or of the side frame picked (a
slot frame, a member's face frame or a side's middle `side_x+`). An end
face is refused.

```json
{"cmd": "build_place", "part": {"source": "S2"},
 "at": {"occurrence": "O1", "geometry": {"body": "F3.b0", "face": "F3:part(F2:side(c2))"},
        "point": [3, 10, 120], "place": "parallel",
        "across": "middle", "from": "a", "offset": 0},
 "rotate": "0 deg"}
```

### BUILD: profile assemblies > Drags and travel limits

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

### BUILD: profile assemblies > A part's automatic name

A placed BUILD part is named after its designation (`Profile 30x30 B8
L=1000`, the library's pattern with the part's values; a second part of
the same designation `… L=1000 (1)`, as a free component name). The name
follows the designation while it is automatic:

- **Automatic** is a name equal to the designation it came from, or that
  with the ` (k)` suffix a free name adds. The record keeps that
  designation (`named_after`, set at placement and at each automatic
  rename); in a design saved without it, a name equal to the part's
  designation before the change (or with the suffix) counts as automatic.
  A name given at placement (`build_place`'s `name`), or set later
  (`rename_component`), is the user's and never changes.

#### BUILD: profile assemblies > A part's automatic name > The standard a part is named by

A size can have a standard of several regions (`ISO 4014` and `JIS B 1180`;
the rows' `standards`, [docs/libraries.md](../../../../docs/libraries.md#standards-and-suppliers-of-rows)).
`standards_region` says by which of them a new part is named:

```json
{"cmd": "build_place", "at": {"point": [0, 0, 0]}, "length": 600,
 "part": {"library": "mitcad-parts", "component": "hss-rect-a500", "config": "4x2x3/16",
          "standards_region": "japan"}}
```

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

```json
{"cmd": "build_place", "part": {"source": "S1", "config": "48x148"},
 "at": {"occurrence": "", "geometry": "xy", "point": [0, 0, 0]},
 "to": {"point": [3000, 0, 0]}, "lie": "edge"}
```

- `at.point` is the start and `to.point` the end, both in the BUILD
  host's coordinates. The member runs from start to end (end A at the
  start, unless `flip`). Without `length` its length is the distance; a
  `length` (a value or a `bind`) replaces it.

- `at.geometry` (optional) is what the member lies on: a plane (`"xy"`),
  a planar face, or a face frame or side face of a member (with `at.occurrence`).
  The member lies on that plane: its axis is lifted off it by half the
  section across it, and it is held to it by a `rigid` joint whose
  `frame_override` gives the start and the axes (so it follows a member
  it lies on). Without `at.geometry` it is grounded, its axis through the
  two points.

- `lie` turns it about its axis: `flat` (the default), the section's
  smaller dimension across the plane it lies on (without a plane: along
  the host's +Z, its "up"); `edge`, the larger one. On a plane the side
  that faces it lies on it. A member standing square to the plane (a
  post) stands centred on the start, its X along the host's X. `rotate`
  (quarter turns) turns it further.

- **A point and a direction** (the app's Timber tool: a click, then a
  typed or auto length): with `length`, `to.point` gives only
  the direction. A value runs the member that long from the start; a
  `bind` (`mode` `face`, `centre`, `through`, `add`) binds it to what the
  ray from its start along the direction meets, as on a side: its
  `bound_length` starts at the plane it lies on (the host's origin when
  grounded), shifted to the start, so the length follows the target.

- The answer's `place` is `points`. `build_preview` answers as for any
  placing (`frame`, `length`, `box`). Without `length` its `length.value`
  is the points' distance (as placed), and `length.target` names what the
  ray from the start towards `to.point` meets first, the target an auto
  length binds to (null when nothing is in the way).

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

```json
{"cmd": "build_place", "part": {"source": "S1", "config": "28x45"},
 "along": {"occurrence": "",
           "edge": {"body": "F1.b0", "edge": "E{F1:side0|F1:top}"},
           "face": {"body": "F1.b0", "face": "F1:top"},
           "inset": 10, "start": 50, "end": 20, "lift": 5},
 "lie": "flat"}
```

- `occurrence` is the path from the BUILD host to the component the edge
  and the face are in (empty: the host's own bodies); `edge` a straight
  edge and `face` the planar face the member lies on, which decides the
  side of the edge it is on. The edge is taken onto the face's plane.

- The member runs the edge from end to end, its side flush with the edge
  and its underside on the face. The offsets are values (numbers in mm or
  expressions), 0 when left out: `inset` across the face away from the
  edge (negative out over it), `start` and `end` along the edge at each
  end (positive shortens, negative runs past the end), `lift` off the face
  along its normal.

- The edge's **start** is the end from which, looking along the edge with
  the face's normal up, the face lies on the left (the edge frame's start,
  below); `start` is measured from it.

- `lie` turns it about its axis as for a member by two points: `flat`
  (the default) puts the section's smaller dimension up, `edge` the larger
  one. `rotate`, `to`, `length`, `spacing`, `mitre`, `tilt` and
  `at.geometry` are refused with it: the edge and its offsets give the
  member's place and length.

- It is placed **associatively**: an `edge_frame` feature (below) keeps
  the edge, the face and the offsets, before the member's derived part;
  the member's `bound_length` runs from the frame `start` along z to the
  plane of the frame `end` (its length is the edge's less `start` and
  `end`), and its `rigid` joint (flipped) is between its `end_a` frame and
  `start`, shifted by half its section so that it lies flush. So a change
  of the body the edge is on (its length, width or thickness) moves and
  resizes the member on recompute, the offsets kept. The edge frame is in
  the component record's `adds`, so `build_remove` takes it with the
  member.

- A curved edge is refused (`the edge is curved: a member along an edge
  needs a straight edge`), as are a face that is not flat, an edge that
  does not run along the face and offsets that leave nothing of the edge;
  the messages name no edge or face (the place is painted). After it is
  placed, a lost edge or face fails the edge frame in words, as other
  features' lost references do, and the member keeps its last length.

- The answer's `place` is `edge`. `build_preview` with `along` answers as
  for any placing (`frame`, `length.value` the run's length, `box`).

- `build_parts` gives such a member `along`: `{"feature", "joint",
  "lie"}`, its edge frame (whose definition has the edge, the face and the
  offsets), its joint and how it lies (`flat` or `edge`); null for other
  parts.

- **Along a sketch line** (*Along sketch lines*): `edge` may
  be a sketch line (`{"sketch", "curve"}`) with no `face`; the member
  follows the line, sits on it as `align` says (`center` by default) and
  is turned by `rotate` (quarter turns) and run the other way by `flip`;
  `lie` is refused with it, and `align` along a body's edge.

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

`build_place` with `spacing` places a member and repeats it: studs,
joists, rafters (a centre distance), deck boards, fence boards and
cladding (a board row: a gap).

```json
{"cmd": "build_place", "part": {"source": "S1", "config": "48x198"},
 "at": {"occurrence": "O3", "geometry": {"mount": "F9:mount(face_yn)"}},
 "length": {"bind": {"occurrence": "O4", "geometry": {"mount": "F12:mount(face_yp)"}}},
 "spacing": {"mode": "centre", "distance": 400}}
```

`spacing` is `{"mode", "distance", "count", "from", "to", "along",
"length", "fit"}`:

### BUILD: timber construction > Lists

Timber adds to the other answers (the cut list's timber rows: [The cut list](#the-cut-list)):

- `build_place`, `build_edit` take `grade` (text; null clears): the
  part's own grade, else its row's `material.grade`.

### BUILD: timber construction > Profiled boards

Tongue and groove boards, shiplap and feather-edge cladding and deck boards
(`build/profiled.rs`, tests `build/profiled_tests.rs`) are
timber members with a `board` block (docs/libraries.md, *Timber parts*):

- **Against another board.** `build_place` with `at.geometry` a board's
  `tongue` frame mates the new board's `groove` there (its `tongue` in a
  `groove` frame): a `rigid` joint, flipped, so the new board lies beside
  it the cover width on, tongue into groove, its ends level (its length as
  `length` gives). The profiles must match: both boards of one `profile`
  and thickness, with the same tongue (length and thickness) or overlap
  within 0.01 mm; otherwise refused (`the profiles do not match: the
  tongues of <new> and <target> differ`). The answer's `place` is `frame`.

### BUILD: timber construction > Frames of members

Three rules for frames of members (code `build/place.rs`; tests
`build/close_tests.rs`):

- **A member on the ground lies flat or on edge.** `build_place`'s `lie`
  (*Members by two points*) also turns a member placed on the ground
  along `at.direction`: on a plane or a face (the plane's normal is "up")
  or grounded (the host's +Z): `flat` puts the section's smaller dimension
  across the plane, `edge` the larger one. A member standing square to the
  plane keeps its X along the host's X. Without `lie` (Profile) the
  placement is a profile's.

## BUILD: choosing and swapping fasteners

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

## A frame along sketch lines

The members one `build_place` with `lines` makes ([Along sketch
lines](#along-sketch-lines)) are one frame: one component,
one timeline group, one edit for their part and size, one removal.

```json
{"cmd": "build_place", "part": {"source": "S1"}, "lines": {"curves": [{"sketch": "F1"}]}}
{"cmd": "build_edit", "component": "C3", "set": true, "config": "50x50x4"}
{"cmd": "build_edit", "component": "C1", "part": {"source": "S2"}, "config": "60x40x3"}
{"cmd": "build_remove", "component": "C3", "set": true}
```

- **The answer.** `build_place` adds `frame`: `name`, `lead` (its first
  member, whose record keeps the frame), `component` and `occurrence`
  (its own component and that component's occurrence in the host) and
  `group` (null when not grouped). The undo step stays `Place <part>
  along sketch lines: <n>`.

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

- **Its corners.** `corners` (`mitre`, `butt` or `none`, as
  `build_place`'s `lines.corners`) in that edit, alone or with a swap,
  treats every joint of the frame anew in the same undo step, as a
  placing with those corners treats it: the joints the members keep with
  one another now are left square first (an end joined to a profile outside
  the frame keeps that joint, and `framing.corners` does not count it), then each L mitered or butted (the member of
  the line picked first running through), each T's stem to the near side
  and three or more ends at a point as the placing does, `none` leaving
  every end as drawn; after a swap, at the new size. The treatment is
  recorded with the frame (the lead's `framing.lines.corners`). Without
  `corners` the joints stay as they are, also ones changed one by one
  with `joint`. The lead's `build_parts` row says how the joints are
  treated now in `framing.corners`: `mitre`, `butt` or `none` when every
  joint is as that treatment makes it, `custom` when they are mixed or
  changed one by one. `corners` on one member without `set`, or on a
  part in no such frame, is refused in words (`joint` changes one
  joint). What the treatment cannot make is said in the answer's
  `warnings`, in the placing's words: a miter of members
  that do not meet in a corner, two members stopping at three or more
  ends that would still overlap (their ends left square); the list is
  left out when there is none. Profile Frame shows them in its panel
  while it previews and in the status bar after Change, as Profile
  shows a placing's.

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

## Connections

- **`build_place`** with `connection` makes the connection in the same undo
  step as the profile, where the profile's end meets another's slot. With
  `both_ends` (default true) its other end gets it too, when that meets a
  profile. With `lines` every joint of the frame gets it. The answer adds
  `connections` (the component that leads each: the connector, or the screw
  of one without a connector), `other_end` (whether the other end meets a
  profile) and `notices`. A connection that does not go there is no refusal:
  the profile is placed, and `warnings` say why it was left out.

- **`build_preview`** of `build_place`'s fields adds `meets`: what a
  connection is chosen by, as a junction of `build_junctions` has it (`kind`,
  `systems`, `a` and `b` with `part`, the library component, and `bores`, the
  core bores' diameters), or null where the profile meets none. With
  `connection` it adds `connection`: `count`, `parts` (`{name, frame}`),
  `holes` (`{component, at, direction, diameter, depth, thread, place}` in the
  design's coordinates), `warnings`, `notices`, `other_end` and `problem` (why
  it is refused, in words, else null). A preview of `build_connect`'s fields
  has the same `connection`. It is made on a copy of the design, so it shows
  what the command makes; the parts' bodies are in `analysis_shape`.

```json
{"cmd": "build_place", "part": {"source": "S1"}, "length": "200 mm",
 "at": {"occurrence": "O1", "geometry": {"mount": "F1:mount(slot_x+_1)"}, "offset": 0},
 "connection": {"library": "mitcad-parts", "id": "direct-i5"}, "both_ends": true}
{"cmd": "build_connect", "junction": "C3:end_a|C1:slot_x+_1", "junctions": ["C3:end_b|C2:slot_x-_1"],
 "connection": {"library": "mitcad-parts", "id": "standard-i5"}, "replace": true}
{"cmd": "build_connect", "junction": "C3:end_a|C1:slot_x+_1", "disconnect": true}
```

**What is made.** One connection for each core bore of the end that lies on a
slot of the other profile. The screw is on the bore's axis and the connector's
body is held in the slot. The holes are Hole features of the two profiles and
follow their parts: one into an end or across the profile stands on that end's
mount frame; one through the other profile stands on the screw's axis. The
thread into an end can be a Thread feature instead ("A thread on the core
bore", below). The
leading component's record keeps the connection's definition and the holes. A
hole that two connections share stays until both are gone.

## Another part for placed profiles

`build_edit` with `part` makes placed profiles from another library part in
their places, one (`component`) or several at once (`components`), whatever
way they were placed:

- **Fields.** `part` is as `build_place`'s. `components` stands beside
  `component`, never with it, and takes `part`, `config` and `parameters`
  for all of them (without `part`: another row or other values of the parts
  they are made from). Any other field goes on one `component`; there it is
  edited after the part, in the same step.

## What a placing answers of the part

The answers of `build_place`, `build_connect` and `build_panel` have `part`,
the uid of the derived part, and `mounts`, the names of its mount frames, so
that the next command can name them. In one command array a reference inside
a text does it ([core.md](core.md), *References within a command
array*):

```json
[{"cmd": "build_place", "as": "a", "part": {"source": "S1"}, "at": {"point": [0, 0, 0]}, "length": 600},
 {"cmd": "build_place", "part": {"source": "S1"}, "length": 300,
  "at": {"occurrence": {"ref": "a.occurrence"}, "direction": [1, 0, 0],
         "geometry": {"mount": {"ref": "<a.part>:mount(end_b)"}}}}]
```

A placing that is cut to length, and its `build_preview`, also have `axis`
(`{start, direction}`: the end that was placed and the way into the part)
in the Build host's coordinates, as `at.point` is. A part **lying** on a
plane or a face rests on it: `at.point` is on the plane, and the part's axis
above it by half its section. Then `lifted` (`{distance, direction}`, mm)
and `note`, in words, say so. To have the axis at a point, give the point
that much lower.

## Joining profiles placed earlier

`build_place` with `lines` and `existing: true` ([Along sketch
lines](#along-sketch-lines); code `core/model-build/src/line_join.rs`)
joins the new members to the ones placed earlier along lines of the same
sketch, in the same occurrence of it, as `corners` says. So a rail placed
first and its uprights placed later meet as if their lines were picked
together, each member with its own section, alignment, turn and direction.

```json
{"cmd": "build_place", "part": {"source": "S1"},
 "lines": {"curves": [{"sketch": "F1", "curve": "c4"}], "corners": "butt", "existing": true}}
```

## Simulation: BUILD joints, shells and members

BUILD joints, sheet metal shells and member diagrams (after
[beams, shells and mixed models](#simulation-beams-shells-and-mixed-models);
`core/model/src/simulation/structural.rs`,
`core/model/src/document/simulation_joints.rs`, the solver's `structure`
and `structural_results` modules). What changes from that section:

- **Connections from BUILD's joints.** A study body of a BUILD part placed
  by a joint (`build_place`'s `joint`) and a study body of the part it is
  placed on are joined as the joint leaves them free: no motion free (each
  driven to its value, as BUILD places its parts) is **rigid**, turns only
  **pinned**, a slide **sliding**. A joint of two members acts on the
  placed member's end where it meets the other member, else on the other's
  end where it meets the placed one's side; a joint of a member and a
  shell or a solid on the member's end nearest that body. The end is then
  pinned or rigid as its joint says, whatever the member's `pinned`;
  `pinned` sets the ends at no joint (it applied to both ends before). A
  sliding joint at a member is refused: "joint Rigid2 lets Tube:2 slide on
  the part it is joined to: a beam is joined rigidly or pinned only". The
  joints are part of the results' key, so moving a part or changing its
  joint makes the results old.
