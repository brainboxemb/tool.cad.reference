{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "sketch.mirror",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/sketch.mirror.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/sketch.mirror.json)

Sketch commands

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/sketch.mirror.json)

## Native command JSON Schema

Mirrored copies with symmetric constraints. Its reference: model\_reference \{"command": "sketch.mirror"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` axis ` | ` string ` | Yes | A line (c\<n\>), or the sketch's own axis "x" or "y" |  |
| ` cmd ` | ` "sketch.mirror" ` | Yes |  |  |
| ` entities ` | ` array ` of (` string `) | Yes | The points and curves (p\<n\>, c\<n\>) |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |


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
  "properties": {
    "axis": {
      "description": "A line (c<n>), or the sketch's own axis \"x\" or \"y\"",
      "type": "string"
    },
    "cmd": {
      "const": "sketch.mirror"
    },
    "entities": {
      "description": "The points and curves (p<n>, c<n>)",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "sketch",
    "entities",
    "axis"
  ],
  "title": "sketch.mirror",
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
| `sketch.mirror` | `entities`, `axis` (a line `c4`, or the sketch's own axis `"x"` or `"y"`, made in the same undo step when the sketch has none, see [The sketch's axes and origin as entities](commands-2.md#the-sketchs-axes-and-origin-as-entities); mitcad#876) | copies with symmetric constraints (an ellipse copy also keeps an equal minor radius); points on the axis are shared; the axis line among `entities` is left out (refused only when nothing else is left), and a point whose curve is mirrored too (a circle's centre picked with the circle) gets no symmetry of its own, which would be redundant (mitcad#876); lines, circles and arcs that share points hold each point once (see [Mirror holds each point once](#mirror-holds-each-point-once-mitcad3491)) |

## Mirror holds each point once

`sketch.mirror` ties each copy of a line, circle or arc to its original
so that every point of the copies is held once, also where the mirrored
curves share points (a slot's sides and end arcs, an offset, a chain of
lines and arcs, a mirror of an earlier mirror's copies; GitHub
mitcad/Mitcad#1180). Before, each curve got a Symmetry of its own, and a
point two curves share was held twice: the sketch's `redundant` listed
the repeats ("Redundant: 22 constraints follow from the others" for a
slot and its offset mirrored and both mirrored again). The copies follow
the originals as before and keep no freedom of their own.

**Auto Fix** ([Auto Fix](#auto-fix), `auto_fix` of the sketch, `Auto Fix
Sketch1`) offers and fixes it: the timeline's `auto_fix` counts it. It
rewrites each such mirror's Symmetries as `sketch.mirror` now chooses them
(`mirror_holds::hold_once`): a Symmetry kept as it is keeps its id, the
others go, the new constraints come after the sketch's others. It is
taken only when the sketch solves with the document's values to the same
places and radii with the same degrees of freedom, no conflict and fewer
redundant constraints (`held_once` in
`core/model/src/document/auto_fix.rs`); else the warning stays and Auto
Fix says `holding each point once would change the sketch's shape or
freedom, or leave the repeats`. It never removes a dimension, a fixed
point, projected geometry or a constraint other than such a mirror's
Symmetries, and has no command or button of its own.

## The sketch's axes and origin as entities

Constraints and dimensions refer to the sketch's own x and y axes and its
origin through entities that stand for them (mitcad#500), made on demand
the first time something refers to them:

- **Mirror about an axis** (mitcad#876): `sketch.mirror` takes `"axis":
  "x"` or `"y"` as well as a line; the axis is made (as `sketch.axis`
  makes it) in the mirror's own undo step `Mirror in Sketch1`, and the
  copies are symmetric about it. Its made line's `c` id works as any
  line.
