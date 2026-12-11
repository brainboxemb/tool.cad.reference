{
  "referenceBackend": "solidcraft",
  "referenceCategory": "body",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "body.rename",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/body.rename.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/body.rename.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/body.rename.json)

## Input JSON Schema

Rename a body, or several bodies with one name (numbered after the first); the features that use them follow. A placed copy's name means the body it shows. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | [` NewName `](#input-json-schema-type-newname) | Yes | The new name, 1 to 128 characters once surrounding spaces are cut, without control characters; no other body may have it. |  |
| ` bodies ` | [` BodyNames `](#input-json-schema-type-bodynames) | No | Several bodies renamed together, in place of \`body\` (#12341). |  |
| ` body ` | [` BodyName `](#input-json-schema-type-bodyname) | No |  |  |


### Referenced types

#### Input JSON Schema type BodyName

` string `

A body's name. A placed copy's name (\`KB (K:2)\`) means the body it shows.


#### Input JSON Schema type BodyNames

` array ` of (` string `)

Body names, as \`body\` takes one. The first body gets \`name\`, the next ones \`name (2)\`, \`name (3)\` and so on; a numbered name another body already has is skipped. minItems: ` 1 `; maxItems: ` 1000 `

- ` Array item ` — ` string `

#### Input JSON Schema type NewName

` string `

Text of 1 to 128 characters once surrounding spaces are cut.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "BodyName": {
      "description": "A body's name. A placed copy's name (`KB (K:2)`) means the body it shows.",
      "type": "string"
    },
    "BodyNames": {
      "description": "Body names, as `body` takes one. The first body gets `name`, the next ones `name (2)`, `name (3)` and so on; a numbered name another body already has is skipped.",
      "items": {
        "type": "string"
      },
      "maxItems": 1000,
      "minItems": 1,
      "type": "array"
    },
    "NewName": {
      "description": "Text of 1 to 128 characters once surrounding spaces are cut.",
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "anyOf": [
    {
      "required": [
        "body"
      ]
    },
    {
      "required": [
        "bodies"
      ]
    }
  ],
  "description": "Rename a body, or several bodies with one name (numbered after the first); the features that\nuse them follow. A placed copy's name means the body it shows. One undo step.",
  "properties": {
    "bodies": {
      "$ref": "#/$defs/BodyNames",
      "description": "Several bodies renamed together, in place of `body` (#12341)."
    },
    "body": {
      "$ref": "#/$defs/BodyName"
    },
    "name": {
      "$ref": "#/$defs/NewName",
      "description": "The new name, 1 to 128 characters once surrounding spaces are cut, without control\ncharacters; no other body may have it."
    }
  },
  "required": [
    "name"
  ],
  "title": "BodyRenameParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`body.rename\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body's name before (the body a placed copy's name shows); with \`bodies\`, the first one's. |  |
| ` name ` | ` string ` | Yes | Its name now, without surrounding spaces. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` renamed ` | ` array ` of ([` RenamedBody `](#output-json-schema-type-renamedbody)) | No | With \`bodies\`: each body's name before and after, in the order given. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` renamed `

- ` Array item ` — [` RenamedBody `](#output-json-schema-type-renamedbody)

### Referenced types

#### Output JSON Schema type RenamedBody

` object `

One body \`body.rename\` renamed with \`bodies\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | Its name before. |  |
| ` name ` | ` string ` | Yes | Its name now. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "RenamedBody": {
      "description": "One body `body.rename` renamed with `bodies`.",
      "properties": {
        "body": {
          "description": "Its name before.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "description": "Its name now.",
          "type": "string"
        }
      },
      "required": [
        "body",
        "name"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `body.rename` returns.",
  "properties": {
    "body": {
      "description": "The body's name before (the body a placed copy's name shows); with `bodies`, the first one's.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "name": {
      "description": "Its name now, without surrounding spaces.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "renamed": {
      "description": "With `bodies`: each body's name before and after, in the order given.",
      "items": {
        "$ref": "#/$defs/RenamedBody"
      },
      "type": "array"
    }
  },
  "required": [
    "body",
    "name"
  ],
  "title": "BodyRenamed",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
body: its name, or bodies: several body names (each in turn gets the first of name, name (2), name (3)… that no other body has), name: the new name (features that use the bodies follow)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "rename",
  "id": "body.rename",
  "label": "Rename Body",
  "panel": "",
  "params": "body: its name, or bodies: several body names (each in turn gets the first of name, name (2), name (3)… that no other body has), name: the new name (features that use the bodies follow)",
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
| 0.61.0 (current) | unchanged | input: modified |
| [0.57.0](../../0.57.0/commands/body.rename.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/body.rename.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/body.rename.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/body.rename.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/body.rename.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/body.rename.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/body.rename.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/body.rename.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/body.rename.md) | unchanged | input: modified |
| [0.43.0](../../0.43.0/commands/body.rename.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/body.rename.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
