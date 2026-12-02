{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "components_from_bodies",
  "type": "reference",
  "url": "/mitcad/0.79.0/commands/components_from_bodies.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.79.0/commands/components_from_bodies.json)

Components and occurrences \> Component commands and queries

[Schema-only JSON](../../../../mitcad/0.79.0/schemas/components_from_bodies.json)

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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Components and occurrences > Component commands and queries

| Command | Fields | Result |
|---|---|---|
| `components_from_bodies` | `bodies` | `components`: `feature`, `component`, `name` |

## Components and occurrences

- **New components.** `create_component` makes an empty one placed in the
  active component. The operation `new_component` of extrude, revolve,
  the primitives and base features, and combine's `new_component`, make a
  component placed in the feature's component (identity; beside it when
  its design policy takes no components, [Design policy](commands-2.md#design-policy)), named
  `Component<n>`, holding the bodies the feature creates (a combine: its
  target); editing the operation away removes it (refused while something
  was added to it), and deleting the feature deletes it unless something
  else is in it. `components_from_bodies` adds, per body, a
  `component_from_bodies` feature in the body's component: the body moves
  into a new component named after it, where it is, keeping its id and
  name; later features on it belong to that component. The features
  that made a body can move into a component with it instead
  ([Moving features into components](commands-2.md#moving-features-into-components)).

## Gear Drive

**What it makes.** In the drive's component, in its coordinates:

- **Bevel pair:** one `gear` feature with `pair` (its back on the xy
  plane, its apex along z), its two gears each moved into a component of
  its own (`components_from_bodies`); each turns on a revolute joint
  whose axis points towards the apex, the second at `-(z1/z2)` times the
  first (`gear`).
