{
  "referenceBackend": "solidcraft",
  "referenceCategory": "component",
  "referenceKind": "command",
  "referenceVersion": "0.74.0",
  "title": "component.delete",
  "type": "reference",
  "url": "/solidcraft/0.74.0/commands/component.delete.html"
}

[Registry JSON](../../../../solidcraft/0.74.0/commands/component.delete.json) · [Exact engine.describe JSON](../../../../solidcraft/0.74.0/describe/component.delete.json)

## Input JSON Schema

Delete a component with its subcomponents, placements and features. Refused for the design itself, and for a tree that supplies a body transfer recorded outside it. Features outside it that fail without it stay and are named in \`failing\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | [` ComponentRef `](#input-json-schema-type-componentref) | Yes | The component, by id or name. |  |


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
  "description": "Delete a component with its subcomponents, placements and features. Refused for the design\nitself, and for a tree that supplies a body transfer recorded outside it. Features outside it\nthat fail without it stay and are named in `failing`.",
  "properties": {
    "component": {
      "$ref": "#/$defs/ComponentRef",
      "description": "The component, by id or name."
    }
  },
  "required": [
    "component"
  ],
  "title": "DeleteParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`component.delete\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` deleted ` | ` array ` of (` integer `) | Yes | The components removed, by id: it and everything inside it. |  |
| ` features ` | ` array ` of (` integer `) | Yes | The features that were inside them, by id. |  |
| ` failing ` | ` array \| null ` | No | Features outside them that worked before and fail now (a plane made on the component's origin, a sketch on that plane, an extrude of the sketch). Absent when there are none. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` deleted `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` failing `

- ` Array item ` — [` FailingFeature `](#output-json-schema-type-failingfeature)

### Structure: ` features `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type FailingFeature

` object `

A feature that worked before a change and now fails to build.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` error ` | ` string ` | Yes | Why it fails. |  |
| ` feature ` | ` string ` | Yes | The feature's name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "FailingFeature": {
      "description": "A feature that worked before a change and now fails to build.",
      "properties": {
        "error": {
          "description": "Why it fails.",
          "type": "string"
        },
        "feature": {
          "description": "The feature's name.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "feature",
        "error"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `component.delete` returns.",
  "properties": {
    "deleted": {
      "description": "The components removed, by id: it and everything inside it.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "failing": {
      "description": "Features outside them that worked before and fail now (a plane made on the component's\norigin, a sketch on that plane, an extrude of the sketch). Absent when there are none.",
      "items": {
        "$ref": "#/$defs/FailingFeature"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "features": {
      "description": "The features that were inside them, by id.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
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
    "deleted",
    "features"
  ],
  "title": "DeleteResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
component: deletes it, its subcomponents, their placements and features, the joints and motion records on those placements, and the components' images and decals; a part that a component outside it still places stays. Timeline folders it empties go too, and the design becomes active when the active component went. Refused for the design itself, for a component a linked design keeps, and for one that supplies a body transfer recorded outside it → deleted: component ids, features: feature ids
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "delete",
  "id": "component.delete",
  "label": "Delete Component",
  "panel": "",
  "params": "component: deletes it, its subcomponents, their placements and features, the joints and motion records on those placements, and the components' images and decals; a part that a component outside it still places stays. Timeline folders it empties go too, and the design becomes active when the active component went. Refused for the design itself, for a component a linked design keeps, and for one that supplies a body transfer recorded outside it → deleted: component ids, features: feature ids",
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
| 0.74.0 (current) | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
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
