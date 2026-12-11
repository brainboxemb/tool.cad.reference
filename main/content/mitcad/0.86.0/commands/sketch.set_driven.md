{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "sketch.set_driven",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/sketch.set_driven.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/sketch.set_driven.json)

Sketch commands

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/sketch.set_driven.json)

## Native command JSON Schema

Makes a dimension driven or driving. Its reference: model\_reference \{"command": "sketch.set\_driven"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.set_driven" ` | Yes |  |  |
| ` dimension ` | ` string ` | Yes | The dimension (k\<n\>) |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` driven ` | ` boolean ` | No | Driven (true) or driving | default: ` true ` |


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
  "properties": {
    "cmd": {
      "const": "sketch.set_driven"
    },
    "dimension": {
      "description": "The dimension (k<n>)",
      "type": "string"
    },
    "driven": {
      "default": true,
      "description": "Driven (true) or driving",
      "type": "boolean"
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

Sketch commands

| Command | Fields | Notes |
|---|---|---|
| `sketch.set_driven` | `dimension`, `driven` (default true) | driving again keeps the measured value; driven, its own parameter becomes its reference parameter |

## Values

- A driven sketch dimension has a read-only **reference parameter**
  (mitcad#231): the next free `d<n>`, commented `Sketch1 length (driven)`,
  kind `reference` in the `parameters` query, owned by the sketch. Its
  value is what the dimension measures, set each time the sketch solves;
  its expression is that value as a number. It can be renamed and used in
  expressions; `set_parameter` with a value, an expression or a unit is
  refused. `sketch.set_dimension` on the dimension makes it driving, and
  the reference becomes its model parameter under the same name;
  `sketch.set_driven` makes a driving dimension's own parameter its
  reference, keeping the name.

### Sketch commands > Rounded corners of offsets and partly implied constraints

- **A constraint implied only in part is kept.** `sketch.add_constraint`
  (and `sketch.add_dimension`, `sketch.set_driven`, `sketch.set_active`
  and the holds of Move/Copy) refuse what the others imply in full: it
  raises the solve's redundant count and takes no degree of freedom away
  (`SketchEdit::require_needed` with `edit::Freedom`; "the new constraint
  would over-constrain the sketch: it takes no freedom away, the others
  already fix all it constrains (a dimension can be added as driven)"; a
  person reads one whole message for each kind of change, `conflict::implied`
  since mitcad#3303: "the new constraint would over-constrain the sketch:
  it takes no freedom away, the others already fix all it constrains", "the
  new dimension … (it can be added as a driven dimension)", the sentence
  above being the agents' detail). A
  constraint that contradicts the others is refused by what blocks it
  ("… can't hold with the new constraint", [Conflicting
  constraints](#conflicting-constraints)). One that raises the count but
  takes at least one degree of freedom away is added: the centre of an arc
  tangent to two parallel offset lines slides along the corner's bisector
  (its radius is free); a `coincident` of the centre with the corner is two
  equations of which one (the centre on the bisector) follows from the
  tangents, and it fixes the radius. Before, it was refused as if the
  others fixed all it constrains. Where removing older geometric
  constraints brings the count back, they still go in its favour first
  ([A constraint that replaces one it makes
  redundant](#a-constraint-that-replaces-one-it-makes-redundant)); else
  its redundant part is listed in `redundant` like any other, and undo,
  the constraint list and the sketch's status show it as any constraint.

## Tangent distance from a line that cuts the circle

- **Made driving.** `sketch.set_driven` with `driven: false`, or
  `sketch.set_dimension` with a value, on such a driven dimension whose
  value is negative makes it `inside` first: it then drives the depth,
  starting from the depth it measures. Its reference parameter becomes its
  parameter as before, now reading the positive depth; when other
  parameters use it, the result's `notes` say so ("the dimension now
  measures how far the circle reaches across the line, a positive value:
  what uses its value reads that from now on"), with the parameters in the
  note's detail.

## Make Driven and Make Driving on a sketch dimension

`sketch.set_driven` (`dimension`, `driven`, default true) is one undo step
named by the switch: **Make Driven in Sketch1** when it makes a driving
dimension driven, **Make Driving in Sketch1** when it makes a driven one
driving (before, both were "Change Dimension in Sketch1"), as
`sketch3d.set_driven` names its steps. Driving again keeps the measured
value; a driving dimension that would over-constrain the sketch is refused
in words and the dimension stays driven. The sketch's context menu on one
selected dimension sends it (app/COMMANDS.md, Sketch Dimension).
