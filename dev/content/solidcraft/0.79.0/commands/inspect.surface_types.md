{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "inspect.surface_types",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/inspect.surface_types.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/inspect.surface_types.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/inspect.surface_types.json)

## Input JSON Schema

Show or hide the Surface Types colours (\`inspect.surface\_types\`), the Inspect panel's toggle.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` enabled ` | ` boolean ` | No | True colours every face by how the kernel holds it, false shows the model's own looks; left out, the command toggles them. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Show or hide the Surface Types colours (`inspect.surface_types`), the Inspect panel's toggle.",
  "properties": {
    "enabled": {
      "description": "True colours every face by how the kernel holds it, false shows the model's own looks;\nleft out, the command toggles them.",
      "type": "boolean"
    }
  },
  "title": "SurfaceTypesParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`inspect.surface\_types\` returns: whether the Surface Types colours are shown now.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` enabled ` | ` boolean ` | Yes | Whether every face is coloured by how the kernel holds it. A view setting: never saved with the design, and no appearance is changed. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `inspect.surface_types` returns: whether the Surface Types colours are shown now.",
  "properties": {
    "enabled": {
      "description": "Whether every face is coloured by how the kernel holds it. A view setting: never saved\nwith the design, and no appearance is changed.",
      "type": "boolean"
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
    "enabled"
  ],
  "title": "SurfaceTypesResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
enabled?: bool (omitted: toggle); colours every face by the surface label the kernel stores it on (plane, cylinder, ..., B-spline, NURBS), in the component colours' palette, without changing appearances
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "inspect.surface_types",
  "label": "Surface Types",
  "panel": "INSPECT",
  "params": "enabled?: bool (omitted: toggle); colours every face by the surface label the kernel stores it on (plane, cylinder, ..., B-spline, NURBS), in the component colours' palette, without changing appearances",
  "ribbon": [
    {
      "group": "Check",
      "in_menu": true,
      "label": "Surface Types",
      "tab": "Inspect"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": false,
    "pressed": false
  },
  "tab": "SOLID"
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
| 0.61.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
