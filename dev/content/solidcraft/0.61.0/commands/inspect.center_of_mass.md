{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "inspect.center_of_mass",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/inspect.center_of_mass.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/inspect.center_of_mass.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/inspect.center_of_mass.json)

## Input JSON Schema

The centre of mass of bodies, at uniform density, each and all together, where the bodies are placed in the assembly.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies, by name (default: all). A body whose volume can't be measured is left out. |  |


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
  "description": "The centre of mass of bodies, at uniform density, each and all together, where the bodies\nare placed in the assembly.",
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
      "description": "The bodies, by name (default: all). A body whose volume can't be measured is left out."
    }
  },
  "title": "CenterOfMassParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`inspect.center\_of\_mass\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of ([` BodyCenter `](#output-json-schema-type-bodycenter)) | Yes | Each body measured. |  |
| ` center ` | ` array ` of (` number `) | Yes | The centre of mass of the bodies together. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` skipped ` | ` array ` of ([` SkippedBody `](#output-json-schema-type-skippedbody)) | Yes | The bodies left out: those that enclose no volume or could not be measured. |  |
| ` volume ` | ` number ` | Yes | Their volume together (mm³). | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` bodies `

- ` Array item ` — [` BodyCenter `](#output-json-schema-type-bodycenter)

### Structure: ` center `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` skipped `

- ` Array item ` — [` SkippedBody `](#output-json-schema-type-skippedbody)

### Referenced types

#### Output JSON Schema type BodyCenter

` object `

One body's centre of mass.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | Its name, in the assembly. |  |
| ` center ` | ` array ` of (` number `) | Yes | Its centre of mass. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` volume ` | ` number ` | Yes | Its volume (mm³). | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SkippedBody

` object `

A body the centre of mass leaves out, and why.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes |  |  |
| ` reason ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "BodyCenter": {
      "description": "One body's centre of mass.",
      "properties": {
        "body": {
          "description": "Its name, in the assembly.",
          "type": "string"
        },
        "center": {
          "description": "Its centre of mass.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "volume": {
          "description": "Its volume (mm³).",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "body",
        "center",
        "volume"
      ],
      "type": "object"
    },
    "SkippedBody": {
      "description": "A body the centre of mass leaves out, and why.",
      "properties": {
        "body": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "reason": {
          "type": "string"
        }
      },
      "required": [
        "body",
        "reason"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `inspect.center_of_mass` returns.",
  "properties": {
    "bodies": {
      "description": "Each body measured.",
      "items": {
        "$ref": "#/$defs/BodyCenter"
      },
      "type": "array"
    },
    "center": {
      "description": "The centre of mass of the bodies together.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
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
    },
    "skipped": {
      "description": "The bodies left out: those that enclose no volume or could not be measured.",
      "items": {
        "$ref": "#/$defs/SkippedBody"
      },
      "type": "array"
    },
    "volume": {
      "description": "Their volume together (mm³).",
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "center",
    "volume",
    "bodies",
    "skipped"
  ],
  "title": "CentersOfMass",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
bodies?: [names] (default all): the centre of mass of each body and of all together (weighted by each body's material density), from the exact mass properties `inspect.measure` takes → center, volume, bodies: [{body, center, volume}], skipped: [{body, reason}] (bodies that enclose no volume or could not be measured)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "center_of_mass",
  "id": "inspect.center_of_mass",
  "label": "Center of Mass",
  "panel": "INSPECT",
  "params": "bodies?: [names] (default all): the centre of mass of each body and of all together (weighted by each body's material density), from the exact mass properties `inspect.measure` takes → center, volume, bodies: [{body, center, volume}], skipped: [{body, reason}] (bodies that enclose no volume or could not be measured)",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SKETCH"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/inspect.center_of_mass.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/inspect.center_of_mass.md) | metadata changed | unchanged |
| [0.54.1](../../0.54.1/commands/inspect.center_of_mass.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/inspect.center_of_mass.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/inspect.center_of_mass.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/inspect.center_of_mass.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/inspect.center_of_mass.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/inspect.center_of_mass.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/inspect.center_of_mass.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/inspect.center_of_mass.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/inspect.center_of_mass.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
