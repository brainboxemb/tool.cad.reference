{
  "referenceBackend": "solidcraft",
  "referenceCategory": "component",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "component.activate.parent",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/component.activate.parent.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/component.activate.parent.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/component.activate.parent.json)

## Input JSON Schema

Make the parent of the active component the active one, at the placement the active one sits in: one level up a call, the design at the top. Refused while the design itself is active. A change of what is active, not an undo step. Replies as \`component.activate\` does.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Make the parent of the active component the active one, at the placement the active one sits\nin: one level up a call, the design at the top. Refused while the design itself is active. A\nchange of what is active, not an undo step. Replies as `component.activate` does.",
  "title": "ActivateParentParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`component.activate\` and \`component.activate.parent\` return.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` active ` | ` integer ` | Yes | The active component now, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `component.activate` and `component.activate.parent` return.",
  "properties": {
    "active": {
      "description": "The active component now, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "active"
  ],
  "title": "ActivateResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
no parameters → active: activates the parent of the active component, at the placement the active one sits in (one level up a call; the design at the top); refused while the design itself is active
```

```json
{
  "disabled_reason": "the design is active: it has no parent to return to",
  "enabled": false,
  "icon": "finish_edit",
  "id": "component.activate.parent",
  "label": "Activate Parent",
  "panel": "",
  "params": "no parameters → active: activates the parent of the active component, at the placement the active one sits in (one level up a call; the design at the top); refused while the design itself is active",
  "ribbon": [
    {
      "group": "Active Component",
      "in_menu": false,
      "label": "Parent",
      "tab": "Model"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
