{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.set_active",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.set_active.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.set_active.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.set_active.json)

## Native command JSON Schema

Makes constraints and dimensions inactive (kept, left out of the solve) or active again. Its reference: model\_reference \{"command": "sketch.set\_active"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.set_active" ` | Yes |  |  |
| ` items ` | ` array ` of (` string `) | Yes | The constraints and dimensions (k\<n\>) |  |
| ` active ` | ` boolean ` | No | Active | default: ` true ` |
| ` drawing_sketch ` | ` object ` | No | In place of sketch: a sketch under a drawing view, which the command edits as it edits a design sketch, in the sketch's own coordinates (true size, mm), changing nothing of the design; give either sketch or drawing\_sketch, not both |  |
| ` reason ` | ` string ` | No | Why inactive (with active false) |  |
| ` sketch ` | ` string ` | No | The sketch (a planar sketch's uid); give either sketch or drawing\_sketch, not both | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |


### Structure: ` drawing_sketch `

- ` drawing ` — ` string ` (required in this object): The drawing by uid or name
- ` sketch ` — ` integer ` (required in this object): The sketch's number in the view (the add\_drawing\_sketch result's sketch); minimum: ` 1 `
- ` view ` — ` integer ` (required in this object): The view's number on the drawing; minimum: ` 1 `

### Structure: ` items `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "active": false,
    "cmd": "sketch.set_active",
    "items": [
      "k4"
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
  "description": "Makes constraints and dimensions inactive (kept, left out of the solve) or active again. Its reference: model_reference {\"command\": \"sketch.set_active\"}.",
  "examples": [
    {
      "active": false,
      "cmd": "sketch.set_active",
      "items": [
        "k4"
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
    "active": {
      "default": true,
      "description": "Active",
      "type": "boolean"
    },
    "cmd": {
      "const": "sketch.set_active"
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
    "items": {
      "description": "The constraints and dimensions (k<n>)",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "reason": {
      "description": "Why inactive (with active false)",
      "type": "string"
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid); give either sketch or drawing_sketch, not both",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "items"
  ],
  "title": "sketch.set_active",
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
| `sketch.set_active` | `items` (constraints and dimensions, `k3`), `active` (default true), `reason` (optional, with `active` false: stored as `inactive_reason`) | inactive ones are kept but left out of the solve; activating is refused, the sketch left as it was, when the sketch then does not solve ("the activated constraints can't hold with other constraints of the sketch (in conflict: 1)") or an activated one is implied by the others; an equal spacing and its spacing dimension go together (activating the dimension activates its equal spacing; deactivating the dimension alone leaves the equal spacing); `made` lists the items whose state changed; undo step `Activate in Sketch1` / `Deactivate in Sketch1` (see [Inactive constraints and dimensions](sketch-constraints.md#inactive-constraints-and-dimensions)) |

### Sketch commands > Partly implied and redundant constraints

- **A constraint implied only in part is kept.** `sketch.add_constraint`
  (and `sketch.add_dimension`, `sketch.set_driven`, `sketch.set_active`
  and the holds of Move/Copy) refuse what the others imply in full: it
  raises the solve's redundant count and takes no degree of freedom away
  (`SketchEdit::require_needed` with `edit::Freedom`). A person reads one
  whole message for each kind of change (`conflict::implied`): "the new
  constraint would over-constrain the sketch: it takes no freedom away,
  the others already fix all it constrains", "the new dimension … (it can
  be added as a driven dimension)"; the agents' detail is "the new
  constraint would over-constrain the sketch: it takes no freedom away,
  the others already fix all it constrains (a dimension can be added as
  driven)". A constraint that contradicts the others is refused by what
  blocks it ("… can't hold with the new constraint", [Conflicting
  constraints](sketch-constraints.md#conflicting-constraints)). One that
  raises the count but takes at least one degree of freedom away is
  added: the centre of an arc tangent to two parallel offset lines slides
  along the corner's bisector (its radius is free); a `coincident` of the
  centre with the corner is two equations of which one (the centre on the
  bisector) follows from the tangents, and it fixes the radius. Where
  removing earlier geometric constraints brings the count back, they go in
  its favour first ([A constraint replacing a redundant
  one](sketch-constraints.md#a-constraint-replacing-a-redundant-one));
  else its redundant part is listed in `redundant` like any other, and
  undo, the constraint list and the sketch's status show it as any
  constraint.

# Sketch constraints and dimensions

The commands that add, change and remove constraints and dimensions
(`sketch.add_constraint`, `sketch.add_dimension`, `sketch.set_dimension`,
`sketch.set_driven`, `sketch.set_signed`, `sketch.set_diameter`,
`sketch.set_active`, `sketch.remove`) and the `sketch` query that reports
the degrees of freedom have their entries in
[sketch-geometry.md](sketch-geometry.md). This file has the rules those
commands follow, the kinds of constraints and dimensions with more to say
than a line of the definition, and the entries of Equal Spacing, Auto
Constrain and Show Dimensions.

### Adding constraints and dimensions > Inactive constraints and dimensions

In the definition, an inactive constraint or dimension has
`"active": false` and an optional `inactive_reason`, both written only
for an inactive one:

- `sketch.set_active` sets the flag: `{"cmd": "sketch.set_active",
  "sketch": "F1", "items": ["k7", "k9"], "active": true}`; `active` false
  with an optional `reason`. Activating is refused, the sketch left as it
  was, when the sketch then does not solve (`cannot be activated: the
  Vertical on a line can't hold with the activated constraints`, then
  `[conflicts: k3]` on its last line; see [Conflicting
  constraints](#conflicting-constraints)) or when an activated one is
  implied by the others (over-constraining, as `sketch.add_constraint`
  refuses it). One undo step, `Activate in Sketch1` or `Deactivate in
  Sketch1`. An equal spacing takes its spacing dimension with it either
  way, and activating the spacing dimension activates its equal spacing,
  since it applies only with it; deactivating the dimension alone leaves
  the equal spacing. A copy (`sketch.move` with `copy`) of an inactive
  constraint is inactive too.
