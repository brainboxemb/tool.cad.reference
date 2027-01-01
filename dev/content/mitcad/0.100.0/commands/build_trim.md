{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "build_trim",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/build_trim.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/build_trim.json)

Ends trimmed to a face

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/build_trim.json)

## Native command JSON Schema

Trims or extends the ends of several profiles cut to length to one flat face or plane, whatever angle each meets it at: a profile that passes the face is shortened, one that does not reach it lengthened, its other end stays, and the cut is parallel to the face. The ends keep to the face when it moves. All of them in one undo step, or none when one cannot be. Result: ends (component, name, end, from\_length, length, angle, from, point, outline, coped), count, warnings; refusals in words (a face along the profile, one that leaves nothing of it, one that follows from it, an end with a cap or a plate, a profile held by the end asked for). The build\_trims query previews them and lists the trimmed ends. model\_reference \{"section": "Ends trimmed to a face"\}. Its reference: model\_reference \{"command": "build\_trim"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "build_trim" ` | Yes |  |  |
| ` members ` | ` array ` of (` object `) | Yes | The profiles to trim | minItems: ` 1 ` |
| ` to ` | ` object ` | Yes | The flat face, the construction plane or the end of a profile they are trimmed to |  |
| ` gap ` | ` number \| string ` | No | How far the ends stay off the face, square to it; left out: 0: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |


### Structure: ` members `

- ` Array item ` — ` object `
    - ` component ` — ` string ` (required in this object): The profile's component (uid or name)
    - ` end ` — ` string `: Its end; left out: the one nearer to the face; enum: ` ["a", "b"] `

### Structure: ` to `

- ` geometry ` — ` object ` (required in this object): The face: \{"body", "face"\}, a construction plane or a profile's mount frame
- ` occurrence ` — ` string `: The occurrence path the face is seen in; left out: the design's own

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "build_trim",
    "gap": "2 mm",
    "members": [
      {
        "component": "C2"
      },
      {
        "component": "C3",
        "end": "b"
      }
    ],
    "to": {
      "geometry": {
        "body": "F3.b0",
        "face": "F3:end"
      },
      "occurrence": "O1"
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Trims or extends the ends of several profiles cut to length to one flat face or plane, whatever angle each meets it at: a profile that passes the face is shortened, one that does not reach it lengthened, its other end stays, and the cut is parallel to the face. The ends keep to the face when it moves. All of them in one undo step, or none when one cannot be. Result: ends (component, name, end, from_length, length, angle, from, point, outline, coped), count, warnings; refusals in words (a face along the profile, one that leaves nothing of it, one that follows from it, an end with a cap or a plate, a profile held by the end asked for). The build_trims query previews them and lists the trimmed ends. model_reference {\"section\": \"Ends trimmed to a face\"}. Its reference: model_reference {\"command\": \"build_trim\"}.",
  "examples": [
    {
      "cmd": "build_trim",
      "gap": "2 mm",
      "members": [
        {
          "component": "C2"
        },
        {
          "component": "C3",
          "end": "b"
        }
      ],
      "to": {
        "geometry": {
          "body": "F3.b0",
          "face": "F3:end"
        },
        "occurrence": "O1"
      }
    }
  ],
  "properties": {
    "cmd": {
      "const": "build_trim"
    },
    "gap": {
      "description": "How far the ends stay off the face, square to it; left out: 0: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "members": {
      "description": "The profiles to trim",
      "items": {
        "additionalProperties": false,
        "properties": {
          "component": {
            "description": "The profile's component (uid or name)",
            "type": "string"
          },
          "end": {
            "description": "Its end; left out: the one nearer to the face",
            "enum": [
              "a",
              "b"
            ],
            "type": "string"
          }
        },
        "required": [
          "component"
        ],
        "type": "object"
      },
      "minItems": 1,
      "type": "array"
    },
    "to": {
      "additionalProperties": false,
      "description": "The flat face, the construction plane or the end of a profile they are trimmed to",
      "properties": {
        "geometry": {
          "description": "The face: {\"body\", \"face\"}, a construction plane or a profile's mount frame",
          "type": "object"
        },
        "occurrence": {
          "description": "The occurrence path the face is seen in; left out: the design's own",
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
    "cmd",
    "to",
    "members"
  ],
  "title": "build_trim",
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

## Ends trimmed to a face

`build_trim` (the app's Trim/Extend) cuts the ends of several profiles to
one flat face or plane, whatever angle each meets it at. A profile that
passes the face gets shorter, one that ends before it longer, from either
side of it; its other end stays where it is.

```json
{"cmd": "build_trim",
 "to": {"occurrence": "O1", "geometry": {"body": "F2.b0", "face": "F2:side(c7)"}},
 "members": [{"component": "C3"}, {"component": "C4", "end": "a"}],
 "gap": "2 mm"}
```

- `to`: a flat face of a component, a profile's end frame, or a plane, named
  as a length to a face names it ([Length to a face](#length-to-a-face)).
- `members`: profiles cut to length, each with its `end`. Left out, it is the
  end whose cut changes the length less, of those that can be cut.
- `gap`: the room left between the ends and the face, square to it, zero or
  more; left out, 0. Beside a component it is what the gap of a
  [cope](#copes) is.

The answer has `ends` (`component`, `name`, `end`, `from_length`, `length`,
`angle` from square, `from` and `point`: where the profile's axis ended and
ends, `outline`: the four corners of its section's box on the cut, `coped`:
a cope of the end is taken off), `count` and, when a connection could not
follow, `warnings`. One undo step, `Trim/Extend <name>` or `Trim/Extend
x<n>`: when one profile cannot be trimmed, none is.

**The query `build_trims`** gives the design's trimmed ends as `trims`
(`component`, `end`, `to`, `gap`). With `to`, `members` and `gap` it also
says what `build_trim` would do and changes nothing: `ends` as above, and
`problems` (`component`, `problem` in words; `component` null when it is
about the face or the gap).

**It follows.** The cut is measured at every evaluation, from the face as it
is then and from how the profile lies: when the face moves or turns, the
profile's line moves, or the profile is turned or moved, the end is on the
face again, or its gap off it. The length, the angle and the direction of the
cut follow with it, and so do the cut list and the profile's connections.

- A profile along a sketch line or an edge is trimmed at either end. Its
  [edge_frame](#edge_frame) keeps `start_trim` (end A) or `end_trim` (end B).
  A joint condition of that end is taken off.
- Any other profile is trimmed at the end its joint does not hold, one
  without a joint at its end B. Its length becomes a
  [bound_length](#bound_length) to the face, with `trim`.
- What a trim follows comes before it in the timeline: a profile placed before
  the component with the face moves to after it, with what reads the profile.

**What ends it.** The end then stays as it was cut last, until it is changed:

- `build_edit` with that end's `ends`, a joint's condition, a shared miter or
  a cope for it, or for a profile that is not along a line its `length`;
- deleting the face, or the component it is of.

`build_edit`'s `flip` of a profile along a line keeps the trim, at the end
that now has the other letter. Deleting the operation (`kind` `ends`,
`detail` `trim`, [Deleting Build operations](#deleting-build-operations))
leaves a square end.

**Refused, in words:** a face that is not flat; a face the profile runs along,
or meets at more than 89 degrees from square; a face at or behind the other
end, or one that cuts through that end; a face of the profile itself, or one
that follows from it (a cycle); a length the profile is not made in; the end
the profile is placed by; an end with an end cap, a plate or another
component on it; a profile with others standing on it at its End A, whose
places are measured from there; a tilted profile, one of a spacing set, one
placed several times, and a timber frame's member.

**The features.** An end's trim is the face and the cut:

```json
{"type": "edge_frame", "edge": {"sketch": "F3", "curve": "c4"},
 "end_trim": {"occurrence": "O1", "geometry": {"body": "F2.b0", "face": "F2:side(c7)"},
              "cut": {"member": {"section": [-20, 20, -20, 20], "mount": {"linear": [[1, 0, 0], [0, 1, 0], [0, 0, 1]], "translation": [0, 0, 0]}},
                      "gap": 2, "angle": 0.6435, "turn_angle": 0, "low": -20},
              "offset": 35}}
```

- `member`: the box of the profile's uncut section in its own coordinates
  (`[x min, x max, y min, y max]`, mm) and the frame it is placed by.
- `angle` (from square), `turn_angle` and `low` are reference parameters the
  feature measures. The cut leans in the section's direction +y turned by
  `turn_angle` about the profile's z; `low` is where its long point is along
  that direction. The profile's `derived_part` names the three in its `ends`
  (`{"angle", "turn_angle", "low"}`), in place of a `tilt`.
- `offset`: where the long point is, measured from the line's end as `start`
  and `end` are. `start` or `end` keeps that value when the trim ends.
- A `bound_length` with `mode` `to_face` takes the cut alone as `trim`; its
  `add` is not used then.

`build_parts` gives a profile with a trimmed end `trims` (`{"a", "b"}`: `to`
and `gap`, or null). `ends` there and in `build_cut_list` have `turn_angle`
(radians, about the profile's z from its +X tilt) for a cut that leans along
neither side of the section; `tilt` is then the nearest of the four. The cut
list's `length` of such a profile is the one to saw: its longest side.

Code: `core/model/src/features/end_trim.rs`,
`core/model/src/document/end_trims.rs`, `core/model-build/src/trim.rs`,
`core/model-api/src/build_trims.rs`; tests
`core/model-tests/build-frames/src/trim_tests.rs`, `cli.build_trim` and
`cli.build_trim_reported`.


### BUILD: profile assemblies > Classes

- `build_remove`, `build_upgrade`, `build_end_cap`, `build_trim`,
  `build_panel_joint`, `add_casework`, `set_body_grain` and the queries are
  class `model`.
