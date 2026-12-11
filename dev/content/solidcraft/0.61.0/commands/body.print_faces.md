{
  "referenceBackend": "solidcraft",
  "referenceCategory": "body",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "body.print_faces",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/body.print_faces.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/body.print_faces.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/body.print_faces.json)

## Input JSON Schema

Say whether bodies have a print face (\`body.print\_face\`), without changing anything. Read-only.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies to check: a name or a list of names. Default: every body of the design. |  |


### Structure: ` bodies `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type StringList

` string ` \| ` array ` of (` string `)

A name, or a list of names.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "StringList": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "items": {
            "type": "string"
          },
          "maxItems": 10000,
          "type": "array"
        }
      ],
      "description": "A name, or a list of names."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Say whether bodies have a print face (`body.print_face`), without changing anything.\nRead-only.",
  "properties": {
    "bodies": {
      "anyOf": [
        {
          "$ref": "#/$defs/StringList"
        },
        {
          "type": "null"
        }
      ],
      "description": "The bodies to check: a name or a list of names. Default: every body of the design."
    }
  },
  "title": "PrintFacesParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`body.print\_faces\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` all_set ` | ` boolean ` | Yes | True when at least one body was checked and every one has the status \`set\`. |  |
| ` bodies ` | ` array ` of ([` BodyPrintFace `](#output-json-schema-type-bodyprintface)) | Yes | Each body checked, in the order asked for (the design's order by default). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` bodies `

- ` Array item ` — [` BodyPrintFace `](#output-json-schema-type-bodyprintface)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type BodyPrintFace

` object `

One body's print face.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body. |  |
| ` status ` | [` PrintFaceStatus `](#output-json-schema-type-printfacestatus) | Yes | Whether it has a print face. |  |
| ` face ` | ` string \| null ` | No | The persistent name of the face marked as its print face. Absent for \`none\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` problem ` | ` string \| null ` | No | For \`lost\` only: why the face can't be found. |  |


#### Output JSON Schema type PrintFaceStatus

` "set" ` \| ` "none" ` \| ` "lost" `

Whether a body has a print face.

- ` oneOf 1 ` — ` "set" `: It has a print face, and the face is still there and flat: an export lays the body on it.
- ` oneOf 2 ` — ` "none" `: It has no print face: an export writes it as it lies.
- ` oneOf 3 ` — ` "lost" `: It has one, but the face was cut away or is no longer flat: an export writes the body as it lies and warns.

### Exact Output JSON Schema

```json
{
  "$defs": {
    "BodyPrintFace": {
      "description": "One body's print face.",
      "properties": {
        "body": {
          "description": "The body.",
          "type": "string"
        },
        "face": {
          "description": "The persistent name of the face marked as its print face. Absent for `none`.",
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "problem": {
          "description": "For `lost` only: why the face can't be found.",
          "type": [
            "string",
            "null"
          ]
        },
        "status": {
          "$ref": "#/$defs/PrintFaceStatus",
          "description": "Whether it has a print face."
        }
      },
      "required": [
        "body",
        "status"
      ],
      "type": "object"
    },
    "PrintFaceStatus": {
      "description": "Whether a body has a print face.",
      "oneOf": [
        {
          "const": "set",
          "description": "It has a print face, and the face is still there and flat: an export lays the body on it.",
          "type": "string"
        },
        {
          "const": "none",
          "description": "It has no print face: an export writes it as it lies.",
          "type": "string"
        },
        {
          "const": "lost",
          "description": "It has one, but the face was cut away or is no longer flat: an export writes the body as\nit lies and warns.",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `body.print_faces` returns.",
  "properties": {
    "all_set": {
      "description": "True when at least one body was checked and every one has the status `set`.",
      "type": "boolean"
    },
    "bodies": {
      "description": "Each body checked, in the order asked for (the design's order by default).",
      "items": {
        "$ref": "#/$defs/BodyPrintFace"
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
    "bodies",
    "all_set"
  ],
  "title": "PrintFacesResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
bodies?: name | [names] (default every body) → {bodies: [{body, status: set | none | lost, face?, problem?}], all_set}: whether each body has a print face (body.print_face) that an export would lay it on; lost: one was marked but the face is gone or no longer flat (problem says why). all_set is true when at least one body was checked and every one is set. Read-only
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "print_face",
  "id": "body.print_faces",
  "label": "Check Print Faces",
  "panel": "",
  "params": "bodies?: name | [names] (default every body) → {bodies: [{body, status: set | none | lost, face?, problem?}], all_set}: whether each body has a print face (body.print_face) that an export would lay it on; lost: one was marked but the face is gone or no longer flat (problem says why). all_set is true when at least one body was checked and every one is set. Read-only",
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
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/body.print_faces.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/body.print_faces.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/body.print_faces.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/body.print_faces.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/body.print_faces.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/body.print_faces.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/body.print_faces.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/body.print_faces.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
