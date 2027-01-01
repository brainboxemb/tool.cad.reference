{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "components_from_bodies",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/components_from_bodies.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/components_from_bodies.json)

Components and occurrences \> Component commands and queries

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/components_from_bodies.json)

## Native command JSON Schema

Makes a component of each body, the body moved into it. Result: components (feature, component, name each). Its reference: model\_reference \{"command": "components\_from\_bodies"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of (` string `) | Yes | The bodies (body uids, F2.b0) |  |
| ` cmd ` | ` "components_from_bodies" ` | Yes |  |  |


### Structure: ` bodies `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "bodies": [
      "F2.b0",
      "F5.b0"
    ],
    "cmd": "components_from_bodies"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Makes a component of each body, the body moved into it. Result: components (feature, component, name each). Its reference: model_reference {\"command\": \"components_from_bodies\"}.",
  "examples": [
    {
      "bodies": [
        "F2.b0",
        "F5.b0"
      ],
      "cmd": "components_from_bodies"
    }
  ],
  "properties": {
    "bodies": {
      "description": "The bodies (body uids, F2.b0)",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "cmd": {
      "const": "components_from_bodies"
    }
  },
  "required": [
    "cmd",
    "bodies"
  ],
  "title": "components_from_bodies",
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

Components and occurrences > Component commands and queries

| Command | Fields | Result |
|---|---|---|
| `components_from_bodies` | `bodies` (body uids) | `components`, one per body: `feature` (its `component_from_bodies`), `component`, `name` |

## Gear Drive

**What it makes.** In the drive's component, in its coordinates:

- **Bevel pair:** one `gear` feature with `pair` (its back on the xy
  plane, its apex along z), its two gears each moved into a component of
  its own (`components_from_bodies`); each turns on a revolute joint
  whose axis points towards the apex, the second at `-(z1/z2)` times the
  first (`gear`).

## Components and occurrences

- **New components.** `create_component` makes an empty one placed in the
  active component. `new_components` of [extrude and
  revolve](solid-features.md#new-bodies-and-new-components) makes one for
  each selected area. The operation `new_component` of extrude, revolve,
  the primitives and base features, and combine's `new_component`, make a
  component placed in the feature's component (identity; beside it when
  its design policy takes no components, [Design policy](core.md#design-policy)), named
  `Component<n>`, holding the bodies the feature creates (a combine: its
  target); editing the operation away removes it (refused while something
  was added to it), and deleting the feature deletes it unless something
  else is in it. `components_from_bodies` adds, per body, a
  `component_from_bodies` feature in the body's component: the body moves
  into a new component named after it, where it is, keeping its id and
  name; later features on it belong to that component. The features
  that made a body can move into a component with it instead
  ([Moving features into components](#moving-features-into-components)).

### Components and occurrences > Component features: component_from_bodies, capture_position

- `component_from_bodies`: `bodies` (body uids of its own component). It
  makes a new component, placed where the bodies are, and the bodies move
  into it with their ids and names; `components_from_bodies` adds one per
  body. Its name is `ComponentFromBodies<n>`; the component is named after
  the body.

## Moving items between components

Three operations move model content from one component to another
without changing where anything is in the design: Move to Component
moves features (and the bodies they make) into a new or an existing
component, `reparent_occurrence` moves an occurrence under another
parent, and a Body Transfer moves bodies alone, at its point of the
timeline. Create Components from Bodies (`components_from_bodies`)
moves a body into a new component without the features that made it.
