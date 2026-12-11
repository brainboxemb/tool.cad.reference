{
  "referenceBackend": "solidcraft",
  "referenceCategory": "component",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "component.physical_override",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/component.physical_override.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/component.physical_override.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/component.physical_override.json)

## Input JSON Schema

Set or clear the mass values robot exports use for a component's own bodies (a bought motor modelled as a solid block). Its nested components keep theirs. Give none to clear them. Properties and the bill of materials keep the mass worked out from the bodies.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | [` IdOrName `](#input-json-schema-type-idorname) | Yes | The component, by id or name. Not the root design. |  |
| ` com ` | ` array \| null ` | No | Centre of mass in mm, in the component's frame. Default: worked out from its bodies. | default: ` null `; minItems: ` 3 `; maxItems: ` 3 ` |
| ` inertia ` | ` array \| null ` | No | Inertia about the centre of mass, kg m², along the component's axes: xx, yy, zz, xy, xz, yz. Default: worked out from its bodies, scaled by the mass. | default: ` null `; minItems: ` 6 `; maxItems: ` 6 ` |
| ` mass ` | ` number \| null ` | No | Mass in kg. Required with \`com\` or \`inertia\`. | default: ` null `; format: ` "double" ` |


### Structure: ` com `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` inertia `

- ` Array item ` — ` number `: format: ` "double" `

### Referenced types

#### Input JSON Schema type IdOrName

` number \| string `

A feature's id (a number) or its name.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "IdOrName": {
      "description": "A feature's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Set or clear the mass values robot exports use for a component's own bodies (a bought motor\nmodelled as a solid block). Its nested components keep theirs. Give none to clear them.\nProperties and the bill of materials keep the mass worked out from the bodies.",
  "properties": {
    "com": {
      "default": null,
      "description": "Centre of mass in mm, in the component's frame. Default: worked out from its bodies.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": [
        "array",
        "null"
      ]
    },
    "component": {
      "$ref": "#/$defs/IdOrName",
      "description": "The component, by id or name. Not the root design."
    },
    "inertia": {
      "default": null,
      "description": "Inertia about the centre of mass, kg m², along the component's axes: xx, yy, zz, xy, xz, yz.\nDefault: worked out from its bodies, scaled by the mass.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 6,
      "minItems": 6,
      "type": [
        "array",
        "null"
      ]
    },
    "mass": {
      "default": null,
      "description": "Mass in kg. Required with `com` or `inertia`.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    }
  },
  "required": [
    "component"
  ],
  "title": "PhysicalOverrideParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`component.physical\_override\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes | The component, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` mass ` | ` number \| null ` | No | The mass now saved in kg. Absent when cleared. | format: ` "double" ` |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `component.physical_override` returns.",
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
    "mass": {
      "description": "The mass now saved in kg. Absent when cleared.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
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
    "component"
  ],
  "title": "PhysicalOverrideResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
component; mass?: kg; com?: [x, y, z] mm; inertia?: [xx, yy, zz, xy, xz, yz] kg m² (omit all to clear): what robot exports use for the component's own bodies
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "measure",
  "id": "component.physical_override",
  "label": "Mass Override",
  "panel": "",
  "params": "component; mass?: kg; com?: [x, y, z] mm; inertia?: [xx, yy, zz, xy, xz, yz] kg m² (omit all to clear): what robot exports use for the component's own bodies",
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
| [0.61.0](../../0.61.0/commands/component.physical_override.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/component.physical_override.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/component.physical_override.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/component.physical_override.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/component.physical_override.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/component.physical_override.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/component.physical_override.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
