{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "sketch.set_spline_tangent",
  "type": "reference",
  "url": "/mitcad/0.98.0/commands/sketch.set_spline_tangent.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.98.0/commands/sketch.set_spline_tangent.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.98.0/schemas/sketch.set_spline_tangent.json)

## Native command JSON Schema

The tangent of a fit point of a spline through fit points: its own tangent (direction and length, dC/ds in the chord length: 1 is about the speed of an automatic tangent), the tip of its handle dragged to a place (the tip is a third of the neighboring stretch's chord along the tangent), or automatic again. The point stays; an inner point's two sides stay aligned. At an end a tangency holds, only the length changes; an end a smooth join holds is refused. The sketch query lists each fit point spline's handles. Its reference: model\_reference \{"command": "sketch.set\_spline\_tangent"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.set_spline_tangent" ` | Yes |  |  |
| ` curve ` | ` string ` | Yes | The fit point spline (c\<n\>) |  |
| ` point ` | ` string ` | Yes | Its fit point (p\<n\>) |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` automatic ` | ` boolean ` | No | The tangent automatic again | default: ` false ` |
| ` side ` | ` string ` | No | With to: the tip before the point or after it | default: ` "after" `; enum: ` ["before", "after"] ` |
| ` tangent ` | ` array ` of (` number `) | No | Its own tangent \[dx, dy\]: dC/ds in the chord length | minItems: ` 2 `; maxItems: ` 2 ` |
| ` to ` | ` array ` of (` number `) | No | Where the handle's tip is dragged to: \[x, y\] in mm, sketch coordinates (numbers only) | minItems: ` 2 `; maxItems: ` 2 ` |


### Structure: ` tangent `

- ` Array item ` — ` number `

### Structure: ` to `

- ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.set_spline_tangent",
    "curve": "c3",
    "point": "p2",
    "sketch": "F1",
    "to": [
      12,
      8
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "The tangent of a fit point of a spline through fit points: its own tangent (direction and length, dC/ds in the chord length: 1 is about the speed of an automatic tangent), the tip of its handle dragged to a place (the tip is a third of the neighboring stretch's chord along the tangent), or automatic again. The point stays; an inner point's two sides stay aligned. At an end a tangency holds, only the length changes; an end a smooth join holds is refused. The sketch query lists each fit point spline's handles. Its reference: model_reference {\"command\": \"sketch.set_spline_tangent\"}.",
  "examples": [
    {
      "cmd": "sketch.set_spline_tangent",
      "curve": "c3",
      "point": "p2",
      "sketch": "F1",
      "to": [
        12,
        8
      ]
    }
  ],
  "properties": {
    "automatic": {
      "default": false,
      "description": "The tangent automatic again",
      "type": "boolean"
    },
    "cmd": {
      "const": "sketch.set_spline_tangent"
    },
    "curve": {
      "description": "The fit point spline (c<n>)",
      "type": "string"
    },
    "point": {
      "description": "Its fit point (p<n>)",
      "type": "string"
    },
    "side": {
      "default": "after",
      "description": "With to: the tip before the point or after it",
      "enum": [
        "before",
        "after"
      ],
      "type": "string"
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "tangent": {
      "description": "Its own tangent [dx, dy]: dC/ds in the chord length",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "to": {
      "description": "Where the handle's tip is dragged to: [x, y] in mm, sketch coordinates (numbers only)",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "sketch",
    "curve",
    "point"
  ],
  "title": "sketch.set_spline_tangent",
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
| `sketch.set_spline_tangent` | `curve` (a `fitted_spline`), `point` (one of its fit points), and one of `tangent` [dx, dy] (its own tangent), `to` [x, y] with `side` (`after`, the default, or `before`: that handle's tip dragged to the place) or `automatic`: true (automatic again) | one undo step `Change Spline Tangent in <sketch>`; the point stays; refused for an equation curve, a projected or derived offset's spline, a point that is no fit point of the curve, a side without a tip, a tangent of no length, an end a `smooth` constraint holds and a handle whose length and direction its dimensions or relations hold (its `drag` is `fixed`); a `turn` handle keeps its length, a `length` one its direction; see [Tangent handles of fit point splines](#tangent-handles-of-fit-point-splines) |

### Sketch commands > Tangent handles of fit point splines

- An equation curve is a `fitted_spline` its formulas shape: the query
  lists no `handles` for it, and `sketch.set_spline_tangent` refuses an
  own tangent on it ("an equation curve follows its formulas and has no
  tangent handles: change its formulas"); `sketch.edit_equation_curve`
  changes it.

`sketch.set_spline_tangent`: `sketch`, `curve` (a `fitted_spline`),
`point` (one of its fit points) and one of `tangent` [dx, dy] (its own
tangent), `to` [x, y] with `side` (`after`, the default, or `before`:
that tip dragged to the place; the tangent is three times the tip's
offset over that side's chord, negated before the point) or `automatic`:
true (automatic again). One undo step, `Change Spline Tangent in
<sketch>`; the application's handle drag sends one per step and merges
them into one. The point stays. Where a tangent constraint holds the
end, only the length along its direction counts (a tip dragged back over
the point is refused). A handle keeps to its own relations as its
`drag` says: `length` keeps the direction, `turn` keeps the length and
takes the direction, and `fixed` is refused. Refused, with the reason in
words: another curve, a projected spline or one a derived offset
computes, an equation curve, a point that is no fit point of it, a side
without a tip, a tangent of no length, an end a smooth constraint holds,
and a handle whose length and direction its dimensions or relations
hold ("dimensions hold this handle's length and direction; change their
values to change the tangent"; for a tip coincident with a point "the
handle's tip is held on a point; move the point or delete the constraint
to change the tangent"). Auto Constrain with `dimensions` holds
every fit point tangent no handle relation frees with a driving
`handle_length` and `handle_angle` ([Auto Constrain holds every fit
point tangent](sketch-constraints.md#auto-constrain-holds-every-fit-point-tangent)).

```json
{"cmd": "sketch.set_spline_tangent", "sketch": "F1", "curve": "c1", "point": "p3", "to": [10, 20]}
```

Converting the sketch to a 3D sketch keeps an own tangent at an open
spline's start or end as a `free` end with that tangent; 3D sketch
splines have tangents at their ends only, so inner fit points' own
tangents become automatic there.

### Auto Constrain of a sketch > Auto Constrain holds every fit point tangent

- A handle whose length and direction the new dimensions hold does not
  move when dragged: its `drag` in the `sketch` query is `fixed` and
  `sketch.set_spline_tangent` refuses it in words ("Tangent handles of
  fit point splines" in [sketch-geometry.md](sketch-geometry.md)).
