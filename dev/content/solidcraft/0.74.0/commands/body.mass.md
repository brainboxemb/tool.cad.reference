{
  "referenceBackend": "solidcraft",
  "referenceCategory": "body",
  "referenceKind": "command",
  "referenceVersion": "0.74.0",
  "title": "body.mass",
  "type": "reference",
  "url": "/solidcraft/0.74.0/commands/body.mass.html"
}

[Registry JSON](../../../../solidcraft/0.74.0/commands/body.mass.json) · [Exact engine.describe JSON](../../../../solidcraft/0.74.0/describe/body.mass.json)

## Input JSON Schema

Count bodies in the mass, or leave them out of it (a body there only to be seen).

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` include ` | ` boolean ` | Yes | \`false\` leaves the bodies out of the mass: they add no mass, centre of mass or inertia to physical properties, the bill of materials' weight or a physics export, and are still drawn and exported as geometry. \`true\` counts them again. |  |
| ` bodies ` | ` array \| null ` | No | Several bodies, by name. Give this, \`body\` or \`component\`. | default: ` null ` |
| ` body ` | ` string \| null ` | No | The body, by name. Give this, \`bodies\` or \`component\`. | default: ` null ` |
| ` component ` | [` IdOrName `](#input-json-schema-type-idorname) \| ` null ` | No | The component whose own bodies to set, by id or name. Give this, \`body\` or \`bodies\`. |  |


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
      "description": "`false` leaves the bodies out of the mass: they add no mass, centre of mass or inertia to\nphysical properties, the bill of materials' weight or a physics export, and are still\ndrawn and exported as geometry. `true` counts them again.",
      "type": "boolean"
    }
  },
  "required": [
    "include"
  ],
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
body: its name, or bodies: several, or component: id or name for all its own bodies; include: bool: false leaves the bodies out of the mass (a body there only to be seen, such as a cable or tendon drawn along its route): they keep their material and look but add no mass, centre of mass or inertia to component.properties, occurrence.properties, assembly.mass_properties, the bill of materials' weight or a URDF, MJCF, SDF or USD export, where they are still drawn and collide as body.collision says; a link holding only such bodies is written as a link with no closed body is (URDF, MJCF and SDF give it their token mass, USD writes its placement with no rigid body or mass); true counts them again; saved in the design
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "measure",
  "id": "body.mass",
  "label": "Include in Mass",
  "panel": "",
  "params": "body: its name, or bodies: several, or component: id or name for all its own bodies; include: bool: false leaves the bodies out of the mass (a body there only to be seen, such as a cable or tendon drawn along its route): they keep their material and look but add no mass, centre of mass or inertia to component.properties, occurrence.properties, assembly.mass_properties, the bill of materials' weight or a URDF, MJCF, SDF or USD export, where they are still drawn and collide as body.collision says; a link holding only such bodies is written as a link with no closed body is (URDF, MJCF and SDF give it their token mass, USD writes its placement with no rigid body or mass); true counts them again; saved in the design",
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
| 0.73.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
