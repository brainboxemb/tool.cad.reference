{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "sketch.set_active",
  "type": "reference",
  "url": "/mitcad/0.82.0/commands/sketch.set_active.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.82.0/commands/sketch.set_active.json)

Sketch commands

[Schema-only JSON](../../../../mitcad/0.82.0/schemas/sketch.set_active.json)

## Native command JSON Schema

Makes constraints and dimensions inactive (kept, left out of the solve) or active again. Its reference: model\_reference \{"command": "sketch.set\_active"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.set_active" ` | Yes |  |  |
| ` items ` | ` array ` of (` string `) | Yes | The constraints and dimensions (k\<n\>) |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` active ` | ` boolean ` | No | Active | default: ` true ` |
| ` reason ` | ` string ` | No | Why inactive (with active false) |  |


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
  "properties": {
    "active": {
      "default": true,
      "description": "Active",
      "type": "boolean"
    },
    "cmd": {
      "const": "sketch.set_active"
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
      "description": "The sketch (a planar sketch's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "sketch",
    "items"
  ],
  "title": "sketch.set_active",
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
| `sketch.set_active` | `items` (constraints and dimensions, `k3`), `active` (default true), `reason` (optional, with `active` false) | inactive ones are kept but left out of the solve; activating is refused when the sketch then does not solve or is over-constrained; `made` lists the items whose state changed; undo step `Activate in Sketch1` / `Deactivate in Sketch1` (see [Inactive constraints and dimensions](commands-2.md#inactive-constraints-and-dimensions)) |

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

## Inactive constraints and dimensions

In the definition, an inactive constraint or dimension has
`"active": false` and an optional `inactive_reason`, both written only
for an inactive one:

- `sketch.set_active` sets the flag: `{"cmd": "sketch.set_active",
  "sketch": "F1", "items": ["k7", "k9"], "active": true}`; `active` false
  with an optional `reason`. Activating is refused, the sketch left as it
  was, when the sketch then does not solve (`cannot be activated: the
  Vertical on a line can't hold with the activated constraints`, then
  `[conflicts: k3]` on its last line; see [Conflicting
  constraints](commands.md#conflicting-constraints)) or when an
  activated one is implied by the others (over-constraining, as
  `sketch.add_constraint` refuses it). One undo step, `Activate in Sketch1`
  or `Deactivate in Sketch1`. An equal spacing takes its spacing
  dimension with it either way, and activating the spacing dimension
  activates its equal spacing, since it applies only with it; deactivating
  the dimension alone leaves the equal spacing (mitcad#723). A copy
  (`sketch.move` with `copy`) of an inactive constraint is inactive too.
