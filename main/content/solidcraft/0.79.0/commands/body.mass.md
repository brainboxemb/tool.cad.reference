{
  "referenceBackend": "solidcraft",
  "referenceCategory": "body",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "body.mass",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/body.mass.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/body.mass.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/body.mass.json)

## Input JSON Schema

Count bodies in the mass, or leave them out of it (a body there only to be seen).

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array \| null ` | No | Several bodies, by name. Give this, \`body\` or \`component\`. | default: ` null ` |
| ` body ` | ` string \| null ` | No | The body, by name. Give this, \`bodies\` or \`component\`. | default: ` null ` |
| ` component ` | [` IdOrName `](#input-json-schema-type-idorname) \| ` null ` | No | The component whose own bodies to set, by id or name. Give this, \`body\` or \`bodies\`. |  |
| ` include ` | ` boolean \| null ` | No | \`false\` leaves the bodies out of the mass: they add no mass, centre of mass or inertia to physical properties, the bill of materials' weight or a physics export, and are still drawn and exported as geometry. \`true\` counts them again. Give this, \`mass\` or both. | default: ` null ` |
| ` mass ` | ` number \| null ` | No | The mass the body weighs, in kg, in place of its volume times its material's density, in physical properties, the bill of materials, the joint tools and every export: its centre of mass stays its shape's and its inertia scales with the mass; it keeps its material and look. One \`body\` only; \`null\` takes the given mass off (any bodies), so it weighs what its material says again. Above 0, at most 1e9. A body of a linked design has the mass given in that design until this command sets the body here. | default: ` null `; format: ` "double" ` |


### Structure: ` bodies `

- ` Array item ` — ` string `

### Structure: ` component `

- ` anyOf 1 ` — [` IdOrName `](#input-json-schema-type-idorname)
- ` anyOf 2 ` — ` null `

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
  "description": "Count bodies in the mass, or leave them out of it (a body there only to be seen).",
  "properties": {
    "bodies": {
      "default": null,
      "description": "Several bodies, by name. Give this, `body` or `component`.",
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "body": {
      "default": null,
      "description": "The body, by name. Give this, `bodies` or `component`.",
      "type": [
        "string",
        "null"
      ]
    },
    "component": {
      "anyOf": [
        {
          "$ref": "#/$defs/IdOrName"
        },
        {
          "type": "null"
        }
      ],
      "description": "The component whose own bodies to set, by id or name. Give this, `body` or `bodies`."
    },
    "include": {
      "default": null,
      "description": "`false` leaves the bodies out of the mass: they add no mass, centre of mass or inertia to\nphysical properties, the bill of materials' weight or a physics export, and are still\ndrawn and exported as geometry. `true` counts them again. Give this, `mass` or both.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "mass": {
      "default": null,
      "description": "The mass the body weighs, in kg, in place of its volume times its material's density, in\nphysical properties, the bill of materials, the joint tools and every export: its centre\nof mass stays its shape's and its inertia scales with the mass; it keeps its material and\nlook. One `body` only; `null` takes the given mass off (any bodies), so it weighs what its\nmaterial says again. Above 0, at most 1e9. A body of a linked design has the mass given in\nthat design until this command sets the body here.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    }
  },
  "title": "BodyMassParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`body.mass\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of (` string `) | Yes | The bodies set. |  |
| ` include ` | ` boolean ` | Yes | Whether they now add their mass. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` mass ` | ` number \| null ` | No | The mass the body is now given, in kg; left out when it weighs what its material says. | format: ` "double" ` |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` bodies `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `body.mass` returns.",
  "properties": {
    "bodies": {
      "description": "The bodies set.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "include": {
      "description": "Whether they now add their mass.",
      "type": "boolean"
    },
    "mass": {
      "description": "The mass the body is now given, in kg; left out when it weighs what its material says.",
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
    "bodies",
    "include"
  ],
  "title": "BodyMassResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
body: its name, or bodies: several, or component: id or name for all its own bodies; include: bool: false leaves the bodies out of the mass (a body there only to be seen, such as a cable or tendon drawn along its route): they keep their material and look but add no mass, centre of mass or inertia to component.properties, occurrence.properties, assembly.mass_properties, the bill of materials' weight or a URDF, MJCF, SDF or USD export, where they are still drawn and collide as body.collision says; a link holding only such bodies is written as a link with no closed body is (URDF, MJCF and SDF give it their token mass, USD writes its placement with no rigid body or mass); true counts them again; mass?: kg (one body; null takes it off): the body weighs that instead of its volume times its material's density, in all of those and the joint tools, its centre of mass its shape's and its inertia scaled with it; include or mass or both; saved in the design
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "mass_properties",
  "id": "body.mass",
  "label": "Include in Mass",
  "panel": "",
  "params": "body: its name, or bodies: several, or component: id or name for all its own bodies; include: bool: false leaves the bodies out of the mass (a body there only to be seen, such as a cable or tendon drawn along its route): they keep their material and look but add no mass, centre of mass or inertia to component.properties, occurrence.properties, assembly.mass_properties, the bill of materials' weight or a URDF, MJCF, SDF or USD export, where they are still drawn and collide as body.collision says; a link holding only such bodies is written as a link with no closed body is (URDF, MJCF and SDF give it their token mass, USD writes its placement with no rigid body or mass); true counts them again; mass?: kg (one body; null takes it off): the body weighs that instead of its volume times its material's density, in all of those and the joint tools, its centre of mass its shape's and its inertia scaled with it; include or mass or both; saved in the design",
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
| 0.79.0 (current) | metadata changed | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | metadata changed | input: modified, output: modified |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
