{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "add_construction_set",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/add_construction_set.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/add_construction_set.json)

Construction sets

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/add_construction_set.json)

## Native command JSON Schema

Adds a named construction set to a component: a Browser group that collects the sketches, 3D sketches, construction geometry and surface bodies made in that component while the set is active. Organization only: the items keep their component, timeline place and references. Activating it also activates its component. One undo step that recomputes nothing. Result: name, component, active. Its reference: model\_reference \{"command": "add\_construction\_set"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "add_construction_set" ` | Yes |  |  |
| ` activate ` | ` boolean ` | No | Make it the active set (and its component the active component) | default: ` true ` |
| ` component ` | ` string ` | No | Its component (uid or name); the active component when left out |  |
| ` name ` | ` string ` | No | Its name, unique in the design; the next free ConstructionSet\<n\> when left out |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "add_construction_set",
    "name": "Guides"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds a named construction set to a component: a Browser group that collects the sketches, 3D sketches, construction geometry and surface bodies made in that component while the set is active. Organization only: the items keep their component, timeline place and references. Activating it also activates its component. One undo step that recomputes nothing. Result: name, component, active. Its reference: model_reference {\"command\": \"add_construction_set\"}.",
  "examples": [
    {
      "cmd": "add_construction_set",
      "name": "Guides"
    }
  ],
  "properties": {
    "activate": {
      "default": true,
      "description": "Make it the active set (and its component the active component)",
      "type": "boolean"
    },
    "cmd": {
      "const": "add_construction_set"
    },
    "component": {
      "description": "Its component (uid or name); the active component when left out",
      "type": "string"
    },
    "name": {
      "description": "Its name, unique in the design; the next free ConstructionSet<n> when left out",
      "type": "string"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "add_construction_set",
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

Construction sets

| Command | Fields | Effect |
|---|---|---|
| `add_construction_set` | `name` (the next free `ConstructionSet<n>` when left out or empty), `component` (uid or name; the active component when left out), `activate` (default true) | undo step `Add Construction Set Guides`; with `activate` the set becomes the active one (the set active before is not any more) and its component the active component; refused: a name another set has, a component linked from another file or around a design edited in place; result `name`, `component`, `active` |
