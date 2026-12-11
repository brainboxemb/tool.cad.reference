{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "render.library.physical.prepare",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/render.library.physical.prepare.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/render.library.physical.prepare.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/render.library.physical.prepare.json)

## Input JSON Schema

Plan a material from a built-in physical reference profile, without making it: a \`material.create\` call that carries the profile's density and its native card, the receipts of the sources it came from, and what the card leaves out. Nothing is created or assigned. A profile with no single supported density is refused: nothing is guessed.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` acknowledge_reference ` | ` true ` | Yes | Must be true: the profile is a reference to review, not a grade to rely on. |  |
| ` id ` | ` string ` | Yes | The physical profile, as \`render.library.list\` gives it with \`kind\` \`physical\_profiles\`. | pattern: ` "^[A-Za-z0-9_-]{1,128}$" ` |
| ` name ` | ` string ` | Yes | The name for the material: trimmed, 1 to 128 bytes, without control characters. | minLength: ` 1 `; maxLength: ` 128 ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Plan a material from a built-in physical reference profile, without making it: a\n`material.create` call that carries the profile's density and its native card, the receipts\nof the sources it came from, and what the card leaves out. Nothing is created or assigned.\nA profile with no single supported density is refused: nothing is guessed.",
  "properties": {
    "acknowledge_reference": {
      "const": true,
      "description": "Must be true: the profile is a reference to review, not a grade to rely on.",
      "type": "boolean"
    },
    "id": {
      "description": "The physical profile, as `render.library.list` gives it with `kind` `physical_profiles`.",
      "pattern": "^[A-Za-z0-9_-]{1,128}$",
      "type": "string"
    },
    "name": {
      "description": "The name for the material: trimmed, 1 to 128 bytes, without control characters.",
      "maxLength": 128,
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "id",
    "name",
    "acknowledge_reference"
  ],
  "title": "PhysicalPrepareParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`render.library.physical.prepare\` returns: a plan, not a change.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` assigned_bodies ` | ` array ` of (` string `) | Yes | Always empty: no body is assigned. |  |
| ` command ` | [` PlannedCommand `](#output-json-schema-type-plannedcommand) | Yes | The \`material.create\` call that would make the material. |  |
| ` document_changed ` | ` boolean ` | Yes | Always false. |  |
| ` extended_profile ` | ` object ` | Yes | The profile as its catalog holds it, unchanged. |  |
| ` native_validation ` | ` not specified ` | Yes | The native card's check. |  |
| ` not_projected ` | ` not specified ` | Yes | The profile's properties the card leaves out, each with why. |  |
| ` profile_id ` | ` string ` | Yes | The profile's id. |  |
| ` receipts ` | [` ProfileReceipts `](#output-json-schema-type-profilereceipts) | Yes | The SHA-256 digests of the profiles and cards read. |  |
| ` requirements ` | ` array ` of (` string `) | Yes | What to do before running it. |  |
| ` status ` | ` string ` | Yes | Always \`plan\_only\_not\_executed\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` assigned_bodies `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` requirements `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type PlannedCommand

` object `

A command to run, not run yet.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` command ` | ` string ` | Yes | Always \`material.create\`. |  |
| ` params ` | [` PlannedMaterial `](#output-json-schema-type-plannedmaterial) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PlannedMaterial

` object `

\`material.create\`'s parameters, as planned.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` density_g_cm3 ` | ` number ` | Yes | The profile's density, in g/cm³. | format: ` "double" ` |
| ` name ` | ` string ` | Yes | The name asked for. |  |
| ` physical_card ` | ` object ` | Yes | The profile's native physical material card. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ProfileReceipts

` object `

The SHA-256 digests of the physical profile data read.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` native_cards_sha256 ` | ` string ` | Yes |  |  |
| ` profiles_sha256 ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "PlannedCommand": {
      "description": "A command to run, not run yet.",
      "properties": {
        "command": {
          "description": "Always `material.create`.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "params": {
          "$ref": "#/$defs/PlannedMaterial"
        }
      },
      "required": [
        "command",
        "params"
      ],
      "type": "object"
    },
    "PlannedMaterial": {
      "description": "`material.create`'s parameters, as planned.",
      "properties": {
        "density_g_cm3": {
          "description": "The profile's density, in g/cm³.",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "description": "The name asked for.",
          "type": "string"
        },
        "physical_card": {
          "description": "The profile's native physical material card.",
          "properties": {
            "designation": {
              "type": "string"
            },
            "family": {
              "type": "string"
            },
            "properties": {
              "items": {
                "type": "object"
              },
              "type": "array"
            },
            "schema_version": {
              "type": "integer"
            },
            "sources": {
              "items": {
                "type": "object"
              },
              "type": "array"
            }
          },
          "required": [
            "schema_version",
            "designation",
            "family",
            "properties",
            "sources"
          ],
          "type": "object"
        }
      },
      "required": [
        "name",
        "density_g_cm3",
        "physical_card"
      ],
      "type": "object"
    },
    "ProfileReceipts": {
      "description": "The SHA-256 digests of the physical profile data read.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "native_cards_sha256": {
          "type": "string"
        },
        "profiles_sha256": {
          "type": "string"
        }
      },
      "required": [
        "profiles_sha256",
        "native_cards_sha256"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `render.library.physical.prepare` returns: a plan, not a change.",
  "properties": {
    "assigned_bodies": {
      "description": "Always empty: no body is assigned.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "command": {
      "$ref": "#/$defs/PlannedCommand",
      "description": "The `material.create` call that would make the material."
    },
    "document_changed": {
      "description": "Always false.",
      "type": "boolean"
    },
    "extended_profile": {
      "additionalProperties": true,
      "description": "The profile as its catalog holds it, unchanged.",
      "type": "object"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "native_validation": {
      "description": "The native card's check."
    },
    "not_projected": {
      "description": "The profile's properties the card leaves out, each with why."
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "profile_id": {
      "description": "The profile's id.",
      "type": "string"
    },
    "receipts": {
      "$ref": "#/$defs/ProfileReceipts",
      "description": "The SHA-256 digests of the profiles and cards read."
    },
    "requirements": {
      "description": "What to do before running it.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "status": {
      "description": "Always `plan_only_not_executed`.",
      "type": "string"
    }
  },
  "required": [
    "status",
    "profile_id",
    "receipts",
    "native_validation",
    "not_projected",
    "extended_profile",
    "document_changed",
    "assigned_bodies",
    "command",
    "requirements"
  ],
  "title": "PhysicalPlan",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
id: named built-in physical profile, name: proposed new material label, acknowledge_reference:true. Read-only loss-aware creation plan using native ValidatedCard admission and one point density; returns source receipts, extended fields and omissions. Does not execute material.create, assign bodies or infer effective-part physics.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "render.library.physical.prepare",
  "label": "Prepare Physical Reference",
  "panel": "",
  "params": "id: named built-in physical profile, name: proposed new material label, acknowledge_reference:true. Read-only loss-aware creation plan using native ValidatedCard admission and one point density; returns source receipts, extended fields and omissions. Does not execute material.create, assign bodies or infer effective-part physics.",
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
| [0.57.0](../../0.57.0/commands/render.library.physical.prepare.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/render.library.physical.prepare.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/render.library.physical.prepare.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/render.library.physical.prepare.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/render.library.physical.prepare.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/render.library.physical.prepare.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/render.library.physical.prepare.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/render.library.physical.prepare.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/render.library.physical.prepare.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/render.library.physical.prepare.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/render.library.physical.prepare.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
