{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.mirror",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.mirror.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.mirror.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.mirror.json)

## Native command JSON Schema

Mirrored copies with symmetric constraints. Its reference: model\_reference \{"command": "sketch.mirror"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` axis ` | ` string ` | Yes | A line (c\<n\>), or the sketch's own axis "x" or "y" |  |
| ` cmd ` | ` "sketch.mirror" ` | Yes |  |  |
| ` entities ` | ` array ` of (` string `) | Yes | The points and curves (p\<n\>, c\<n\>) |  |
| ` drawing_sketch ` | ` object ` | No | In place of sketch: a sketch under a drawing view, which the command edits as it edits a design sketch, in the sketch's own coordinates (true size, mm), changing nothing of the design; give either sketch or drawing\_sketch, not both |  |
| ` sketch ` | ` string ` | No | The sketch (a planar sketch's uid); give either sketch or drawing\_sketch, not both | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |


### Structure: ` drawing_sketch `

- ` drawing ` — ` string ` (required in this object): The drawing by uid or name
- ` sketch ` — ` integer ` (required in this object): The sketch's number in the view (the add\_drawing\_sketch result's sketch); minimum: ` 1 `
- ` view ` — ` integer ` (required in this object): The view's number on the drawing; minimum: ` 1 `

### Structure: ` entities `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "axis": "y",
    "cmd": "sketch.mirror",
    "entities": [
      "c1",
      "c2"
    ],
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Mirrored copies with symmetric constraints. Its reference: model_reference {\"command\": \"sketch.mirror\"}.",
  "examples": [
    {
      "axis": "y",
      "cmd": "sketch.mirror",
      "entities": [
        "c1",
        "c2"
      ],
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
    "axis": {
      "description": "A line (c<n>), or the sketch's own axis \"x\" or \"y\"",
      "type": "string"
    },
    "cmd": {
      "const": "sketch.mirror"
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
    "entities": {
      "description": "The points and curves (p<n>, c<n>)",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid); give either sketch or drawing_sketch, not both",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "entities",
    "axis"
  ],
  "title": "sketch.mirror",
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
| `sketch.mirror` | `entities`, `axis` (a line `c4`, or the sketch's own axis `"x"` or `"y"`, made in the same undo step when the sketch has none, see [Sketch axes and origin as entities](#sketch-axes-and-origin-as-entities)) | copies tied to their originals by symmetric constraints, each point of the copies held once (see [Mirror holds each point once](#mirror-holds-each-point-once)); an ellipse copy also keeps an equal minor radius, a conic copy its original's Rho; points on the axis are not copied and are held on it; the axis line among `entities` is left out (refused only when nothing else is left), and a point whose curve is mirrored too (a circle's centre picked with the circle) gets no symmetry of its own |

### Sketch-wide behaviour > Sketch axes and origin as entities

Constraints and dimensions refer to the sketch's own x and y axes and its
origin through entities that stand for them, made on demand the first
time something refers to them (`sketch.axis`):

- **Mirror about an axis:** `sketch.mirror` takes `"axis": "x"` or `"y"`
  as well as a line; the axis is made (as `sketch.axis` makes it) in the
  mirror's own undo step `Mirror in Sketch1`, and the copies are
  symmetric about it. Its made line's `c` id works as any line.

### Sketch commands > Mirror holds each point once

`sketch.mirror` ties each copy of a line, circle or arc to its original
so that every point of the copies is held once, also where the mirrored
curves share points (a slot's sides and end arcs, an offset, a chain of
lines and arcs, a mirror of an earlier mirror's copies). The copies
follow the originals and keep no freedom of their own; the sketch's
`redundant` lists none of the mirror's constraints.

**Auto Fix** ([Auto Fix](core.md#auto-fix), `auto_fix` of the sketch,
`Auto Fix Sketch1`) offers and fixes it: the timeline's `auto_fix` counts
it. It rewrites each such mirror's Symmetries as `sketch.mirror` chooses
them (`mirror_holds::hold_once`): a Symmetry kept as it is keeps its id,
the others go, the new constraints come after the sketch's others. It is
taken only when the sketch solves with the document's values to the same
places and radii with the same degrees of freedom, no conflict and fewer
redundant constraints (`held_once` in
`core/model-commands/src/document/auto_fix.rs`); else the warning stays and Auto
Fix says `holding each point once would change the sketch's shape or
freedom, or leave the repeats`. It never removes a dimension, a fixed
point, projected geometry or a constraint other than such a mirror's
Symmetries, and has no command or button of its own.

## Sketch Fillet on a mirrored arc

`sketch.fillet` at a corner of a circular arc that a `symmetric` of the
whole curve ties to another arc (as `sketch.mirror` ties a copied arc, or
such a constraint added directly, also one of the ends only) rounds only
the picked corner:

- Before the arc's end moves to the fillet, the symmetry moves to a new
  construction arc along the arc's old extent (its **full side**: the
  same centre and the old ends), as `sketch.trim` and `sketch.extend` do
  ([`whole_full_side`](../../../sketch/src/modify.rs)). The symmetry keeps
  its strength (`radii`, `centres`). So the other arc keeps its ends where
  they were, joined to its neighbours, and its own corners can be rounded
  in turn, by curves or by corner points, one after another in either
  order or all at once.

- Either arc of the pair, and either arc of a line–arc or arc–arc corner,
  is handled; a line's symmetry already moved to the line's full side
  ([Sketch Chamfer and Fillet keep
  midpoints](#sketch-chamfer-and-fillet-keep-midpoints)).

- The old corner stays as a point on the arc's circle. While the arc and
  its full side still share the arc's other end, the full side holds the
  corner there; the point-on-curve that a fillet of an arc otherwise adds
  is left out, as it would repeat that. A fillet at the arc's other end
  adds it, which ties the arc to the full side's circle.

- The sketch solves with no new conflict or repeat and the freedom it had;
  a later dimension change still moves both arcs together. Each fillet is
  one undo step.
