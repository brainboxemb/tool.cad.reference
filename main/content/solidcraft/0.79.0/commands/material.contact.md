{
  "referenceBackend": "solidcraft",
  "referenceCategory": "material",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "material.contact",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/material.contact.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/material.contact.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/material.contact.json)

## Input JSON Schema

Set how a material, built-in or this design's, touches others in a simulation: its friction and restitution, or clear them. The OpenUSD physics export writes them as a physics material on the colliders of the bodies made of it. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` material ` | ` string ` | Yes | The material, built-in or this design's. |  |
| ` clear ` | ` boolean \| null ` | No | True clears the material's contact properties. Default: false. | default: ` null ` |
| ` dynamic_friction ` | ` number \| null ` | No | The friction coefficient while sliding, 0 to 100. | default: ` null `; format: ` "double" ` |
| ` restitution ` | ` number \| null ` | No | The share of the approach speed a bounce keeps, 0 to 1. Default: 0. | default: ` null `; format: ` "double" ` |
| ` static_friction ` | ` number \| null ` | No | The friction coefficient before sliding starts, 0 to 100. | default: ` null `; format: ` "double" ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Set how a material, built-in or this design's, touches others in a simulation: its friction\nand restitution, or clear them. The OpenUSD physics export writes them as a physics material on\nthe colliders of the bodies made of it. One undo step.",
  "properties": {
    "clear": {
      "default": null,
      "description": "True clears the material's contact properties. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "dynamic_friction": {
      "default": null,
      "description": "The friction coefficient while sliding, 0 to 100.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "material": {
      "description": "The material, built-in or this design's.",
      "type": "string"
    },
    "restitution": {
      "default": null,
      "description": "The share of the approach speed a bounce keeps, 0 to 1. Default: 0.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "static_friction": {
      "default": null,
      "description": "The friction coefficient before sliding starts, 0 to 100.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    }
  },
  "required": [
    "material"
  ],
  "title": "MaterialContactParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`material.contact\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` contact ` | [` MaterialContact `](#output-json-schema-type-materialcontact) \| ` null ` | Yes | Its contact properties now; null when cleared. |  |
| ` material ` | ` string ` | Yes | The material's name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` contact `

- ` anyOf 1 ` — [` MaterialContact `](#output-json-schema-type-materialcontact)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Output JSON Schema type MaterialContact

` object `

A material's contact properties as \`material.contact\` and \`material.inspect\` return them.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dynamic_friction ` | ` number ` | Yes |  | format: ` "double" ` |
| ` restitution ` | ` number ` | Yes |  | format: ` "double" ` |
| ` static_friction ` | ` number ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "MaterialContact": {
      "description": "A material's contact properties as `material.contact` and `material.inspect` return them.",
      "properties": {
        "dynamic_friction": {
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "restitution": {
          "format": "double",
          "type": "number"
        },
        "static_friction": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "static_friction",
        "dynamic_friction",
        "restitution"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `material.contact` returns.",
  "properties": {
    "contact": {
      "anyOf": [
        {
          "$ref": "#/$defs/MaterialContact"
        },
        {
          "type": "null"
        }
      ],
      "description": "Its contact properties now; null when cleared."
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "material": {
      "description": "The material's name.",
      "type": "string"
    }
  },
  "required": [
    "material",
    "contact"
  ],
  "title": "MaterialContactResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
material: built-in or design-owned name; static_friction, dynamic_friction: 0–100; restitution? (0–1, default 0); or clear: true. How the material touches others in a simulation: the OpenUSD physics export writes it as a physics material on the colliders of the bodies made of it
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "material",
  "id": "material.contact",
  "label": "Material Contact",
  "panel": "",
  "params": "material: built-in or design-owned name; static_friction, dynamic_friction: 0–100; restitution? (0–1, default 0); or clear: true. How the material touches others in a simulation: the OpenUSD physics export writes it as a physics material on the colliders of the bodies made of it",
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
| 0.75.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
