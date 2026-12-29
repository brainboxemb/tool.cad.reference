{
  "referenceBackend": "solidcraft",
  "referenceCategory": "component",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "component.from_bodies",
  "type": "reference",
  "url": "/solidcraft/0.77.0/commands/component.from_bodies.html"
}

[Registry JSON](../../../../solidcraft/0.77.0/commands/component.from_bodies.json) · [Exact engine.describe JSON](../../../../solidcraft/0.77.0/describe/component.from_bodies.json)

## Input JSON Schema

Make one new component per body, in the active component and named after the body, and move each body into its component, keeping it where it is in the world. All or nothing, one undo step; refused while the timeline is rolled back.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | [` DefinitionBodies `](#input-json-schema-type-definitionbodies) | Yes | The bodies, by name. |  |


### Referenced types

#### Input JSON Schema type DefinitionBodies

` array ` of (` string `)

1 to 1000 different body names. minItems: ` 1 `; maxItems: ` 1000 `

- ` Array item ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "DefinitionBodies": {
      "description": "1 to 1000 different body names.",
      "items": {
        "type": "string"
      },
      "maxItems": 1000,
      "minItems": 1,
      "type": "array",
      "uniqueItems": true
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Make one new component per body, in the active component and named after the body, and move\neach body into its component, keeping it where it is in the world. All or nothing, one undo\nstep; refused while the timeline is rolled back.",
  "properties": {
    "bodies": {
      "$ref": "#/$defs/DefinitionBodies",
      "description": "The bodies, by name."
    }
  },
  "required": [
    "bodies"
  ],
  "title": "FromBodiesParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`component.from\_bodies\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` components ` | ` array ` of ([` BodyComponent `](#output-json-schema-type-bodycomponent)) | Yes | The new components, in the order of \`bodies\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` components `

- ` Array item ` — [` BodyComponent `](#output-json-schema-type-bodycomponent)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type BodyComponent

` object `

One component \`component.from\_bodies\` made.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body it holds, by name. |  |
| ` component ` | ` integer ` | Yes | The new component, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` feature ` | ` integer ` | Yes | The Body Transfer feature that moved the body, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "BodyComponent": {
      "description": "One component `component.from_bodies` made.",
      "properties": {
        "body": {
          "description": "The body it holds, by name.",
          "type": "string"
        },
        "component": {
          "description": "The new component, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "feature": {
          "description": "The Body Transfer feature that moved the body, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "component",
        "body",
        "feature"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `component.from_bodies` returns.",
  "properties": {
    "components": {
      "description": "The new components, in the order of `bodies`.",
      "items": {
        "$ref": "#/$defs/BodyComponent"
      },
      "type": "array"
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
    "components"
  ],
  "title": "FromBodiesResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
bodies: [names] → one new component per body in the active component, named after it; a Body Transfer feature moves each body into its component and keeps it where it is in the world. All or none, in one undo step; refused while the timeline is rolled back → components: [{component, body, feature}] in the order of bodies
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "component",
  "id": "component.from_bodies",
  "label": "Create Components from Bodies",
  "panel": "",
  "params": "bodies: [names] → one new component per body in the active component, named after it; a Body Transfer feature moves each body into its component and keeps it where it is in the world. All or none, in one undo step; refused while the timeline is rolled back → components: [{component, body, feature}] in the order of bodies",
  "ribbon": [
    {
      "group": "Components",
      "in_menu": false,
      "label": "From Bodies",
      "tab": "Assemble"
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
| 0.77.0 (current) | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
