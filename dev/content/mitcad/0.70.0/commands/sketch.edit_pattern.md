{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "sketch.edit_pattern",
  "type": "reference",
  "url": "/mitcad/0.70.0/commands/sketch.edit_pattern.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.70.0/commands/sketch.edit_pattern.json)

Sketch commands

[Schema-only JSON](../../../../mitcad/0.70.0/schemas/sketch.edit_pattern.json)

## Native command JSON Schema

Changes a pattern; the copies follow. Its reference: model\_reference \{"command": "sketch.edit\_pattern"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.edit_pattern" ` | Yes |  |  |
| ` pattern ` | ` string ` | Yes | The pattern (k\<n\>) |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` angle ` | ` number \| string ` | No | A circular pattern's angle: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` center ` | ` string ` \| ` array ` of (` number \| string `) | No | A circular pattern's centre: an existing point "p\<n\>", or \[x, y\] for a new point; a coordinate is a number (mm) or a text, an expression of parameters ("w", "w/2", "h + 3"), kept as a dimension from the sketch's origin so that the point follows the parameters (model\_reference \{"section": "Point coordinates as expressions"\}) |  |
| ` count ` | ` integer \| array ` | No | n, or \[n1, n2\] |  |
| ` direction ` | ` array ` of (` number `) | No | A rectangular pattern's first direction | minItems: ` 2 `; maxItems: ` 2 ` |
| ` direction2 ` | ` array \| null ` | No | A rectangular pattern's second direction; null: a quarter turn from the first | minItems: ` 2 `; maxItems: ` 2 ` |
| ` entities ` | ` array ` of (` string `) | No | The originals |  |
| ` spacing ` | ` array ` of (` number \| string `) | No | A rectangular pattern's spacing | minItems: ` 2 `; maxItems: ` 2 ` |


### Structure: ` center `

- ` oneOf 1 ` — ` string `: pattern: ` "^p[0-9]+$" `
- ` oneOf 2 ` — ` array ` of (` number \| string `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number \| string `

### Structure: ` direction `

- ` Array item ` — ` number `

### Structure: ` direction2 `

- ` Array item ` — ` number `

### Structure: ` entities `

- ` Array item ` — ` string `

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
      "description": "A circular pattern's centre: an existing point \"p<n>\", or [x, y] for a new point; a coordinate is a number (mm) or a text, an expression of parameters (\"w\", \"w/2\", \"h + 3\"), kept as a dimension from the sketch's origin so that the point follows the parameters (model_reference {\"section\": \"Point coordinates as expressions\"})",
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
    "entities": {
      "description": "The originals",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "pattern": {
      "description": "The pattern (k<n>)",
      "type": "string"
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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Sketch commands

| Command | Fields | Notes |
|---|---|---|
| `sketch.edit_pattern` | `pattern` (`k5`), and any of `count` (n, or [n1, n2]), `angle`, `spacing`, `direction`, `direction2` (`null`: back to a quarter turn from the first; left out: kept), `center` (as `sketch.circular_pattern`'s), `entities` (the originals) | the copies follow |

## Values

- **A sketch pattern's spacing (either direction) or circular angle may
  use a driven dimension of its own sketch** (mitcad#2057), directly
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

### Feature definitions > sketch

- `patterns`: copy groups, `{"id": "k5", "type": "circular", "center":
  "p3", "count": 6, "angle": "d4", "entities": ["c2", "p7"], "copies":
  [{"index": [1, 0], "entities": {"c2": "c9", "p7": "p10"}}, …]}` or
  `{"type": "rectangular", "direction": [1, 0], "count": [3, 2], "symmetric":
  [true, false],
  "spacing": ["d5", "d6"], …}`, with `"direction2": [0.5, 0.866]` when its
  second direction is not a quarter turn counter-clockwise from the first
  (mitcad#1969; left out otherwise, and in older files). Each solve binds every copy to its
  original with the pattern's transform (solver constraints `Translated`,
  `Rotated`, `TurnedDirection`, `EqualSize`; not stored as constraints),
  so the copies follow the originals and add no degrees of freedom. Each
  copy is bound through its neighbour instance one step toward the
  originals (mitcad#677), so the solve's cost grows about linearly with
  the copies. Slots
  `patterns[k5].angle`, `.spacing1`, `.spacing2`. A new count regenerates
  the copies, keeping those that stay. A `symmetric` direction (an odd
  count) has the originals at its middle instance: the copies' indices
  count from the end against the direction, and the originals are the
  instance `[count / 2, 0]`. Copies cannot be patterned again or moved on
  their own.
  - **Copies deleted, patterns freed** (mitcad#2007, GitHub
    mitcad/Mitcad#432). `sketch.remove` of a copy (a curve or a point of
    one instance, while its original stays) leaves that instance out:
    its index goes into the record's `skipped` (`"skipped": [[2, 0]]`,
    sorted; left out when none, and in older files; no new file version,
    and an older MitCad refuses a design with one, as an unknown field),
    the pattern makes it
    no more, and the copies of that instance not deleted stay where they
    are as plain sketch geometry. The pattern stays editable:
    `sketch.edit_pattern` keeps each skip while its index is still an
    instance (a smaller count drops the skips past it; a larger one again
    makes that instance anew). Deleting the last copy, every instance
    left out while an original stays (one `sketch.remove` or several),
    removes the pattern as Free Pattern does, in the same command and undo
    step (mitcad#2058, GitHub mitcad/Mitcad#471): the originals stay as
    plain sketch geometry, the edit releases the pattern's spacing or
    angle parameters that nothing else uses, and the `notes` say `the
    pattern was removed with its last copy` (the agents' text: `pattern k5
    was removed with its last copy`). Every sketch edit does this
    (`SketchEdit::sync_patterns`), so a design saved with such a record
    (0.66.0) loses it, with the same note, on the next edit of that
    sketch; opening it changes nothing. Deleting an original still takes
    all its copies. `sketch.trim`, `sketch.extend`, `sketch.fillet` and
    `sketch.chamfer` on a pattern's curve (an original or a copy) first
    free that pattern, as `sketch.remove` of the pattern (`k5`) does, in
    the same undo step (`SketchEdit::free_patterns_of`): the record goes,
    and since the solve bound the copies to their originals without stored
    constraints, every curve keeps its id, shape, shared points and the
    user's constraints; nothing makes the copies again afterwards. The
    command's `notes` say `the pattern's copies are now plain sketch
    geometry` (one for each pattern freed; the agents' text names it,
    `pattern k5's copies are now plain sketch geometry`). Before, a deleted
    or trimmed copy was made again after the edit (a trim left a stray
    piece beside it). Tests:
    `core/model-tests/sketch/src/sketch_pattern_free_2007_tests.rs`,
    `core/model-tests/sketch/src/sketch_pattern_last_copy_2058_tests.rs`,
    `core/model-tests/files/src/sketch_pattern_last_copy_reported_2058_tests.rs`
    (a reported design, from `MITCAD_MITCAD_REPORTED`),
    `tools/ui-sketch-pattern-free-test.sh`,
    `app.ui-windows-sketch-pattern-free` and
    `app.ui-macos-sketch-pattern-free`.

## Equal spacing in sketches

- Refused, with nothing changed: anchors that are all instances
  (originals or copies) of one sketch pattern (its spacing governs them:
  `sketch.edit_pattern`), and, like other constraints and driving
  dimensions, a spacing the other constraints already imply (redundant) or
  contradict (conflicting).

## Point coordinates as expressions in 3D sketches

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
