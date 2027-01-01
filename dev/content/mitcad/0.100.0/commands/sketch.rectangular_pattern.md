{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.rectangular_pattern",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.rectangular_pattern.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.rectangular_pattern.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.rectangular_pattern.json)

## Native command JSON Schema

Copies in rows and columns. Result: constraints (the pattern's id). Its reference: model\_reference \{"command": "sketch.rectangular\_pattern"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.rectangular_pattern" ` | Yes |  |  |
| ` count ` | ` array ` of (` integer `) | Yes | \[n1, n2\] | minItems: ` 2 `; maxItems: ` 2 ` |
| ` entities ` | ` array ` of (` string `) | Yes | The originals (p\<n\>, c\<n\>) |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` spacing ` | ` array ` of (` number \| string `) | Yes | \[s1, s2\]: values, signed, not zero | minItems: ` 2 `; maxItems: ` 2 ` |
| ` direction ` | ` array ` of (` number `) | No | The first direction | default: ` [1, 0] `; minItems: ` 2 `; maxItems: ` 2 ` |
| ` direction2 ` | ` array ` of (` number `) | No | The second direction, not parallel to the first; default a quarter turn from the first | minItems: ` 2 `; maxItems: ` 2 ` |
| ` distance_type ` | ` array ` of (` enum `) | No | Per direction, what its spacing value is: spacing (instance to instance), extent (first to last instance position), or fit (Fit to Extent: the count is as many complete sets of the originals as the extent holds, each the originals' width plus the gap apart; the given count is not read). Not with guide or size\_increment when fit | default: ` ["spacing", "spacing"] `; minItems: ` 2 `; maxItems: ` 2 ` |
| ` gap ` | ` array ` of (` number \| string `) | No | Per direction, Fit to Extent's Minimum Gap between the sets, zero or more; default 0 | minItems: ` 2 `; maxItems: ` 2 ` |
| ` guide ` | ` object ` | No | One row only: each copy's guided point slides along the second direction onto the guide, with the points of the curves centered on it |  |
| ` size_increment ` | ` object ` | No | The copies of the circle measure the dimension plus the step times their place in the copy order |  |
| ` symmetric ` | ` array ` of (` boolean `) | No | Per direction: the originals in the middle (an odd count) | minItems: ` 2 `; maxItems: ` 2 ` |


### Structure: ` count `

- ` Array item ` — ` integer `: minimum: ` 1 `

### Structure: ` direction `

- ` Array item ` — ` number `

### Structure: ` direction2 `

- ` Array item ` — ` number `

### Structure: ` distance_type `

- ` Array item ` — ` enum `: enum: ` ["spacing", "extent", "fit"] `

### Structure: ` entities `

- ` Array item ` — ` string `

### Structure: ` gap `

- ` Array item ` — ` number \| string `

### Structure: ` guide `

- ` curve ` — ` string ` (required in this object): The guide: a line, circle or arc not patterned (c\<n\>)
- ` point ` — ` string ` (required in this object): The guided point, a point of the originals (p\<n\>)

### Structure: ` size_increment `

- ` dimension ` — ` string ` (required in this object): A driving diameter or radius dimension of a patterned circle (k\<n\>)
- ` step ` — ` number \| string ` (required in this object): The change per copy, signed, in the dimension's measure: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg")

### Structure: ` spacing `

- ` Array item ` — ` number \| string `

### Structure: ` symmetric `

- ` Array item ` — ` boolean `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.rectangular_pattern",
    "count": [
      3,
      2
    ],
    "entities": [
      "c5"
    ],
    "sketch": "F1",
    "spacing": [
      10,
      "pitch"
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Copies in rows and columns. Result: constraints (the pattern's id). Its reference: model_reference {\"command\": \"sketch.rectangular_pattern\"}.",
  "examples": [
    {
      "cmd": "sketch.rectangular_pattern",
      "count": [
        3,
        2
      ],
      "entities": [
        "c5"
      ],
      "sketch": "F1",
      "spacing": [
        10,
        "pitch"
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch.rectangular_pattern"
    },
    "count": {
      "description": "[n1, n2]",
      "items": {
        "minimum": 1,
        "type": "integer"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "direction": {
      "default": [
        1,
        0
      ],
      "description": "The first direction",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "direction2": {
      "description": "The second direction, not parallel to the first; default a quarter turn from the first",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "distance_type": {
      "default": [
        "spacing",
        "spacing"
      ],
      "description": "Per direction, what its spacing value is: spacing (instance to instance), extent (first to last instance position), or fit (Fit to Extent: the count is as many complete sets of the originals as the extent holds, each the originals' width plus the gap apart; the given count is not read). Not with guide or size_increment when fit",
      "items": {
        "enum": [
          "spacing",
          "extent",
          "fit"
        ]
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "entities": {
      "description": "The originals (p<n>, c<n>)",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "gap": {
      "description": "Per direction, Fit to Extent's Minimum Gap between the sets, zero or more; default 0",
      "items": {
        "type": [
          "number",
          "string"
        ]
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "guide": {
      "description": "One row only: each copy's guided point slides along the second direction onto the guide, with the points of the curves centered on it",
      "properties": {
        "curve": {
          "description": "The guide: a line, circle or arc not patterned (c<n>)",
          "type": "string"
        },
        "point": {
          "description": "The guided point, a point of the originals (p<n>)",
          "type": "string"
        }
      },
      "required": [
        "curve",
        "point"
      ],
      "type": "object"
    },
    "size_increment": {
      "description": "The copies of the circle measure the dimension plus the step times their place in the copy order",
      "properties": {
        "dimension": {
          "description": "A driving diameter or radius dimension of a patterned circle (k<n>)",
          "type": "string"
        },
        "step": {
          "description": "The change per copy, signed, in the dimension's measure: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
          "type": [
            "number",
            "string"
          ]
        }
      },
      "required": [
        "dimension",
        "step"
      ],
      "type": "object"
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "spacing": {
      "description": "[s1, s2]: values, signed, not zero",
      "items": {
        "type": [
          "number",
          "string"
        ]
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "symmetric": {
      "description": "Per direction: the originals in the middle (an odd count)",
      "items": {
        "type": "boolean"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "sketch",
    "entities",
    "count",
    "spacing"
  ],
  "title": "sketch.rectangular_pattern",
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
| `sketch.rectangular_pattern` | `entities`, `direction` (default [1, 0]), `direction2` (the second direction, at any angle to the first but not parallel; left out: a quarter turn counter-clockwise from the first), `count` [n1, n2], `spacing` [s1, s2] (values, signed: a negative spacing goes against its direction; not zero), `symmetric` ([bool, bool], default none: per direction the originals are the middle instance, an odd count, and the copies lie on both sides), `guide` and `size_increment` (see [Guided copies and size increments of sketch rectangular patterns](#guided-copies-and-size-increments-of-sketch-rectangular-patterns)), `distance_type` ([t1, t2], each `"spacing"` (default), `"extent"` or `"fit"`) and `gap` ([g1, g2], Fit to Extent's Minimum Gaps) (see [Sketch Rectangular Pattern's Distance Type](#sketch-rectangular-patterns-distance-type)) | a `patterns` record; 2 to 1000 instances in all; result `constraints` [the pattern's id] |

### Sketch commands > Sketch patterns

`sketch.circular_pattern` and `sketch.rectangular_pattern` add a
`patterns` record (its stored form, the solve's bindings, skipped
instances and freed patterns: [sketch](#sketch), `patterns`), and
`sketch.edit_pattern` changes one; the copies follow the originals and
add no degrees of freedom.

#### Sketch commands > Sketch patterns > Guided copies and size increments of sketch rectangular patterns

A row of copies that follows a curve, and copies whose size changes by a
step: a sketch `rectangular` pattern takes two optional fields, in
`sketch.rectangular_pattern` and in the stored record (left out when
unset; no new file version, so a MitCad that does not know them refuses
a design with one, as an unknown field):

```json
{"cmd": "sketch.rectangular_pattern", "sketch": "F3", "entities": ["c2", "c3", "c4", "c5"],
 "direction": [1, 0], "count": [5, 1], "spacing": [10, 10],
 "guide": {"curve": "c1", "point": "p7"}}
{"cmd": "sketch.rectangular_pattern", "sketch": "F1", "entities": ["c1"],
 "count": [5, 1], "spacing": [20, 10],
 "size_increment": {"dimension": "k3", "step": -2}}
```

- **`guide`**: `curve` a line, circle or arc of the sketch that is not
  patterned, `point` the guided point, a point of the originals that no
  curve keeps at a distance (not an arc's end; a slot's cap centre, a
  circle's centre). One row only (`count` [n, 1]). Each copy keeps the
  pitch along the first direction; its guided point slides along the
  second direction (its reach: `direction2`, or a quarter turn from the
  first) until it lies on the guide, and the points of the patterned
  curves centred on the guided point move with it (a cap arc's ends,
  which are the ends of the slot's sides), so the curves between them
  stretch. The solve binds the guided point's copy by `Slid` (the source
  point moved by the pitch, then any distance along the reach) and
  `PointOnCurve` to the guide (its whole line or circle), the points
  moving with it by `TurnedVector` (turned by nothing) next to it; the
  rest as for any copy, so the copies add no degrees of freedom and
  follow the guide, the originals and the spacing. Where a copy starts:
  the intersection of its reach with the guide line or arc nearest to its
  plain place. `sketch.rectangular_pattern` and `sketch.edit_pattern`
  refuse, in words, a guide that is no line, circle or arc (`a guide
  curve is a line, a circle or an arc`), a patterned one, a guided point
  that is not the originals' or an arc's end, two rows (`a pattern with a
  guide curve has one row: set the second quantity to 1`), a guide line
  along the reach, a reach that misses the guide line or arc (`the guide
  curve does not cross the second direction through every copy`) and one
  that meets it at two places equally near (`… the copy's place is
  ambiguous`). After every solved edit a guided copy that lies past the
  end of its guide line or arc refuses the edit (`the guide curve does not
  reach every copy of the pattern`). A guide curve or guided point
  deleted takes the guide away with a note (`the pattern's guide curve
  is gone: its copies are plain copies again`).

- **`size_increment`**: `dimension` a driving diameter or radius
  dimension of a patterned circle, `step` a value (signed; zero allowed),
  the pattern's own parameter `patterns[k5].size_increment` (its third
  value, after the two spacings) or a parameter named. The copy at
  `[i, j]` measures the dimension plus `step` times its copy order `(i -
  i0) + n1 (j - j0)` (`[i0, j0]` the originals' index, `n1` the first
  count; negative before the originals of a symmetric direction): a 12 mm
  circle with `"step": -2` and five instances gives 12, 10, 8, 6 and 4 mm.
  The solve binds each copy of the circle by `RadiusStep` to its source
  (its neighbour toward the originals), the step times the copies between
  them (halved for a diameter), instead of `EqualSize`. A size of zero or
  less is refused (`the size increment makes a copy's size zero or
  less`), when the pattern is made or edited and when the dimension or
  the step changes later. A dimension deleted takes the increment away
  with a note.

- **`sketch.edit_pattern`** takes `guide` and `size_increment` of a
  rectangular pattern in the same form, `null` taking either away (left
  out: kept); a circular pattern refuses them. The `sketch` query lists
  both on the pattern, with the step among `values`.

#### Sketch commands > Sketch patterns > Sketch Rectangular Pattern's Distance Type

`sketch.rectangular_pattern` and `sketch.edit_pattern` take, per
direction, what the direction's `spacing` value is:

- **`distance_type`**: `[t1, t2]`, each `"spacing"` (the default: from
  one instance to the next), `"extent"` (from the first instance
  position to the last: the step is the value divided by the count minus
  one; a symmetric direction's two outer positions; a direction of count
  1 has no step) or `"fit"` (Fit to Extent, below). Left out of
  `sketch.rectangular_pattern`: both `"spacing"`; left out of
  `sketch.edit_pattern`: as stored. A negative value goes against the
  direction in every type (Flip).

- **`gap`**: `[g1, g2]`, the Minimum Gaps of Fit to Extent (numbers,
  expressions or parameter names, zero or more; slots
  `patterns[k<n>].gap1` and `.gap2`, after the spacings and the size
  increment's step). Made with the first `"fit"` direction (0 when not
  given) and kept when the directions go back to `"spacing"` or
  `"extent"`.

- **Fit to Extent** (`"fit"`): the direction's count is computed, the
  given `count` for it is not read (any number from 1). It is as many
  complete instances of the originals as `|spacing|` holds, measured from
  the near edge of the first instance to the far edge of the last, each
  the originals' width plus the gap from the next, the originals
  included; odd for a symmetric direction. The width is the originals'
  range in the pattern's placement basis: along the first direction, of
  the coordinate a move along it changes and a move along the second
  direction keeps (and the other way round), so a grid at an angle packs
  its cells. Lines, circles, arcs, ellipses and elliptical arcs are
  measured exactly, splines by dense samples, fit point splines by their
  fit points, points as points. The step is the width plus the gap.
  Refused, with the reason in words: originals without width along the
  direction and a gap of 0 ("enter a Minimum Gap greater than zero"),
  originals wider than the extent, an extent that holds only the
  originals (no copy), more than 1000 instances, and a guide or a size
  increment with a `"fit"` direction (they change each copy's size).

- **Counts follow.** The count is computed whenever the patterns are
  synced (every sketch edit) and stored in the pattern. An edit whose
  solve gives the originals another width syncs and solves again; an
  evaluation with parameter values set outside the sketch (the extent, a
  dimension of the originals) makes the definition again for that
  evaluation when the count or the width changed, as an offset is made
  again (the `sketch` query and the next edit read that definition). A
  deleted copy's instance stays in `skipped` while it is an instance.

- **Stored:** `distance_type` is written only when a direction is not
  `"spacing"`, `gap` only once made; a pattern without them reads as
  Spacing in both directions. The `sketch` query's patterns carry both,
  and `values` lists the gaps after the spacings and the step.
