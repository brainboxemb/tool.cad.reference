{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "build_weld_frame",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/build_weld_frame.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/build_weld_frame.json)

All welds of a frame

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/build_weld_frame.json)

## Native command JSON Schema

Welds a frame at once: a Weld feature where two of its members, base, end and splice plates, gussets and end caps meet, a fillet in a corner and a groove where both end flush, in one folded timeline group. A bolted joint gets none between its two sides and a pair welded already is left alone; a joint that cannot be welded is listed with the reason and the others are made. One undo step. Result: welds (uid, kind, components, size, length), count, group, welded, bolted, left\_out (components, names, reason), warnings. The build\_frame\_welds query previews them. model\_reference \{"section": "All welds of a frame"\}. Its reference: model\_reference \{"command": "build\_weld\_frame"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "build_weld_frame" ` | Yes |  |  |
| ` members ` | ` array ` of (` string `) | Yes | Members of the frame (uids or names); a frame's own component stands for all of them |  |
| ` bead ` | ` string ` | No | The fillets' beads; grooves are cosmetic | default: ` "solid" `; enum: ` ["solid", "cosmetic"] ` |
| ` frame ` | ` boolean ` | No | The whole frame they are in, with all that touch it | default: ` false ` |
| ` length ` | ` number \| string ` | No | Intermittent welds: each weld's length, with pitch: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` pitch ` | ` number \| string ` | No | Intermittent welds: their middles this far apart: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` process ` | ` string ` | No | The welding process (an ISO 4063 number or a word) |  |
| ` size ` | ` number \| string ` | No | The welds' size; left out: 0.7 times the thinner wall of each joint, 2 mm at least, to the nearest half: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |


### Structure: ` members `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "build_weld_frame",
    "frame": true,
    "members": [
      "C2"
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Welds a frame at once: a Weld feature where two of its members, base, end and splice plates, gussets and end caps meet, a fillet in a corner and a groove where both end flush, in one folded timeline group. A bolted joint gets none between its two sides and a pair welded already is left alone; a joint that cannot be welded is listed with the reason and the others are made. One undo step. Result: welds (uid, kind, components, size, length), count, group, welded, bolted, left_out (components, names, reason), warnings. The build_frame_welds query previews them. model_reference {\"section\": \"All welds of a frame\"}. Its reference: model_reference {\"command\": \"build_weld_frame\"}.",
  "examples": [
    {
      "cmd": "build_weld_frame",
      "frame": true,
      "members": [
        "C2"
      ]
    }
  ],
  "properties": {
    "bead": {
      "default": "solid",
      "description": "The fillets' beads; grooves are cosmetic",
      "enum": [
        "solid",
        "cosmetic"
      ],
      "type": "string"
    },
    "cmd": {
      "const": "build_weld_frame"
    },
    "frame": {
      "default": false,
      "description": "The whole frame they are in, with all that touch it",
      "type": "boolean"
    },
    "length": {
      "description": "Intermittent welds: each weld's length, with pitch: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "members": {
      "description": "Members of the frame (uids or names); a frame's own component stands for all of them",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "pitch": {
      "description": "Intermittent welds: their middles this far apart: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "process": {
      "description": "The welding process (an ISO 4063 number or a word)",
      "type": "string"
    },
    "size": {
      "description": "The welds' size; left out: 0.7 times the thinner wall of each joint, 2 mm at least, to the nearest half: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "required": [
    "cmd",
    "members"
  ],
  "title": "build_weld_frame",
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

## All welds of a frame

`build_weld_frame` welds a frame in one step: a Weld feature wherever two
of its members, base plates, end plates, splice plates, gussets and end
caps meet.

```json
{"cmd": "build_weld_frame", "members": ["C2"], "frame": true}
{"cmd": "build_weld_frame", "members": ["C2", "C3", "C4"], "size": "3 mm", "bead": "cosmetic",
 "process": "135", "length": 30, "pitch": 80}
```

- `members`: members of the frame, or the component of a frame along
  sketch lines, which stands for all of them. `frame`: the whole frame
  they are in, with every member that touches it or that a plate joins to
  it. A plate or a cap stands for its member; the members' plates and caps
  are always with them.
- A corner between two parts takes a **fillet**, an edge where both end
  flush (also a miter) a **groove**.
- `size`: the welds' size; left out, each joint's from its thinner wall:
  0.7 times it, 2 mm at least, to the nearest 0.5 mm.
- `bead` (`solid`, the default, or `cosmetic`), `process`, `length` and
  `pitch` (intermittent welds) are the same for all. Grooves are always
  cosmetic: a solid one would cut its two components. That is said in
  `warnings`.
- **Left alone**: a pair of parts that has a Weld already, and the two
  sides of a bolted joint (an end plate with holes and what it is bolted
  to, a splice plate with holes and its members).
- **Left out**: parts that meet but cannot be welded, each with the
  reason; the others are made. A cope with a gap over 0.01 mm leaves its
  parts apart, and is left out with that reason.

Each weld is an ordinary Weld feature of the Build host's component that
follows its parts; together they are one folded timeline group (`<frame>
Welds`, else `Welds`) and one undo step, `Weld Frame`.

The answer: `welds` (`uid`, `kind`, `components`, `size`, `length`),
`count`, `group`, `welded` and `bolted` (how many pairs were left alone),
`left_out` (`components`, `names`, `reason`) and `warnings`. Nothing to
weld is refused in words. The query `build_frame_welds` with `input` (the
same fields) tells the same without changing the design, each weld with
its `lines` (points in the design's coordinates), and a refusal as
`problem`.

Code: `core/model-build/src/frame_welds.rs`,
`core/model/src/features/weld/between.rs`; tests
`core/model-tests/build-frames/src/frame_weld_tests.rs`.
