{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.edit_pattern",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.edit_pattern.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.edit_pattern.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.edit_pattern.json)

## Native command JSON Schema

Changes a pattern; the copies follow. Its reference: model\_reference \{"command": "sketch.edit\_pattern"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.edit_pattern" ` | Yes |  |  |
| ` pattern ` | ` string ` | Yes | The pattern (k\<n\>) |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` angle ` | ` number \| string ` | No | A circular pattern's angle: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` center ` | ` string ` \| ` array ` of (` number \| string `) | No | A circular pattern's center: an existing point "p\<n\>", or \[x, y\] for a new point; a coordinate is a number (mm) or a text, an expression of parameters ("w", "w/2", "h + 3"), kept as a dimension from the sketch's origin so that the point follows the parameters (model\_reference \{"section": "Point coordinates as expressions"\}) |  |
| ` count ` | ` integer \| array ` | No | n, or \[n1, n2\] |  |
| ` direction ` | ` array ` of (` number `) | No | A rectangular pattern's first direction | minItems: ` 2 `; maxItems: ` 2 ` |
| ` direction2 ` | ` array \| null ` | No | A rectangular pattern's second direction; null: a quarter turn from the first | minItems: ` 2 `; maxItems: ` 2 ` |
| ` distance_type ` | ` array ` of (` enum `) | No | A rectangular pattern's Distance Types, as sketch.rectangular\_pattern's | minItems: ` 2 `; maxItems: ` 2 ` |
| ` entities ` | ` array ` of (` string `) | No | The originals |  |
| ` gap ` | ` array ` of (` number \| string `) | No | A rectangular pattern's Minimum Gaps, as sketch.rectangular\_pattern's | minItems: ` 2 `; maxItems: ` 2 ` |
| ` guide ` | ` object \| null ` | No | A rectangular pattern's guide, as sketch.rectangular\_pattern's; null takes it away |  |
| ` radial_count ` | ` integer ` | No | A circular pattern's rows outward | minimum: ` 1 ` |
| ` radial_spacing ` | ` number \| string ` | No | A circular pattern's distance between radial rows: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` size_increment ` | ` object \| null ` | No | A rectangular pattern's size increment, as sketch.rectangular\_pattern's; null takes it away |  |
| ` spacing ` | ` array ` of (` number \| string `) | No | A rectangular pattern's spacing | minItems: ` 2 `; maxItems: ` 2 ` |
| ` symmetric ` | ` boolean \| array ` | No | The originals in the middle (an odd count): a circular pattern's true or false, a rectangular pattern's \[bool, bool\] |  |


### Structure: ` center `

- ` oneOf 1 ` — ` string `: pattern: ` "^p[0-9]+$" `
- ` oneOf 2 ` — ` array ` of (` number \| string `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number \| string `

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

### Structure: ` spacing `

- ` Array item ` — ` number \| string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.edit_pattern",
    "count": 8,
    "pattern": "k5",
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes a pattern; the copies follow. Its reference: model_reference {\"command\": \"sketch.edit_pattern\"}.",
  "examples": [
    {
      "cmd": "sketch.edit_pattern",
      "count": 8,
      "pattern": "k5",
      "sketch": "F1"
    }
  ],
  "properties": {
    "angle": {
      "description": "A circular pattern's angle: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "center": {
      "description": "A circular pattern's center: an existing point \"p<n>\", or [x, y] for a new point; a coordinate is a number (mm) or a text, an expression of parameters (\"w\", \"w/2\", \"h + 3\"), kept as a dimension from the sketch's origin so that the point follows the parameters (model_reference {\"section\": \"Point coordinates as expressions\"})",
      "oneOf": [
        {
          "pattern": "^p[0-9]+$",
          "type": "string"
        },
        {
          "items": {
            "type": [
              "number",
              "string"
            ]
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        }
      ]
    },
    "cmd": {
      "const": "sketch.edit_pattern"
    },
    "count": {
      "description": "n, or [n1, n2]",
      "type": [
        "integer",
        "array"
      ]
    },
    "direction": {
      "description": "A rectangular pattern's first direction",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "direction2": {
      "description": "A rectangular pattern's second direction; null: a quarter turn from the first",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": [
        "array",
        "null"
      ]
    },
    "distance_type": {
      "description": "A rectangular pattern's Distance Types, as sketch.rectangular_pattern's",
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
      "description": "The originals",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "gap": {
      "description": "A rectangular pattern's Minimum Gaps, as sketch.rectangular_pattern's",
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
      "description": "A rectangular pattern's guide, as sketch.rectangular_pattern's; null takes it away",
      "type": [
        "object",
        "null"
      ]
    },
    "pattern": {
      "description": "The pattern (k<n>)",
      "type": "string"
    },
    "radial_count": {
      "description": "A circular pattern's rows outward",
      "minimum": 1,
      "type": "integer"
    },
    "radial_spacing": {
      "description": "A circular pattern's distance between radial rows: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "size_increment": {
      "description": "A rectangular pattern's size increment, as sketch.rectangular_pattern's; null takes it away",
      "type": [
        "object",
        "null"
      ]
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "spacing": {
      "description": "A rectangular pattern's spacing",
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
      "description": "The originals in the middle (an odd count): a circular pattern's true or false, a rectangular pattern's [bool, bool]",
      "type": [
        "boolean",
        "array"
      ]
    }
  },
  "required": [
    "cmd",
    "sketch",
    "pattern"
  ],
  "title": "sketch.edit_pattern",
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
| `sketch.edit_pattern` | `pattern` (`k5`), and any of `count` (n, or [n1, n2]), `angle`, `spacing`, `direction`, `direction2` (`null`: back to a quarter turn from the first; left out: kept), `center` (as `sketch.circular_pattern`'s), `entities` (the originals), `symmetric` (a circular pattern's bool, a rectangular one's [b1, b2]), `radial_count` and `radial_spacing` (a circular pattern's; a spacing stays stored when the rows go back to one), `guide` and `size_increment` (a rectangular pattern's, `null` takes one away, left out: kept; a circular pattern refuses them), `distance_type` and `gap` (a rectangular pattern's; left out: as stored) | the copies follow (the stored record and what a new count keeps: [sketch](#sketch), `patterns`); see [Sketch patterns](#sketch-patterns) |

## Values

- **A sketch pattern's spacing (either direction) or circular angle may
  use a driven dimension of its own sketch**, directly
  (`sketch.edit_pattern` with `"spacing": ["d5", 10]`) or through
  parameters (its own `d6` set to `d5`), as a driving dimension does: the
  pattern is solved in the stages above, left out of the first ones (its
  copies stay where they are) and put back once the driven dimensions it
  uses are measured, so the copies are placed by the measured value and
  follow it in the same recompute. A pattern that uses a reference moves
  only its copies: the originals need not be fully constrained. A pattern
  whose copies can move what a driven dimension it uses measures (a
  driven dimension that measures a copy, a copy constrained or
  dimensioned to the measured geometry) is a circular dependency, refused
  the same way with the pattern named (`Sketch1: the pattern k8 (d3, d4)
  uses d3 and can move what the driven dimension k7 (d3) measures, so d3
  would depend on itself. A pattern's spacing or angle can use …`), at the
  command and in a recompute. Pattern counts are plain numbers, not
  values. A 3D sketch's planar patterns keep the rule above.

## 3D sketch coordinates as expressions

**Planar position fields.** A field that is only read once cannot follow
parameters, and a text in it is refused in words: `sketch.move`'s `by`
(`"by" of a move is read once, so it cannot follow parameters: give
numbers`), `from`, `to` and `rotate`'s `center` (`… give numbers or an
existing point`), and `sketch.scale`'s `center`. A circular pattern's
`center` (`sketch.circular_pattern`, `sketch.edit_pattern`) is a point of
the sketch: written with an expression, the new centre point is held by
signed `horizontal_distance` and `vertical_distance` dimensions from the
origin in both coordinates (a number coordinate as a length of its own,
`"0 mm"`) instead of being fixed, so that the pattern follows the
parameters:

```json
{"cmd": "sketch.circular_pattern", "sketch": "F1", "entities": ["c1"], "center": ["w/2", 0], "count": 6}
```

#### Feature definitions > sketch > Patterns of a sketch

- `patterns`: copy groups (`pattern.rs`), `{"id": "k5", "type":
  "circular", "center": "p3", "count": 6, "angle": "d4", "entities":
  ["c2", "p7"], "copies": [{"index": [1, 0], "entities": {"c2": "c9",
  "p7": "p10"}}, …]}` or `{"type": "rectangular", "direction": [1, 0],
  "count": [3, 2], "symmetric": [true, false], "spacing": ["d5", "d6"],
  …}`, with `"direction2": [0.5, 0.866]` when its second direction is not
  a quarter turn counter-clockwise from the first (left out otherwise).
  Slots `patterns[k5].angle`, `.spacing1`, `.spacing2`.
  - Each solve binds every copy to its original with the pattern's
    transform (solver constraints `Translated`, `Rotated`,
    `TurnedDirection`, `EqualSize`; not stored as constraints), so the
    copies follow the originals and add no degrees of freedom. Each copy
    is bound through its neighbour instance one step toward the originals,
    so the solve's cost grows about linearly with the copies.
  - A new count makes the copies again, keeping those that stay. A
    `symmetric` direction (an odd count) has the originals at its middle
    instance: the copies' indices count from the end against the
    direction, and the originals are the instance `[count / 2, 0]`.
    Copies cannot be patterned again or moved on their own.
  - A rectangular record may also have a guide curve (`guide`), a size
    increment (`size_increment`), a `distance_type` per direction and a
    `gap` ([Guided copies and size increments of sketch rectangular
    patterns](#guided-copies-and-size-increments-of-sketch-rectangular-patterns),
    [Sketch Rectangular Pattern's Distance
    Type](#sketch-rectangular-patterns-distance-type)).
  - **Circular patterns: Symmetric and radial rows.** A circular record
    may have `"symmetric": true` (an odd `count`: the originals are the
    instance `[count / 2, 0]`, the others turned to both sides, the first
    and last `angle / 2` from the originals for a partial angle; a full
    turn stays an evenly spaced ring) and `"radial_count": 3,
    "radial_spacing": "d7"` (rows outward: the instance `[k, j]` is the
    k-th turn moved `j` radial spacings outward along the line from
    `center` through the middle of the originals' points, turned with it;
    slot `patterns[k5].radial_spacing`, positive). Each key is left out at
    its default (false, 1, none). The angle is signed (negative:
    clockwise), so a flipped direction is a negative angle and an
    expression-driven angle keeps working. An outer row's copy is bound by
    solver constraints `MovedOut` (its first point that no curve keeps at
    a distance: turned and moved outward along the line through the middle
    of the source's points, which follows the originals and the centre)
    and `TurnedVector` (its other points next to that one as the source's
    are), with `TurnedDirection` and `EqualSize` as above, so the copies
    keep the originals' shape and size at every radius and add no degrees
    of freedom. Radial rows need the originals' middle away from the
    centre (refused otherwise: `radial rows need the patterned objects
    away from the center`).
  - **Copies deleted, patterns freed.** `sketch.remove` of a copy (a curve
    or a point of one instance, while its original stays) leaves that
    instance out: its index goes into the record's `skipped` (`"skipped":
    [[2, 0]]`, sorted; left out when none), the pattern makes it no more,
    and the copies of that instance not deleted stay where they are as
    plain sketch geometry. The pattern stays editable:
    `sketch.edit_pattern` keeps each skip while its index is still an
    instance (a smaller count drops the skips past it; a larger one makes
    that instance anew).
  - Deleting the last copy, every instance left out while an original
    stays (one `sketch.remove` or several), removes the pattern as Free
    Pattern does, in the same command and undo step: the originals stay as
    plain sketch geometry, the edit releases the pattern's spacing or
    angle parameters that nothing else uses, and the `notes` say `the
    pattern was removed with its last copy` (the agents' text: `pattern k5
    was removed with its last copy`). Every sketch edit does this
    (`SketchEdit::sync_patterns`), so a design saved with a record whose
    every instance is left out loses it, with the same note, on the next
    edit of that sketch; opening it changes nothing. Deleting an original
    takes all its copies.
  - `sketch.trim`, `sketch.extend`, `sketch.fillet` and `sketch.chamfer`
    on a pattern's curve (an original or a copy) first free that pattern,
    as `sketch.remove` of the pattern (`k5`) does, in the same undo step
    (`SketchEdit::free_patterns_of`): the record goes, and as the solve
    bound the copies to their originals without stored constraints, every
    curve keeps its id, shape, shared points and the user's constraints;
    nothing makes the copies again afterwards. The command's `notes` say
    `the pattern's copies are now plain sketch geometry` (one for each
    pattern freed; the agents' text names it, `pattern k5's copies are now
    plain sketch geometry`).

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

## Equal spacing in sketches

- Refused, with nothing changed: anchors that are all instances
  (originals or copies) of one sketch pattern (its spacing governs them:
  `sketch.edit_pattern`), a spacing (or its dimension) the other
  constraints imply, even in part: any rise of the redundant count
  (redundant, "the equal spacing would over-constrain the sketch: …",
  naming the constraints it follows from in the detail;
  `require_spacing_needed`), unlike a plain constraint, which is added
  while it still takes a degree of freedom away ([A constraint replacing
  a redundant one](#a-constraint-replacing-a-redundant-one)); and a
  spacing the others contradict (conflicting).
  An equal spacing is never removed to make room for a new constraint
  ([A constraint replacing a redundant
  one](#a-constraint-replacing-a-redundant-one)).
