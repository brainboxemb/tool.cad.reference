{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "render.library.describe",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/render.library.describe.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/render.library.describe.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/render.library.describe.json)

## Input JSON Schema

Describe one resource of a catalog of the built-in render library: the resource as its source holds it, and what the app can do with it. A described concept is not a preset the app can run.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` string ` | Yes | The resource's exact id, as \`render.library.list\` gives it: 1 to 128 ASCII letters, digits, hyphens or underscores. |  |
| ` kind ` | ` string ` | Yes | The catalog, as \`render.library.list\` takes it. | enum: ` ["capabilities", "environments", "hdr", "lighting", "materials", "native_scenes", "physical_profiles", "quality", "rigs", "scenes", "selene_appearances", "selene_shots", "surface_manifest", "surfaces"] ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Describe one resource of a catalog of the built-in render library: the resource as its\nsource holds it, and what the app can do with it. A described concept is not a preset the\napp can run.",
  "properties": {
    "id": {
      "description": "The resource's exact id, as `render.library.list` gives it: 1 to 128 ASCII letters,\ndigits, hyphens or underscores.",
      "type": "string"
    },
    "kind": {
      "description": "The catalog, as `render.library.list` takes it.",
      "enum": [
        "capabilities",
        "environments",
        "hdr",
        "lighting",
        "materials",
        "native_scenes",
        "physical_profiles",
        "quality",
        "rigs",
        "scenes",
        "selene_appearances",
        "selene_shots",
        "surface_manifest",
        "surfaces"
      ],
      "type": "string"
    }
  },
  "required": [
    "kind",
    "id"
  ],
  "title": "LibraryDescribeParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`render.library.describe\` returns: a resource of a catalog, or a physical profile.

- ` anyOf 1 ` — [` LibraryResource `](#output-json-schema-type-libraryresource)
- ` anyOf 2 ` — [` ProfileDescription `](#output-json-schema-type-profiledescription)

### Referenced types

#### Output JSON Schema type LibraryResource

` object `

A resource of a catalog, described.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` kind ` | ` string ` | Yes | The catalog. |  |
| ` projection ` | ` object ` | Yes | What the app can do with the resource: its \`status\`, and the forms it can take or why it can't. |  |
| ` resource ` | ` object ` | Yes | The resource as its catalog holds it, unchanged. |  |
| ` source_manifest_unchanged ` | ` boolean ` | Yes | Always true: describing a resource leaves its catalog as it is. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` physical_references ` | [` PhysicalReferences `](#output-json-schema-type-physicalreferences) \| ` null ` | No | For a material or a surface: the physical profiles that may suit it, which nothing assigns by itself. |  |


#### Output JSON Schema type PhysicalReferences

` object `

The physical profiles that may suit a material or a surface.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` auto_assign ` | ` boolean ` | Yes | Always false: no profile is assigned by itself. |  |
| ` candidate_profiles ` | ` array ` of ([` ProfileSummary `](#output-json-schema-type-profilesummary)) | Yes | The profiles that meet it, as a page lists them. |  |
| ` specifications ` | ` array ` of (` object `) | Yes | What the material or surface asks of a physical material, from the bindings catalog. |  |
| ` unknown_is_zero ` | ` boolean ` | Yes | Always false: a property a profile doesn't give is unknown, not zero. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ProfileDescription

` object `

A physical profile, described.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` document_changed ` | ` boolean ` | Yes | Always false. |  |
| ` kind ` | ` string ` | Yes | Always \`physical\_profiles\`. |  |
| ` native_projection ` | ` object ` | Yes | The physical material card the profile becomes in the app. |  |
| ` native_validation ` | ` not specified ` | Yes | That card's check. |  |
| ` physical_assignment ` | ` boolean ` | Yes | Always false: describing assigns nothing. |  |
| ` projection ` | ` object ` | Yes | What the app can do with the resource: its \`status\`, and the forms it can take or why it can't. |  |
| ` receipts ` | [` ProfileReceipts `](#output-json-schema-type-profilereceipts) | Yes | The SHA-256 digests of the profiles and cards read. |  |
| ` resource ` | ` object ` | Yes | The profile as its catalog holds it, unchanged. |  |
| ` source_manifest_unchanged ` | ` boolean ` | Yes | Always true. |  |
| ` sources ` | ` array ` of (` object `) | Yes | The sources of the profile's properties. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


#### Output JSON Schema type ProfileReceipts

` object `

The SHA-256 digests of the physical profile data read.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` native_cards_sha256 ` | ` string ` | Yes |  |  |
| ` profiles_sha256 ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ProfileSummary

` object `

A physical profile, as a page lists it: a reference material's measured properties to choose from. It is never assigned to a body by itself.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` family ` | ` string ` | Yes |  |  |
| ` id ` | ` string ` | Yes |  |  |
| ` name ` | ` string ` | Yes | Its designation. |  |
| ` projection ` | ` object ` | Yes | What the app can do with the resource: its \`status\`, and the forms it can take or why it can't. |  |
| ` property_count ` | ` integer ` | Yes | How many properties it gives. | minimum: ` 0 `; format: ` "uint" ` |
| ` source_status ` | ` string ` | Yes | Always \`reference\_selection\_required\`: someone has to choose it. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "LibraryResource": {
      "description": "A resource of a catalog, described.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "kind": {
          "description": "The catalog.",
          "type": "string"
        },
        "param_warnings": {
          "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "physical_references": {
          "anyOf": [
            {
              "$ref": "#/$defs/PhysicalReferences"
            },
            {
              "type": "null"
            }
          ],
          "description": "For a material or a surface: the physical profiles that may suit it, which nothing\nassigns by itself."
        },
        "projection": {
          "description": "What the app can do with the resource: its `status`, and the forms it can take or why it can't.",
          "properties": {
            "omitted": {
              "description": "What the app leaves out of it.",
              "items": {
                "type": "string"
              },
              "type": "array"
            },
            "reason": {
              "description": "Why it is blocked or only a specification.",
              "type": "string"
            },
            "status": {
              "description": "`implemented_pending_batch_validation`: the app can use it. `native_composition`: a studio scene the app builds. `blocked`: not in this build, or not usable as authored. `specification_only`: described, not usable. `reference_only`: a physical profile, read but never assigned.",
              "enum": [
                "implemented_pending_batch_validation",
                "native_composition",
                "blocked",
                "specification_only",
                "reference_only"
              ],
              "type": "string"
            },
            "variants": {
              "description": "The forms it can be used in.",
              "items": {
                "type": "string"
              },
              "type": "array"
            }
          },
          "required": [
            "status"
          ],
          "type": "object"
        },
        "resource": {
          "additionalProperties": true,
          "description": "The resource as its catalog holds it, unchanged.",
          "type": "object"
        },
        "source_manifest_unchanged": {
          "description": "Always true: describing a resource leaves its catalog as it is.",
          "type": "boolean"
        }
      },
      "required": [
        "kind",
        "resource",
        "projection",
        "source_manifest_unchanged"
      ],
      "type": "object"
    },
    "PhysicalReferences": {
      "description": "The physical profiles that may suit a material or a surface.",
      "properties": {
        "auto_assign": {
          "description": "Always false: no profile is assigned by itself.",
          "type": "boolean"
        },
        "candidate_profiles": {
          "description": "The profiles that meet it, as a page lists them.",
          "items": {
            "$ref": "#/$defs/ProfileSummary"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "specifications": {
          "description": "What the material or surface asks of a physical material, from the bindings catalog.",
          "items": {
            "additionalProperties": true,
            "type": "object"
          },
          "type": "array"
        },
        "unknown_is_zero": {
          "description": "Always false: a property a profile doesn't give is unknown, not zero.",
          "type": "boolean"
        }
      },
      "required": [
        "specifications",
        "candidate_profiles",
        "auto_assign",
        "unknown_is_zero"
      ],
      "type": "object"
    },
    "ProfileDescription": {
      "description": "A physical profile, described.",
      "properties": {
        "document_changed": {
          "description": "Always false.",
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "kind": {
          "description": "Always `physical_profiles`.",
          "type": "string"
        },
        "native_projection": {
          "additionalProperties": true,
          "description": "The physical material card the profile becomes in the app.",
          "type": "object"
        },
        "native_validation": {
          "description": "That card's check."
        },
        "param_warnings": {
          "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "physical_assignment": {
          "description": "Always false: describing assigns nothing.",
          "type": "boolean"
        },
        "projection": {
          "description": "What the app can do with the resource: its `status`, and the forms it can take or why it can't.",
          "properties": {
            "omitted": {
              "description": "What the app leaves out of it.",
              "items": {
                "type": "string"
              },
              "type": "array"
            },
            "reason": {
              "description": "Why it is blocked or only a specification.",
              "type": "string"
            },
            "status": {
              "description": "`implemented_pending_batch_validation`: the app can use it. `native_composition`: a studio scene the app builds. `blocked`: not in this build, or not usable as authored. `specification_only`: described, not usable. `reference_only`: a physical profile, read but never assigned.",
              "enum": [
                "implemented_pending_batch_validation",
                "native_composition",
                "blocked",
                "specification_only",
                "reference_only"
              ],
              "type": "string"
            },
            "variants": {
              "description": "The forms it can be used in.",
              "items": {
                "type": "string"
              },
              "type": "array"
            }
          },
          "required": [
            "status"
          ],
          "type": "object"
        },
        "receipts": {
          "$ref": "#/$defs/ProfileReceipts",
          "description": "The SHA-256 digests of the profiles and cards read."
        },
        "resource": {
          "additionalProperties": true,
          "description": "The profile as its catalog holds it, unchanged.",
          "type": "object"
        },
        "source_manifest_unchanged": {
          "description": "Always true.",
          "type": "boolean"
        },
        "sources": {
          "description": "The sources of the profile's properties.",
          "items": {
            "additionalProperties": true,
            "type": "object"
          },
          "type": "array"
        }
      },
      "required": [
        "kind",
        "resource",
        "projection",
        "native_projection",
        "native_validation",
        "sources",
        "receipts",
        "document_changed",
        "physical_assignment",
        "source_manifest_unchanged"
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
    },
    "ProfileSummary": {
      "description": "A physical profile, as a page lists it: a reference material's measured properties to choose\nfrom. It is never assigned to a body by itself.",
      "properties": {
        "family": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "type": "string"
        },
        "name": {
          "description": "Its designation.",
          "type": "string"
        },
        "projection": {
          "description": "What the app can do with the resource: its `status`, and the forms it can take or why it can't.",
          "properties": {
            "omitted": {
              "description": "What the app leaves out of it.",
              "items": {
                "type": "string"
              },
              "type": "array"
            },
            "reason": {
              "description": "Why it is blocked or only a specification.",
              "type": "string"
            },
            "status": {
              "description": "`implemented_pending_batch_validation`: the app can use it. `native_composition`: a studio scene the app builds. `blocked`: not in this build, or not usable as authored. `specification_only`: described, not usable. `reference_only`: a physical profile, read but never assigned.",
              "enum": [
                "implemented_pending_batch_validation",
                "native_composition",
                "blocked",
                "specification_only",
                "reference_only"
              ],
              "type": "string"
            },
            "variants": {
              "description": "The forms it can be used in.",
              "items": {
                "type": "string"
              },
              "type": "array"
            }
          },
          "required": [
            "status"
          ],
          "type": "object"
        },
        "property_count": {
          "description": "How many properties it gives.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "source_status": {
          "description": "Always `reference_selection_required`: someone has to choose it.",
          "type": "string"
        }
      },
      "required": [
        "id",
        "name",
        "family",
        "source_status",
        "projection",
        "property_count"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
    {
      "$ref": "#/$defs/LibraryResource"
    },
    {
      "$ref": "#/$defs/ProfileDescription"
    }
  ],
  "description": "What `render.library.describe` returns: a resource of a catalog, or a physical profile.",
  "title": "LibraryDescription"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
kind, id: exact authored resource. Returns original specification, runtime projection variants and explicit omissions. A concept is not an executable preset.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "render.library.describe",
  "label": "Inspect Render Library Resource",
  "panel": "",
  "params": "kind, id: exact authored resource. Returns original specification, runtime projection variants and explicit omissions. A concept is not an executable preset.",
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
| [0.61.0](../../0.61.0/commands/render.library.describe.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/render.library.describe.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/render.library.describe.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/render.library.describe.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/render.library.describe.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/render.library.describe.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/render.library.describe.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/render.library.describe.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/render.library.describe.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/render.library.describe.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/render.library.describe.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
