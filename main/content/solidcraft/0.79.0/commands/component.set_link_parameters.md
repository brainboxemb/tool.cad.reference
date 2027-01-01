{
  "referenceBackend": "solidcraft",
  "referenceCategory": "component",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "component.set_link_parameters",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/component.set_link_parameters.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/component.set_link_parameters.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/component.set_link_parameters.json)

## Input JSON Schema

\`component.set\_link\_parameters\` parameters.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | [` ComponentRef `](#input-json-schema-type-componentref) | Yes | The linked component, by id or name. |  |
| ` parameters ` | ` object \| null ` | Yes | The new values: the design's parameter names to expressions (\`\{"length": "800 mm"\}\`). They replace the link's earlier ones; null or an empty object clears them. Values outside the limits the design declares are refused and nothing changes. |  |
| ` merge ` | ` boolean \| null ` | No | Change only the parameters given and keep the link's other values (default false: the given ones replace them all). \`parameters: \{"length": "800 mm"\}\` with \`merge: true\` is a change of the part's length alone. |  |


### Referenced types

#### Input JSON Schema type ComponentRef

` number \| string `

A component's id (a number) or its name.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "ComponentRef": {
      "description": "A component's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`component.set_link_parameters` parameters.",
  "properties": {
    "component": {
      "$ref": "#/$defs/ComponentRef",
      "description": "The linked component, by id or name."
    },
    "merge": {
      "description": "Change only the parameters given and keep the link's other values (default false: the\ngiven ones replace them all). `parameters: {\"length\": \"800 mm\"}` with `merge: true` is a\nchange of the part's length alone.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "parameters": {
      "additionalProperties": true,
      "description": "The new values: the design's parameter names to expressions (`{\"length\": \"800 mm\"}`).\nThey replace the link's earlier ones; null or an empty object clears them. Values outside\nthe limits the design declares are refused and nothing changes.",
      "type": [
        "object",
        "null"
      ]
    }
  },
  "required": [
    "component",
    "parameters"
  ],
  "title": "SetLinkParametersParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`component.set\_link\_parameters\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes | The component, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` parameters ` | ` object ` | Yes | The parameters the link keeps now. |  |
| ` updated ` | ` not specified ` | Yes | What Update Links reported for the component. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `component.set_link_parameters` returns.",
  "properties": {
    "component": {
      "description": "The component, by id.",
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
    },
    "parameters": {
      "additionalProperties": {
        "type": "string"
      },
      "description": "The parameters the link keeps now.",
      "type": "object"
    },
    "updated": {
      "description": "What Update Links reported for the component."
    }
  },
  "required": [
    "component",
    "parameters",
    "updated"
  ],
  "title": "SetLinkParametersResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
component: id or name of a component linked to a design; parameters: the design's parameter names to expressions ({"length": "800 mm"}; null or {} clears them); merge?: bool (default false: the given parameters replace the link's; true: change only these) → component, parameters, updated. Replaces the link's parameters and builds the part again with them on top of its configuration row, as one undo step; a value outside the limits the design declares (a parameter_range or allowed-values configuration rule) is refused naming the rule and nothing changes
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "update",
  "id": "component.set_link_parameters",
  "label": "Set Link Parameters",
  "panel": "",
  "params": "component: id or name of a component linked to a design; parameters: the design's parameter names to expressions ({\"length\": \"800 mm\"}; null or {} clears them); merge?: bool (default false: the given parameters replace the link's; true: change only these) → component, parameters, updated. Replaces the link's parameters and builds the part again with them on top of its configuration row, as one undo step; a value outside the limits the design declares (a parameter_range or allowed-values configuration rule) is refused naming the rule and nothing changes",
  "ribbon": [],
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
| 0.56.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
