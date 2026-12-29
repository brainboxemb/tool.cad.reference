{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "sketch.set_driven",
  "type": "reference",
  "url": "/mitcad/0.98.0/commands/sketch.set_driven.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.98.0/commands/sketch.set_driven.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.98.0/schemas/sketch.set_driven.json)

## Native command JSON Schema

Makes a dimension driven or driving. Its reference: model\_reference \{"command": "sketch.set\_driven"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.set_driven" ` | Yes |  |  |
| ` dimension ` | ` string ` | Yes | The dimension (k\<n\>) |  |
| ` drawing_sketch ` | ` object ` | No | In place of sketch: a sketch under a drawing view, which the command edits as it edits a design sketch, in the sketch's own coordinates (true size, mm), changing nothing of the design; give either sketch or drawing\_sketch, not both |  |
| ` driven ` | ` boolean ` | No | Driven (true) or driving | default: ` true ` |
| ` sketch ` | ` string ` | No | The sketch (a planar sketch's uid); give either sketch or drawing\_sketch, not both | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |


### Structure: ` drawing_sketch `

- ` drawing ` — ` string ` (required in this object): The drawing by uid or name
- ` sketch ` — ` integer ` (required in this object): The sketch's number in the view (the add\_drawing\_sketch result's sketch); minimum: ` 1 `
- ` view ` — ` integer ` (required in this object): The view's number on the drawing; minimum: ` 1 `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.set_driven",
    "dimension": "k3",
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Makes a dimension driven or driving. Its reference: model_reference {\"command\": \"sketch.set_driven\"}.",
  "examples": [
    {
      "cmd": "sketch.set_driven",
      "dimension": "k3",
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
    "cmd": {
      "const": "sketch.set_driven"
    },
    "dimension": {
      "description": "The dimension (k<n>)",
      "type": "string"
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
    "driven": {
      "default": true,
      "description": "Driven (true) or driving",
      "type": "boolean"
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid); give either sketch or drawing_sketch, not both",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "dimension"
  ],
  "title": "sketch.set_driven",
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

Sketch commands > Texts in exported files

| Command | Fields | Notes |
|---|---|---|
| `sketch.set_driven` | `dimension`, `driven` (default true) | driven: it only measures, and its own parameter becomes its reference parameter under the same name; driving again: it takes the value it measures, and a driving dimension that would over-constrain the sketch is refused in words and stays driven; asking for the state it has changes nothing; undo step `Make Driven in Sketch1` (with `driven` true) or `Make Driving in Sketch1` (see [Make Driven and Make Driving on a sketch dimension](#make-driven-and-make-driving-on-a-sketch-dimension)) |

## Values

- A driven sketch dimension has a read-only **reference parameter**:
  the next free `d<n>`, commented `Sketch1 length (driven)`,
  kind `reference` in the `parameters` query, owned by the sketch. Its
  value is what the dimension measures, set each time the sketch solves;
  its expression is that value as a number. It can be renamed and used in
  expressions; `set_parameter` with a value, an expression or a unit is
  refused. `sketch.set_dimension` on the dimension makes it driving, and
  the reference becomes its model parameter under the same name;
  `sketch.set_driven` makes a driving dimension's own parameter its
  reference, keeping the name.

### Sketch commands > Make Driven and Make Driving on a sketch dimension

`sketch.set_driven` (`dimension`, `driven`, default true) is one undo step
named by the switch: **Make Driven in Sketch1** with `driven` true, **Make
Driving in Sketch1** with `driven` false, as `sketch3d.set_driven` names
its steps. Making it driven turns its own parameter into its reference
parameter under the same name. Driving again keeps the measured value; a
driving dimension that would over-constrain the sketch is refused in
words and the dimension stays driven. The sketch's context menu on one
selected dimension sends it (app/COMMANDS.md, Sketch Dimension).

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
  its favour first ([A constraint that replaces one it makes
  redundant](sketch-constraints.md#a-constraint-that-replaces-one-it-makes-redundant));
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

### Kinds of sketch dimensions > Tangent distance from a line that cuts the circle

- **Made driving.** `sketch.set_driven` with `driven: false`, or
  `sketch.set_dimension` with a value, on such a driven dimension whose
  value is negative makes it `inside` first: it then drives the depth,
  starting from the depth it measures. Its reference parameter becomes its
  parameter, reading the positive depth; when other parameters use it,
  the result's `notes` say so ("the dimension now measures how far the
  circle reaches across the line, a positive value: what uses its value
  reads that from now on"), with the parameters in the note's detail.
