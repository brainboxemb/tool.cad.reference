{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "build_place",
  "type": "reference",
  "url": "/mitcad/0.79.0/commands/build_place.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.79.0/commands/build_place.json)

Options of inserted components

[Schema-only JSON](../../../../mitcad/0.79.0/schemas/build_place.json)

## Native command JSON Schema

Places a part: a profile on a side or an end of another, a mate on a frame, or the first part on a plane, point or face. Result: component, occurrence, name, features, joint, bound, adds, warnings, place. model\_reference \{"section": "BUILD: profile assemblies"\} (its Commands and Placement). Its reference: model\_reference \{"command": "build\_place"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "build_place" ` | Yes |  |  |
| ` part ` | ` object ` | Yes | The part: \{"source": "S\<n\>", "config"\} reuses a source of the design (a library part is \{"library", "url", "rev", "component", "config"\}, which MCP refuses) |  |
| ` along ` | ` object ` | No | A member along a straight edge, lying on a face beside it, or along one sketch line; the reference's Members along an edge |  |
| ` at ` | ` object ` | No | Where it goes; the fields are in the reference's Placement |  |
| ` flip ` | ` boolean ` | No | The other end first | default: ` false ` |
| ` grade ` | ` string ` | No | The part's own grade (a timber member's) |  |
| ` length ` | ` number \| string \| object ` | No | Its length; left out: the source's default: a value, or \{"bind": \{"occurrence", "geometry"\}, "mode": "face"/"centre"/"through", "add"\}, or to a picked face \{"mode": "to\_face", "face": \{"occurrence", "geometry"\}, "offset"\}, or in parallel the target's \{"match": "target"\} |  |
| ` lie ` | ` object ` | No | How a member by two points lies about its axis |  |
| ` limits ` | ` object ` | No | A part that slides on another (a carriage on its rail): its travel limits |  |
| ` lines ` | ` object ` | No | One member along each picked sketch line (\{"curves": \[sketch lines or sketches\], "chain", "align", "corners": "mitre" (default), "butt" or "none"\}), the joints' conditions kept with them; the reference's Along sketch lines |  |
| ` mitre ` | ` object ` | No | A mitre at the corner: \{"angle", "cut": "new"/"existing"/"shared"/"none"\} |  |
| ` name ` | ` string ` | No | Its name |  |
| ` parameters ` | ` object ` | No | Other source parameters by name: values or expressions |  |
| ` rotate ` | ` number \| string ` | No | Its turn about its axis: 0, 90, 180 or 270 deg: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` spacing ` | ` object ` | No | The member repeated as a spacing set; the reference's Spacing sets |  |
| ` tilt ` | ` number \| string ` | No | On a side: the lean along the host, -80 to 80 deg, positive towards its end B: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` to ` | ` object ` | No | A member by two points: where it ends (at.point its start); the reference's Members by two points |  |


### Structure: ` at `

- ` across ` — ` string `: In parallel: centred on the side picked, or on the slot picked or nearest point; default: ` "middle" `; enum: ` ["middle", "slot"] `
- ` direction ` — ` array ` of (` number `): On an end: the new part's axis; for the first part the axis it runs along (+Z); minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` from ` — ` string `: What offset is measured from on a side; default: ` "a" `; enum: ` ["a", "b", "middle", "gap"] `
- ` geometry ` — ` string `: What was picked: a face or a frame of a placed part, or for the first part a plane, a point or a face; left out: grounded at point
- ` occurrence ` — ` string `: A path from the BUILD host (uids or names); "" for its own geometry
- ` offset ` — ` number \| string `: On a side: the offset from \`from\`; on a turned end: the new part's end from the target's outer side: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg")
- ` place ` — ` string `: A side or an end; auto: the pick decides; parallel: along the profile picked, a long face on its side (mitcad#2201); default: ` "auto" `; enum: ` ["auto", "side", "end", "parallel"] `
- ` point ` — ` array ` of (` number `): Where it was picked, in the host's coordinates, mm; minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` snap ` — ` number `: The app's least snap distance, mm

### Structure: ` limits `

- ` max ` — ` number \| string `: Max: the farthest, from end A; null or left out: flush with end B, following the rail's length: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg")
- ` min ` — ` number \| string `: Min: where its frame may slide to nearest the rail's end A, from end A; null or left out: flush with end A: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg")

### Structure: ` mitre `

- ` angle ` — ` number \| string `: The mitre's angle: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg")
- ` cut ` — ` string `: default: ` "new" `; enum: ` ["new", "existing", "shared", "none"] `

### Structure: ` part `

- ` component ` — ` string `: A library's component
- ` config ` — ` string `: Its configuration row (a size); left out: the source's default
- ` library ` — ` string `: A library
- ` parameters ` — ` object `: Values of its options by name (expressions of the design's parameters); the command's own parameters win
- ` rev ` — ` string `: The library's version
- ` source ` — ` string `: A source of the design; pattern: ` "^S[0-9]+$" `
- ` url ` — ` string `: The library's address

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
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Places a part: a profile on a side or an end of another, a mate on a frame, or the first part on a plane, point or face. Result: component, occurrence, name, features, joint, bound, adds, warnings, place. model_reference {\"section\": \"BUILD: profile assemblies\"} (its Commands and Placement). Its reference: model_reference {\"command\": \"build_place\"}.",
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
          "description": "In parallel: centred on the side picked, or on the slot picked or nearest point",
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
          "description": "What was picked: a face or a frame of a placed part, or for the first part a plane, a point or a face; left out: grounded at point",
          "type": "string"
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
          "description": "Where it was picked, in the host's coordinates, mm",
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
    "cmd": {
      "const": "build_place"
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
      "description": "Its length; left out: the source's default: a value, or {\"bind\": {\"occurrence\", \"geometry\"}, \"mode\": \"face\"/\"centre\"/\"through\", \"add\"}, or to a picked face {\"mode\": \"to_face\", \"face\": {\"occurrence\", \"geometry\"}, \"offset\"}, or in parallel the target's {\"match\": \"target\"}",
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
      "description": "One member along each picked sketch line ({\"curves\": [sketch lines or sketches], \"chain\", \"align\", \"corners\": \"mitre\" (default), \"butt\" or \"none\"}), the joints' conditions kept with them; the reference's Along sketch lines",
      "type": "object"
    },
    "mitre": {
      "additionalProperties": false,
      "description": "A mitre at the corner: {\"angle\", \"cut\": \"new\"/\"existing\"/\"shared\"/\"none\"}",
      "properties": {
        "angle": {
          "description": "The mitre's angle: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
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
      "description": "The part: {\"source\": \"S<n>\", \"config\"} reuses a source of the design (a library part is {\"library\", \"url\", \"rev\", \"component\", \"config\"}, which MCP refuses)",
      "properties": {
        "component": {
          "description": "A library's component",
          "type": "string"
        },
        "config": {
          "description": "Its configuration row (a size); left out: the source's default",
          "type": "string"
        },
        "library": {
          "description": "A library",
          "type": "string"
        },
        "parameters": {
          "description": "Values of its options by name (expressions of the design's parameters); the command's own parameters win",
          "type": "object"
        },
        "rev": {
          "description": "The library's version",
          "type": "string"
        },
        "source": {
          "description": "A source of the design",
          "pattern": "^S[0-9]+$",
          "type": "string"
        },
        "url": {
          "description": "The library's address",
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
    "MCP runs it only with part.source, a source the design has (\"S1\": the library_parts query lists them); a part read from a library (part.library, url, rev) is refused.",
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Options of inserted components

| Command | Fields | Result |
|---|---|---|
| `build_place` | `part.parameters` ({option: expression}) beside `part.config`; the command's own `parameters` win for a name in both, and the cut length is `length`'s | as without |

BUILD: profile assemblies > Commands

| Command | Fields | Result |
|---|---|---|
| `build_place` | `part` (`{"library", "url", "rev", "component", "config"}`, or `{"source": "S1", "config"}` to reuse a source), `at` (below), `rotate` (an angle: 0, 90, 180 or 270 deg on a part's side or end, any angle on a plane or a face, mitcad#2046; a number is radians), `flip` (true: the other end first), `length` (a value, or `{"bind": {"occurrence", "geometry"}, "mode": "face"/"centre"/"through", "add"}`, or to a picked face `{"mode": "to_face", "face": {"occurrence", "geometry"}, "offset"}`, *Length to a face*; left out: the source's default), `mitre` (`{"angle", "cut": "new"/"existing"/"shared"/"none"}`; left out: none, also on a square corner; `shared` on a corner at another angle at offset 0, mitcad#427; every cut keeps the lengths as long points and a shared one makes the outer corners meet, mitcad#443), `tilt` (on a side, mitcad#444: an angle from -80 to 80 deg, positive towards the target's end B; *Tilt*), `parameters` (other source parameters), `name`, `limits` (a part that slides on another, a carriage on its rail, mitcad#2088: `{"min", "max"}`, lengths from the target's end A to the part's frame, each left out or null for its default; refused for another part; *BUILD: drags and travel limits*) | `component`, `occurrence`, `name`, `features` (everything it added), `joint`, `bound`, `adds`, `warnings`, `place` (`side`, `end`, `frame`, `geometry` or `grounded`); undo step `Place <designation>` |

## BUILD: a part's automatic name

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

## BUILD: drags and travel limits

**Travel limits for a carriage.** A part placed by its `linear.mate` (a
carriage on its rail, a slider in a slot) whose joint slides along a part
cut to length gets `limits` on its slide (`limits.tx`). A part whose slide
is along its target frame's z (a bearing on a shaft: a slider along z, or
a cylindrical joint) gets them the same way on that slide (`limits.tz`,
from the shaft's end A along the shaft, mitcad#2317):

- `build_place`'s and `build_edit`'s `limits` (`{"min", "max"}`, lengths
  from end A to the part's frame, each left out or null for its default)
  set them; `limits` for a part that does not slide on another is refused
  (`… does not slide along another part: it has no travel limits`), Min
  greater than Max too;

## BUILD: profiles in parallel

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

### BUILD: profile assemblies > Commands

**Tilt (mitcad#444).** A profile on a side can lean along its host: a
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
| `build_preview` | `build_place`'s, `build_panel`'s or `build_connect`'s fields | what the command would do, without changing anything. A placing: `frame` (the new part's own axes at its end A, z running from A to B), `place` (`side`, `end`, `frame`, `geometry` or `grounded`, as `auto` decided), `length` (`value`: the length given, else what the part's ray gives in `mode`, else the source's default; `default`; `target`: what the ray meets first, `{occurrence, geometry}` with a frame of another BUILD part facing it, or the `bind` given, null when nothing; and `mode`), `ends` (`a`, `b`: `{angle, tilt}` or null; `target`: the target's end cut), `tilt` (radians, mitcad#444), `snaps` (on a side, mitcad#394: `{kind, offset, point}` for each place a click snaps to: `kind` `end_a`, `end_b`, `middle`, `gap` (mitcad#1401), `grid`, `inline` or `flush_face` (mitcad#1886, with `with`: `{component, occurrence, name}`, the profile it lines up with), `offset` the new part's near face from end A, `point` where its middle then stands on the slot, in the design), `side` (on a side: `{kind, from, offset, point, width, gap, with, across}`: the snap the click took (`end_a`, `end_b`, `middle`, `gap`, `grid`, `inline`, `flush_face`; `with` the profile of a line-up, else null), null between snaps, or `clamped` when the placement was kept within the target; the reference and the offset from it the click resolved to, or the typed ones, as `at.from` and `at.offset` take them (mitcad#417); where the part stands; its width along the slot; `across`, how it stands across a side with several slots (`middle`, `slot`; null on a side with one slot, mitcad#2002); `foot`, where the part's frame meets the slot, a tilted part's foot long point, in the design; null elsewhere), `end` (on an end, mitcad#417: `{zone, direction, turns, offset, mitre}`: `zone` `straight` or `edge` (what the click chose) or `given` (`at.direction`); `direction` the new part's axis in the host's coordinates; `turns` the four unit vectors square to the target in the host's coordinates, +x, +y, -x, -y of its end frame; `offset` a corner's offset, null when straight; `mitre` `{cut, angle}` the placement will use, the default resolved (`cut` `none`, `new`, `existing` or `shared`, `angle` in radians or null); null elsewhere), `host` (as `build_host` answers), `designation`, `warnings`. A panel: `frame`, `fits`, `reason`, `width`, `height`, `bound`. A connector: `frame`, `junction`, `fasteners` (`{frame, at}`), `fastener_parts`, `machining` (`{component, at, point, diameter, depth, thread}`). All: `body` (`"see analysis_shape"`) and `problems` (the refusal the command would give, then nothing else) |
| `build_parts` | | `parts`: for each BUILD component, `component`, `name`, `role`, `source`, `part`, `joint`, `designation`, `supplier`, `part_number`, `config`, `length`, `ends`, `bound` (`{feature, parameter, to: {occurrence, geometry}, mode, add}`, `add` the value in mm, a length to a face's offset, mitcad#1630; or null), `flip`, `rotate`, `tilt` (radians, 0 square, mitcad#444), `machining` (its own, as `build_edit` takes it), `added_by`, `adds`, `junction`, `from` (a part on a side or a rail: `a`, `b`, `middle` or `gap`, else null), `gap` (from `gap`, mitcad#1401: the two profiles it is centred between, `[a, b]`, null for an end; else null), `offset` (a part on a side or a rail: its offset from `from` in mm, as `build_edit`'s `at.offset` takes it, mitcad#1885; a part that slides with no `from` recorded, a bearing on a shaft: from end A, mitcad#2274; a part on a plane or a face: its offset along the normal, mitcad#2046; else null), `ground` (true for a part on a plane or a face, mitcad#2046), `slides` (true for a part that slides on another by its joint, a carriage on its rail, mitcad#2088), `limits` (such a part on a part cut to length: `{min, max, default_min, default_max}` in mm from the target's end A to the part's frame, `min` and `max` the joint's, null in a design saved without them; else null) |
| `build_junctions` | `components` (optional: only the junctions of these) | `junctions`: `id` (`<a's component>:<a's at>\|<b's component>:<b's at>`, stable while the two parts and their meeting stay), `kind` (`L`, `T`, `cross`, `inline`), `a` and `b` (`component`, `occurrence`, `at` (`end_a`, `end_b`, the slot frame, or `side` on a closed side), `frame` (the part's own axes at its end A), `at_frame` (the `at` frame)), `angle` (between the axes), `systems` (`B8/30`), `space` (the free room in the inner corner: `{"x", "y", "z"}`: along a, along b to its farther end, across), `connectors` (components already there) |
| `build_end_meets` | `component` (optional: the ends it meets of this part only), `meets` (false: where the ends are only, none met; default true) | `ends`: each end of a profile cut to length: `component`, `occurrence`, `end` (`a`, `b`), `point` (where its axis ends), `out` (its axis out of the part), `leans` (`x`, `-x`, `y`, `-y`: where each tilt leans the cut's outward normal), `meets` (null, or the end it meets in a corner: `component`, `occurrence`, `end`, `angle` (each end's cut, half the corner), `lengthen` and `other_lengthen` (how far each end moves out for the outer corners to meet, negative in), `tilt` and `other_tilt` (the shared miter's, each leaning towards the other part), `away`, `across` (this end's other tilts: away from the other part, across the corner one way and the other), `problem` (why `shared_mitre` would be refused, in words, else null)), `why` (why it meets none, in words), `joint` (null, or the joint it is in, mitcad#2200: `kind` (`L` or `T`), `component` (the other profile), `end` (an L's other end, a T's null), `condition` (`mitre`, `butt`, `square`, `near_side`, `far_side`), `through` (a butt's profile that runs through, else null), `problem` (why the condition cannot be kept and changed, in words, else null), `warning` (mitcad#2259: stored member sections that are out of date, in words, else null); *Joint conditions*); `near` (the gap still taken, mm). *Ends that meet* (mitcad#1940) |
| `build_cut_list` | `kerf` (optional, default 3 mm) | `rows`, one per group of identical results (source, row, length, ends, machining and own features the same): `source`, `designation`, `supplier`, `part_number`, `config`, `length` (the part's length, its long point: the body's length on the long side of its angled ends, mitcad#443), `ends` (`a`, `b`: `{angle, tilt}` or null), `machining` (`{at, diameter, depth, thread, connector}`: holes from connectors, and the part's own, `connector` null), `features` (how many own features the part has: holes, cuts), `quantity`, `mass` (each, kg; a section of a typed size, mitcad#1328: the value of its build block's `area_parameter`, the source's parameter of its area in the part's combination, times the density and the length), `components`, and for a section of a typed size `size` (its options' values but the length, `B 76.2, T 4.8`: its rows and stock apart from its source's other sizes). `stock`: per source and row (and typed size, whose `designation` is the source's name with its `size` in parentheses), cut from its longest stock length, `{"source", "designation", "stock_length", "pieces": [lengths in cutting order], "bars" (where each stock piece's cuts end in `pieces`), "needed", "offcut", "too_long"}`, longest pieces first into the first stock piece they fit (a kerf after each). `kerf`. `other`: the parts list's rows for everything else |
| `build_host` | | the BUILD host (mitcad#394, *Where parts go*): `component` (its uid), `name`, `path` (its first occurrence path from the root, uids joined by `/`, `""` for the root) and `active` (the active component); the app gives paths from it and points in its coordinates |

### BUILD: profile assemblies > Classes

- `build_place`, `build_connect` and `build_panel` read a new source from
  a library, so they are class `remote` (as `update_library_parts`).
  With `part.source` (a source already in the design) they need no
  library, and the MCP server allows them (`classes::command_class_with`,
  which looks at the fields).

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

### BUILD: timber construction > Face sides

A `face` frame of a member (`role: "profile"`) is a side as a slot frame
is: `build_place` (and `build_preview`, `build_edit`, `build_junctions`,
bound lengths) treat it as one, with these differences:

- `at.geometry` may be a face frame (`{"mount": "F7:mount(face_yp)"}`) or
  a side face of the member with `at.point`: the face frame of that side
  (the one on the face's plane when the kernel tells it, else the nearest
  to `at.point`). A side with a slot frame takes the slot as before; a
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
  typed or auto length, mitcad#478): with `length`, `to.point` gives only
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

- **Between members** (mitcad#509): without `length` (and without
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

- **Along a sketch line** (mitcad#1965, *Along sketch lines*): `edge` may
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

`build_cut_list` (a design without timber answers exactly as before):

- `build_place`, `build_edit` take `grade` (text; null clears): the
  part's own grade, else its row's `material.grade`.

### BUILD: timber construction > Profiled boards

Tongue and groove boards, shiplap and feather-edge cladding and deck boards
(mitcad#477; `build/profiled.rs`, tests `build/profiled_tests.rs`) are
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
  placement is as before.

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
away with them when the set is laid out again. `build_edit` with
`spacing.fastener` is class `remote`.
