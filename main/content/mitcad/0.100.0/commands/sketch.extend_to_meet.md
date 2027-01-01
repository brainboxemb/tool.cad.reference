{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.extend_to_meet",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.extend_to_meet.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.extend_to_meet.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.extend_to_meet.json)

## Native command JSON Schema

Extend to Meet: two curves (line + line, line + arc, arc + arc) extended or shortened to a point where their whole lines and circles meet, the two ends becoming one shared point. Each curve keeps the part around its pick; of the meeting points the one nearest the picks is taken (result 0), and result counts round through the others (an arc can reach a point in its gap either way round). Constraints and dimensions on the curves stay: a length or an arc length takes the new value. Refused in words for parallel or collinear lines, circles that do not meet or share a center, and projected curves. Result: joined (the shared point), results (how many there are), result (the one taken). Its reference: model\_reference \{"command": "sketch.extend\_to\_meet"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` string ` | Yes | The first curve (c\<n\>), a line or an arc |  |
| ` at_a ` | ` array ` of (` number `) | Yes | The pick on the first curve: the part that stays: \[x, y\] in mm, sketch coordinates (numbers only) | minItems: ` 2 `; maxItems: ` 2 ` |
| ` at_b ` | ` array ` of (` number `) | Yes | The pick on the second curve: the part that stays: \[x, y\] in mm, sketch coordinates (numbers only) | minItems: ` 2 `; maxItems: ` 2 ` |
| ` b ` | ` string ` | Yes | The second curve (c\<n\>) |  |
| ` cmd ` | ` "sketch.extend_to_meet" ` | Yes |  |  |
| ` drawing_sketch ` | ` object ` | No | In place of sketch: a sketch under a drawing view, which the command edits as it edits a design sketch, in the sketch's own coordinates (true size, mm), changing nothing of the design; give either sketch or drawing\_sketch, not both |  |
| ` result ` | ` integer ` | No | Which result, nearest the picks first (0, the default), counted round | minimum: ` 0 ` |
| ` sketch ` | ` string ` | No | The sketch (a planar sketch's uid); give either sketch or drawing\_sketch, not both | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |


### Structure: ` at_a `

- ` Array item ` — ` number `

### Structure: ` at_b `

- ` Array item ` — ` number `

### Structure: ` drawing_sketch `

- ` drawing ` — ` string ` (required in this object): The drawing by uid or name
- ` sketch ` — ` integer ` (required in this object): The sketch's number in the view (the add\_drawing\_sketch result's sketch); minimum: ` 1 `
- ` view ` — ` integer ` (required in this object): The view's number on the drawing; minimum: ` 1 `

### Upstream examples (not replay-verified)

```json
[
  {
    "a": "c3",
    "at_a": [
      2,
      0
    ],
    "at_b": [
      20,
      8
    ],
    "b": "c4",
    "cmd": "sketch.extend_to_meet",
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Extend to Meet: two curves (line + line, line + arc, arc + arc) extended or shortened to a point where their whole lines and circles meet, the two ends becoming one shared point. Each curve keeps the part around its pick; of the meeting points the one nearest the picks is taken (result 0), and result counts round through the others (an arc can reach a point in its gap either way round). Constraints and dimensions on the curves stay: a length or an arc length takes the new value. Refused in words for parallel or collinear lines, circles that do not meet or share a center, and projected curves. Result: joined (the shared point), results (how many there are), result (the one taken). Its reference: model_reference {\"command\": \"sketch.extend_to_meet\"}.",
  "examples": [
    {
      "a": "c3",
      "at_a": [
        2,
        0
      ],
      "at_b": [
        20,
        8
      ],
      "b": "c4",
      "cmd": "sketch.extend_to_meet",
      "sketch": "F1"
    }
  ],
  "oneOf": [
    {
      "required": [
        "sketch"
      ]
    },
    {
      "required": [
        "drawing_sketch"
      ]
    }
  ],
  "properties": {
    "a": {
      "description": "The first curve (c<n>), a line or an arc",
      "type": "string"
    },
    "at_a": {
      "description": "The pick on the first curve: the part that stays: [x, y] in mm, sketch coordinates (numbers only)",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "at_b": {
      "description": "The pick on the second curve: the part that stays: [x, y] in mm, sketch coordinates (numbers only)",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "b": {
      "description": "The second curve (c<n>)",
      "type": "string"
    },
    "cmd": {
      "const": "sketch.extend_to_meet"
    },
    "drawing_sketch": {
      "additionalProperties": false,
      "description": "In place of sketch: a sketch under a drawing view, which the command edits as it edits a design sketch, in the sketch's own coordinates (true size, mm), changing nothing of the design; give either sketch or drawing_sketch, not both",
      "properties": {
        "drawing": {
          "description": "The drawing by uid or name",
          "type": "string"
        },
        "sketch": {
          "description": "The sketch's number in the view (the add_drawing_sketch result's sketch)",
          "minimum": 1,
          "type": "integer"
        },
        "view": {
          "description": "The view's number on the drawing",
          "minimum": 1,
          "type": "integer"
        }
      },
      "required": [
        "drawing",
        "view",
        "sketch"
      ],
      "type": "object"
    },
    "result": {
      "description": "Which result, nearest the picks first (0, the default), counted round",
      "minimum": 0,
      "type": "integer"
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid); give either sketch or drawing_sketch, not both",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "a",
    "b",
    "at_a",
    "at_b"
  ],
  "title": "sketch.extend_to_meet",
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

Sketch commands > Texts in exported files

| Command | Fields | Notes |
|---|---|---|
| `sketch.extend_to_meet` | `a`, `at_a` [x, y], `b`, `at_b` [x, y] (lines and arcs, each picked on the part that stays; the picks are positions only), `result` (an integer, which result, nearest the picks first: 0, the default; counted round) | extends or shortens both curves to a point where their whole lines and circles meet, the two ends becoming one point; constraints and dimensions on the curves keep their meaning (a length or an arc length takes the new value); refused in words where they never meet; result: the editing commands' fields, `joined` (the shared point), `results` (how many there were), `result` (the one taken); one undo step `Extend to Meet in <sketch>`; see [Extend to Meet in a sketch](#extend-to-meet-in-a-sketch) |

### Sketch-wide behaviour > The work steps of a sketch

- **Changed items.** Items a later command changes stay with the step
  that made them. A `sketch.trim` or `sketch.extend` is a step of its own
  all the same, also when it only shortens or lengthens its `curve`: the
  step names that curve as `changed` (and holds what it made, a piece or
  a constraint, as its own); `sketch.extend_to_meet` names both its
  curves, `sketch.edit_equation_curve` its curve. A changed curve deleted
  later leaves the step that changed it too.

### Sketch commands > Trim, Extend and Break

- **Refused** for a projected curve, linked or not (with the `reference`
  flag or listed by a linked projection): `sketch.convert_projected`
  first ([Convert to Unlinked Sketch
  Geometry](#convert-to-unlinked-sketch-geometry)); the same holds for
  `sketch.extend_to_meet`, `sketch.fillet` and `sketch.chamfer`.

- **Curves first freed.** On a curve an offset made (either kind) all of
  that offset's curves first become plain sketch geometry, not tied to
  the source nor made again from it, with the note `the offset is no
  longer linked to its source` (see `offsets` in [the sketch
  definition](#sketch)). On a pattern's curve (an original or a copy) that
  pattern is first freed into plain sketch geometry, with the note `the
  pattern's copies are now plain sketch geometry` (see `patterns` in [the
  sketch definition](#sketch)). A linked Convert to Curve record that uses
  the curve is first unlinked, with a note, so that the next refit does
  not undo the edit ([Linked and edited Convert to
  Curve](#linked-and-edited-convert-to-curve)).
  The same holds for `sketch.extend_to_meet`, `sketch.fillet` and
  `sketch.chamfer`.

#### Sketch commands > Trim, Extend and Break > Starting from the sketch as shown

`sketch.trim`, `sketch.extend`, `sketch.break` and
`sketch.extend_to_meet` first store the positions of the sketch as it
solves at that moment (as shown) in its definition, and the solve after
the edit starts from them. The stored positions are not those shown
after a parameter changes outside the sketch (the Parameters dialog, an
expression of a dimension): the sketch shows its solve with the new
values, while its definition keeps the positions of the last edit. The
edit makes the solve another system (a trimmed circle becomes an arc,
whose radius is its ends' distance from the centre), and from the stored
positions that system could solve to another of the sketch's solutions.
Starting from the shown positions, a click on a circle's cap above a
chord whose ends are held on the circle removes the cap between the
chord's ends, the rest of the circle becomes an arc ending at them, and
the chord and everything else stay where they were shown; one undo
brings the circle back. `sketch.extend_to_meet` stores the positions once
the picks are taken (curves that never meet, or ends that already meet
there, are refused before it): the ends it moves go to the meeting point
as solved, and every other point starts where it is shown.

### Sketch commands > Extend to Meet in a sketch

`sketch.extend_to_meet` (`core/sketch/src/modify/meet.rs`) extends or
shortens two curves to a point where they meet, so that they end in one
shared corner point: two lines, a line and an arc, or two arcs. One undo
step, `Extend to Meet in <sketch>`; the work step's kind is
`extend_to_meet`, with both curves as `changed`. Its fields and result
are in its row above.

```json
{"cmd": "sketch.extend_to_meet", "sketch": "F1", "a": "c3", "at_a": [2, 0],
 "b": "c4", "at_b": [20, 12]}
```
