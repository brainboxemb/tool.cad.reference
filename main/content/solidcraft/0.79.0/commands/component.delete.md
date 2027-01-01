{
  "referenceBackend": "solidcraft",
  "referenceCategory": "component",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "component.delete",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/component.delete.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/component.delete.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/component.delete.json)

## Input JSON Schema

Delete a component, or several together, with their subcomponents, placements and features, as one undo step. Refused for the design itself, and for a tree that supplies a body transfer recorded outside it. Features outside them that fail without them stay and are named in \`failing\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | [` ComponentRef `](#input-json-schema-type-componentref) | No | One component, by id or name. Not with \`components\`. |  |
| ` components ` | [` ComponentList `](#input-json-schema-type-componentlist) | No | Several components, by id or name, deleted together: the design is computed once after the last, where a call for each computes it every time. Not with \`component\`. |  |


### Referenced types

#### Input JSON Schema type ComponentList

` array ` of ([` ComponentRef `](#input-json-schema-type-componentref))

Components, each by id or name. minItems: ` 1 `; maxItems: ` 10000 `

- ` Array item ` — [` ComponentRef `](#input-json-schema-type-componentref)

#### Input JSON Schema type ComponentRef

` number \| string `

A component's id (a number) or its name.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "ComponentList": {
      "description": "Components, each by id or name.",
      "items": {
        "$ref": "#/$defs/ComponentRef"
      },
      "maxItems": 10000,
      "minItems": 1,
      "type": "array"
    },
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
  "anyOf": [
    {
      "required": [
        "component"
      ]
    },
    {
      "required": [
        "components"
      ]
    }
  ],
  "description": "Delete a component, or several together, with their subcomponents, placements and features, as\none undo step. Refused for the design itself, and for a tree that supplies a body transfer\nrecorded outside it. Features outside them that fail without them stay and are named in\n`failing`.",
  "not": {
    "required": [
      "component",
      "components"
    ]
  },
  "properties": {
    "component": {
      "$ref": "#/$defs/ComponentRef",
      "description": "One component, by id or name. Not with `components`."
    },
    "components": {
      "$ref": "#/$defs/ComponentList",
      "description": "Several components, by id or name, deleted together: the design is computed once after the\nlast, where a call for each computes it every time. Not with `component`."
    }
  },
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
| ` deleted ` | ` array ` of (` integer `) | Yes | The components removed, by id: those asked for and everything inside them. |  |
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
      "description": "The components removed, by id: those asked for and everything inside them.",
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
component: id or name, or components: [ids or names] (deleted together: the design is computed once, not once for each); deletes it, its subcomponents, their placements and features, the joints and motion records on those placements, and the components' images and decals; a part that a component outside it still places stays. Timeline folders it empties go too, and the design becomes active when the active component went. Refused for the design itself, for a component a linked design keeps, and for one that supplies a body transfer recorded outside it → deleted: component ids, features: feature ids
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "delete",
  "id": "component.delete",
  "label": "Delete Component",
  "panel": "",
  "params": "component: id or name, or components: [ids or names] (deleted together: the design is computed once, not once for each); deletes it, its subcomponents, their placements and features, the joints and motion records on those placements, and the components' images and decals; a part that a component outside it still places stays. Timeline folders it empties go too, and the design becomes active when the active component went. Refused for the design itself, for a component a linked design keeps, and for one that supplies a body transfer recorded outside it → deleted: component ids, features: feature ids",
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
| 0.75.0 | metadata changed | input: modified, output: modified |
| 0.74.0 | unchanged | unchanged |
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
