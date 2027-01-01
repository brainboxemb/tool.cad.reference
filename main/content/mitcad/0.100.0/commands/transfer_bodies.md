{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "transfer_bodies",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/transfer_bodies.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/transfer_bodies.json)

Moving items between components \> Body transfers: body\_transfer

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/transfer_bodies.json)

## Native command JSON Schema

Body Transfer: moves bodies into an existing component on the timeline. Result: uid, name (the transfer feature), component, component\_name, bodies. The transfer\_bodies query lists the components they can go into. Its reference: model\_reference \{"command": "transfer\_bodies"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of (` string `) | Yes | The bodies (body uids, F2.b0) |  |
| ` cmd ` | ` "transfer_bodies" ` | Yes |  |  |
| ` destination ` | ` object ` | Yes | The component they go into |  |
| ` name ` | ` string ` | No | The transfer feature's name |  |
| ` source_occurrence ` | ` string ` | No | Where they are seen; default the first path to their component: occurrence ids from the root, "O1/O4"; "" the root itself |  |


### Structure: ` bodies `

- ` Array item ` — ` string `

### Structure: ` destination `

- ` component ` — ` string ` (required in this object): The component (C2) or its name
- ` occurrence ` — ` string `: Where it is seen: an occurrence path from the root; default its first path

### Upstream examples (not replay-verified)

```json
[
  {
    "bodies": [
      "F2.b0"
    ],
    "cmd": "transfer_bodies",
    "destination": {
      "component": "C2",
      "occurrence": "O1"
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Body Transfer: moves bodies into an existing component on the timeline. Result: uid, name (the transfer feature), component, component_name, bodies. The transfer_bodies query lists the components they can go into. Its reference: model_reference {\"command\": \"transfer_bodies\"}.",
  "examples": [
    {
      "bodies": [
        "F2.b0"
      ],
      "cmd": "transfer_bodies",
      "destination": {
        "component": "C2",
        "occurrence": "O1"
      }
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
      "const": "transfer_bodies"
    },
    "destination": {
      "additionalProperties": false,
      "description": "The component they go into",
      "properties": {
        "component": {
          "description": "The component (C2) or its name",
          "type": "string"
        },
        "occurrence": {
          "description": "Where it is seen: an occurrence path from the root; default its first path",
          "type": "string"
        }
      },
      "required": [
        "component"
      ],
      "type": "object"
    },
    "name": {
      "description": "The transfer feature's name",
      "type": "string"
    },
    "source_occurrence": {
      "description": "Where they are seen; default the first path to their component: occurrence ids from the root, \"O1/O4\"; \"\" the root itself",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "bodies",
    "destination"
  ],
  "title": "transfer_bodies",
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

Moving items between components > Body transfers: body_transfer

| Command | Fields | Result |
|---|---|---|
| `transfer_bodies` | `bodies`, `source_occurrence` (optional: where they are seen, the first path to their component by default), `destination`: `{"component": "C2" or a name, "occurrence": "O2/O4"}` (the occurrence path optional, as `source_occurrence`), `name` (optional: the feature's) | `uid`, `name` (the transfer feature's), `component`, `component_name`, `bodies` |

## Selection sets

- **A moved item takes its members along**, in the undo step that moves
  it: the features (and the bodies they made) that `move_to_component`
  (into new components or a `destination`) or
  `move_history_into_component` puts into another component are placed by
  the occurrence path that leads there now, and so are the bodies a
  `transfer_bodies` moves (seen at its source's path: at its
  destination's); an occurrence reparented (`reparent_occurrence`) takes
  the paths through it along (the occurrence's own member and what it
  places); Save Component as Design with Replace renames the members'
  references as it renames the comments'. A member that becomes one the
  set has already is kept once. Undo puts them back with the move. Deleting
  or rolling back a body transfer later does not take its bodies' members
  back to the source.

### Moving items between components > Body transfers: body_transfer

A `body_transfer` feature (`features/body_transfer.rs`) moves bodies of
another component into its own component, an existing one, at its point
of the timeline. [Moving features into
components](#moving-features-into-components) moves the features that
made the bodies, as if they had been made in the destination; Create
Components from Bodies makes a new component of each body. A body
transfer moves only the bodies, from where it is on the timeline:

```json
{"cmd": "transfer_bodies", "bodies": ["F2.b0"], "destination": {"component": "C2", "occurrence": "O1"}}
{"query": "transfer_bodies", "bodies": ["F2.b0"]}
```

| Query | Fields | Result |
|---|---|---|
| `transfer_bodies` | `bodies`, `source_occurrence` (optional) | `component`, `name` (the bodies' component), `source_occurrence`, `bodies` (`uid`, `name`), `destinations`: every placed component by occurrence path, the root first, as `move_to_component`'s rows (`component`, `name`, `occurrence`, `path`, `parent_occurrence`, `eligible`, `reason`) |

## Remove Component: remove_component

- **From the feature on** the placement is not in the `components` query's
  tree and counts, `instances`, bills of materials and other counts,
  interference and mass, what a link to the design brings, and the
  destinations of Move to Component and `transfer_bodies`. Whether the
  occurrence is `visible` does not matter. The bodies left in a component
  whose every placement is ended are in no query, print plate or file of the
  whole design (`properties`, the print checks, `export` without `bodies`);
  one named in `bodies` is still measured or written, in the component's own
  coordinates (`Document::removed_bodies`). An automatic cut scope passes the
  placement over; one that names it fails as for a component not placed there yet.
