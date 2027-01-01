{
  "referenceBackend": "solidcraft",
  "referenceCategory": "annotation",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "annotation.check.audit",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/annotation.check.audit.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/annotation.check.audit.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/annotation.check.audit.json)

Find Missing Annotation Checks

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` catalog ` | [` Catalog `](#input-json-schema-type-catalog) | Yes |  |  |
| ` report ` | [` Report `](#input-json-schema-type-report) | Yes |  |  |


### Referenced types

#### Input JSON Schema type Applicability

` string ` \| ` object ` \| ` object `



- ` oneOf 1 ` — ` string `: enum: ` ["applicable"] `
- ` oneOf 2 ` — ` object `
    - ` uncertain ` — ` string ` (required in this object)
- ` oneOf 3 ` — ` object `
    - ` not_applicable ` — ` string ` (required in this object)

#### Input JSON Schema type Catalog

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` obligations ` | ` array ` of ([` Obligation `](#input-json-schema-type-obligation)) | Yes | The entire expected set, including rules with no implementation. |  |
| ` scope ` | [` Scope `](#input-json-schema-type-scope) | Yes |  |  |


#### Input JSON Schema type Check

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` evidence ` | ` string ` | Yes | Observation, finding or reason the checker could not decide. |  |
| ` implementation ` | ` string ` | Yes |  |  |
| ` key ` | [` Key `](#input-json-schema-type-key) | Yes |  |  |
| ` outcome ` | [` Outcome `](#input-json-schema-type-outcome) | Yes |  |  |


#### Input JSON Schema type Edition

` string `

Exactly the editions supported by the model's GD&T settings. enum: ` ["iso1101_2017_iso5459_2024", "asme_y14_5_2018"] `


#### Input JSON Schema type Key

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` rule ` | ` string ` | Yes |  |  |
| ` target ` | [` Target `](#input-json-schema-type-target) | Yes |  |  |


#### Input JSON Schema type Obligation

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` applicability ` | [` Applicability `](#input-json-schema-type-applicability) | Yes |  |  |
| ` basis ` | ` string ` | Yes | Reference or rationale supplied by the catalog author. |  |
| ` key ` | [` Key `](#input-json-schema-type-key) | Yes |  |  |
| ` source ` | [` Source `](#input-json-schema-type-source) | Yes |  |  |
| ` dependencies ` | ` array ` of ([` Target `](#input-json-schema-type-target)) | No | Additional model references needed for this check, on the same plane. | default: ` [] ` |
| ` review ` | [` Review `](#input-json-schema-type-review) \| ` null ` | No |  |  |
| ` waiver ` | [` Waiver `](#input-json-schema-type-waiver) \| ` null ` | No |  |  |


#### Input JSON Schema type Outcome

` string `

enum: ` ["passed", "finding", "missing_geometry", "uncertain"] `


#### Input JSON Schema type Report

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` checks ` | ` array ` of ([` Check `](#input-json-schema-type-check)) | Yes |  |  |
| ` scope ` | [` Scope `](#input-json-schema-type-scope) | Yes |  |  |


#### Input JSON Schema type Review

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` implementation ` | ` string ` | Yes |  |  |
| ` negative_test ` | ` string ` | Yes |  |  |
| ` positive_test ` | ` string ` | Yes |  |  |


#### Input JSON Schema type Scope

` object `

Both producers identify the same document revision, checklist version and model plane.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` catalog_version ` | ` string ` | Yes |  |  |
| ` document ` | ` string ` | Yes | Caller-assigned document and revision identifier. |  |
| ` edition ` | [` Edition `](#input-json-schema-type-edition) | Yes |  |  |
| ` plane ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |


#### Input JSON Schema type Source

` string `

enum: ` ["normative_requirement", "exchange_recommendation", "internal_advice"] `


#### Input JSON Schema type Target

` object ` \| ` object ` \| ` object `



- ` oneOf 1 ` — ` object `
    - ` dimension ` — ` string ` (required in this object)
- ` oneOf 2 ` — ` object `
    - ` datum ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint64" `
- ` oneOf 3 ` — ` object `
    - ` frame ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint64" `

#### Input JSON Schema type Waiver

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` accepted_by ` | ` string ` | Yes |  |  |
| ` reason ` | ` string ` | Yes |  |  |


### Exact Input JSON Schema

```json
{
  "$defs": {
    "Applicability": {
      "oneOf": [
        {
          "enum": [
            "applicable"
          ],
          "type": "string"
        },
        {
          "additionalProperties": false,
          "properties": {
            "uncertain": {
              "type": "string"
            }
          },
          "required": [
            "uncertain"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "not_applicable": {
              "type": "string"
            }
          },
          "required": [
            "not_applicable"
          ],
          "type": "object"
        }
      ]
    },
    "Catalog": {
      "additionalProperties": false,
      "properties": {
        "obligations": {
          "description": "The entire expected set, including rules with no implementation.",
          "items": {
            "$ref": "#/$defs/Obligation"
          },
          "type": "array"
        },
        "scope": {
          "$ref": "#/$defs/Scope"
        }
      },
      "required": [
        "scope",
        "obligations"
      ],
      "type": "object"
    },
    "Check": {
      "additionalProperties": false,
      "properties": {
        "evidence": {
          "description": "Observation, finding or reason the checker could not decide.",
          "type": "string"
        },
        "implementation": {
          "type": "string"
        },
        "key": {
          "$ref": "#/$defs/Key"
        },
        "outcome": {
          "$ref": "#/$defs/Outcome"
        }
      },
      "required": [
        "key",
        "implementation",
        "outcome",
        "evidence"
      ],
      "type": "object"
    },
    "Edition": {
      "description": "Exactly the editions supported by the model's GD&T settings.",
      "enum": [
        "iso1101_2017_iso5459_2024",
        "asme_y14_5_2018"
      ],
      "type": "string"
    },
    "Key": {
      "additionalProperties": false,
      "properties": {
        "rule": {
          "type": "string"
        },
        "target": {
          "$ref": "#/$defs/Target"
        }
      },
      "required": [
        "rule",
        "target"
      ],
      "type": "object"
    },
    "Obligation": {
      "additionalProperties": false,
      "properties": {
        "applicability": {
          "$ref": "#/$defs/Applicability"
        },
        "basis": {
          "description": "Reference or rationale supplied by the catalog author.",
          "type": "string"
        },
        "dependencies": {
          "default": [],
          "description": "Additional model references needed for this check, on the same plane.",
          "items": {
            "$ref": "#/$defs/Target"
          },
          "type": "array"
        },
        "key": {
          "$ref": "#/$defs/Key"
        },
        "review": {
          "anyOf": [
            {
              "$ref": "#/$defs/Review"
            },
            {
              "type": "null"
            }
          ]
        },
        "source": {
          "$ref": "#/$defs/Source"
        },
        "waiver": {
          "anyOf": [
            {
              "$ref": "#/$defs/Waiver"
            },
            {
              "type": "null"
            }
          ]
        }
      },
      "required": [
        "key",
        "source",
        "basis",
        "applicability"
      ],
      "type": "object"
    },
    "Outcome": {
      "enum": [
        "passed",
        "finding",
        "missing_geometry",
        "uncertain"
      ],
      "type": "string"
    },
    "Report": {
      "additionalProperties": false,
      "properties": {
        "checks": {
          "items": {
            "$ref": "#/$defs/Check"
          },
          "type": "array"
        },
        "scope": {
          "$ref": "#/$defs/Scope"
        }
      },
      "required": [
        "scope",
        "checks"
      ],
      "type": "object"
    },
    "Review": {
      "additionalProperties": false,
      "properties": {
        "implementation": {
          "type": "string"
        },
        "negative_test": {
          "type": "string"
        },
        "positive_test": {
          "type": "string"
        }
      },
      "required": [
        "implementation",
        "positive_test",
        "negative_test"
      ],
      "type": "object"
    },
    "Scope": {
      "additionalProperties": false,
      "description": "Both producers identify the same document revision, checklist version and model plane.",
      "properties": {
        "catalog_version": {
          "type": "string"
        },
        "document": {
          "description": "Caller-assigned document and revision identifier.",
          "type": "string"
        },
        "edition": {
          "$ref": "#/$defs/Edition"
        },
        "plane": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "document",
        "plane",
        "edition",
        "catalog_version"
      ],
      "type": "object"
    },
    "Source": {
      "enum": [
        "normative_requirement",
        "exchange_recommendation",
        "internal_advice"
      ],
      "type": "string"
    },
    "Target": {
      "oneOf": [
        {
          "additionalProperties": false,
          "properties": {
            "dimension": {
              "type": "string"
            }
          },
          "required": [
            "dimension"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "datum": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            }
          },
          "required": [
            "datum"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "frame": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            }
          },
          "required": [
            "frame"
          ],
          "type": "object"
        }
      ]
    },
    "Waiver": {
      "additionalProperties": false,
      "properties": {
        "accepted_by": {
          "type": "string"
        },
        "reason": {
          "type": "string"
        }
      },
      "required": [
        "accepted_by",
        "reason"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "catalog": {
      "$ref": "#/$defs/Catalog"
    },
    "report": {
      "$ref": "#/$defs/Report"
    }
  },
  "required": [
    "catalog",
    "report"
  ],
  "title": "AuditParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` applicable ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` component ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` declared ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` evaluated ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` explicit_standard ` | ` boolean ` | Yes |  |  |
| ` missing_checks ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` rows ` | ` array ` of ([` Row `](#output-json-schema-type-row)) | Yes |  |  |
| ` scope ` | [` Scope `](#output-json-schema-type-scope) | Yes |  |  |
| ` unmapped ` | ` array ` of ([` Check `](#output-json-schema-type-check)) | Yes |  |  |
| ` violations ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` rows `

- ` Array item ` — [` Row `](#output-json-schema-type-row)

### Structure: ` unmapped `

- ` Array item ` — [` Check `](#output-json-schema-type-check)

### Referenced types

#### Output JSON Schema type Applicability

` string ` \| ` object ` \| ` object `



- ` oneOf 1 ` — ` string `: enum: ` ["applicable"] `
- ` oneOf 2 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` uncertain ` — ` string ` (required in this object)
- ` oneOf 3 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` not_applicable ` — ` string ` (required in this object)

#### Output JSON Schema type Assessment

` string `

enum: ` ["missing_check", "unknown_applicability", "missing_geometry", "inconclusive", "passed", "finding", "not_applicable"] `


#### Output JSON Schema type Check

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` evidence ` | ` string ` | Yes | Observation, finding or reason the checker could not decide. |  |
| ` implementation ` | ` string ` | Yes |  |  |
| ` key ` | [` Key `](#output-json-schema-type-key) | Yes |  |  |
| ` outcome ` | [` Outcome `](#output-json-schema-type-outcome) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Edition

` string `

Exactly the editions supported by the model's GD&T settings. enum: ` ["iso1101_2017_iso5459_2024", "asme_y14_5_2018"] `


#### Output JSON Schema type Key

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` rule ` | ` string ` | Yes |  |  |
| ` target ` | [` Target `](#output-json-schema-type-target) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Obligation

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` applicability ` | [` Applicability `](#output-json-schema-type-applicability) | Yes |  |  |
| ` basis ` | ` string ` | Yes | Reference or rationale supplied by the catalog author. |  |
| ` dependencies ` | ` array ` of ([` Target `](#output-json-schema-type-target)) | Yes | Additional model references needed for this check, on the same plane. | default: ` [] ` |
| ` key ` | [` Key `](#output-json-schema-type-key) | Yes |  |  |
| ` review ` | [` Review `](#output-json-schema-type-review) \| ` null ` | Yes |  |  |
| ` source ` | [` Source `](#output-json-schema-type-source) | Yes |  |  |
| ` waiver ` | [` Waiver `](#output-json-schema-type-waiver) \| ` null ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Outcome

` string `

enum: ` ["passed", "finding", "missing_geometry", "uncertain"] `


#### Output JSON Schema type Review

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` implementation ` | ` string ` | Yes |  |  |
| ` negative_test ` | ` string ` | Yes |  |  |
| ` positive_test ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Row

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` assessment ` | [` Assessment `](#output-json-schema-type-assessment) | Yes |  |  |
| ` check ` | [` Check `](#output-json-schema-type-check) \| ` null ` | Yes |  |  |
| ` obligation ` | [` Obligation `](#output-json-schema-type-obligation) | Yes |  |  |
| ` review_matches ` | ` boolean ` | Yes | Whether the supplied test references cover the reported implementation version. |  |
| ` unavailable ` | ` array ` of ([` Target `](#output-json-schema-type-target)) | Yes | Model targets that could not be resolved now. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Scope

` object `

Both producers identify the same document revision, checklist version and model plane.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` catalog_version ` | ` string ` | Yes |  |  |
| ` document ` | ` string ` | Yes | Caller-assigned document and revision identifier. |  |
| ` edition ` | [` Edition `](#output-json-schema-type-edition) | Yes |  |  |
| ` plane ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Source

` string `

enum: ` ["normative_requirement", "exchange_recommendation", "internal_advice"] `


#### Output JSON Schema type Target

` object ` \| ` object ` \| ` object `



- ` oneOf 1 ` — ` object `
    - ` dimension ` — ` string ` (required in this object)
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
- ` oneOf 2 ` — ` object `
    - ` datum ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint64" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
- ` oneOf 3 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` frame ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint64" `

#### Output JSON Schema type Waiver

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` accepted_by ` | ` string ` | Yes |  |  |
| ` reason ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "Applicability": {
      "oneOf": [
        {
          "enum": [
            "applicable"
          ],
          "type": "string"
        },
        {
          "additionalProperties": false,
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "uncertain": {
              "type": "string"
            }
          },
          "required": [
            "uncertain"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "not_applicable": {
              "type": "string"
            }
          },
          "required": [
            "not_applicable"
          ],
          "type": "object"
        }
      ]
    },
    "Assessment": {
      "enum": [
        "missing_check",
        "unknown_applicability",
        "missing_geometry",
        "inconclusive",
        "passed",
        "finding",
        "not_applicable"
      ],
      "type": "string"
    },
    "Check": {
      "additionalProperties": false,
      "properties": {
        "evidence": {
          "description": "Observation, finding or reason the checker could not decide.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "implementation": {
          "type": "string"
        },
        "key": {
          "$ref": "#/$defs/Key"
        },
        "outcome": {
          "$ref": "#/$defs/Outcome"
        }
      },
      "required": [
        "key",
        "implementation",
        "outcome",
        "evidence"
      ],
      "type": "object"
    },
    "Edition": {
      "description": "Exactly the editions supported by the model's GD&T settings.",
      "enum": [
        "iso1101_2017_iso5459_2024",
        "asme_y14_5_2018"
      ],
      "type": "string"
    },
    "Key": {
      "additionalProperties": false,
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "rule": {
          "type": "string"
        },
        "target": {
          "$ref": "#/$defs/Target"
        }
      },
      "required": [
        "rule",
        "target"
      ],
      "type": "object"
    },
    "Obligation": {
      "additionalProperties": false,
      "properties": {
        "applicability": {
          "$ref": "#/$defs/Applicability"
        },
        "basis": {
          "description": "Reference or rationale supplied by the catalog author.",
          "type": "string"
        },
        "dependencies": {
          "default": [],
          "description": "Additional model references needed for this check, on the same plane.",
          "items": {
            "$ref": "#/$defs/Target"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "key": {
          "$ref": "#/$defs/Key"
        },
        "review": {
          "anyOf": [
            {
              "$ref": "#/$defs/Review"
            },
            {
              "type": "null"
            }
          ]
        },
        "source": {
          "$ref": "#/$defs/Source"
        },
        "waiver": {
          "anyOf": [
            {
              "$ref": "#/$defs/Waiver"
            },
            {
              "type": "null"
            }
          ]
        }
      },
      "required": [
        "key",
        "source",
        "basis",
        "applicability",
        "dependencies",
        "review",
        "waiver"
      ],
      "type": "object"
    },
    "Outcome": {
      "enum": [
        "passed",
        "finding",
        "missing_geometry",
        "uncertain"
      ],
      "type": "string"
    },
    "Review": {
      "additionalProperties": false,
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "implementation": {
          "type": "string"
        },
        "negative_test": {
          "type": "string"
        },
        "positive_test": {
          "type": "string"
        }
      },
      "required": [
        "implementation",
        "positive_test",
        "negative_test"
      ],
      "type": "object"
    },
    "Row": {
      "properties": {
        "assessment": {
          "$ref": "#/$defs/Assessment"
        },
        "check": {
          "anyOf": [
            {
              "$ref": "#/$defs/Check"
            },
            {
              "type": "null"
            }
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "obligation": {
          "$ref": "#/$defs/Obligation"
        },
        "review_matches": {
          "description": "Whether the supplied test references cover the reported implementation version.",
          "type": "boolean"
        },
        "unavailable": {
          "description": "Model targets that could not be resolved now.",
          "items": {
            "$ref": "#/$defs/Target"
          },
          "type": "array"
        }
      },
      "required": [
        "obligation",
        "check",
        "assessment",
        "review_matches",
        "unavailable"
      ],
      "type": "object"
    },
    "Scope": {
      "additionalProperties": false,
      "description": "Both producers identify the same document revision, checklist version and model plane.",
      "properties": {
        "catalog_version": {
          "type": "string"
        },
        "document": {
          "description": "Caller-assigned document and revision identifier.",
          "type": "string"
        },
        "edition": {
          "$ref": "#/$defs/Edition"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "plane": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "document",
        "plane",
        "edition",
        "catalog_version"
      ],
      "type": "object"
    },
    "Source": {
      "enum": [
        "normative_requirement",
        "exchange_recommendation",
        "internal_advice"
      ],
      "type": "string"
    },
    "Target": {
      "oneOf": [
        {
          "additionalProperties": false,
          "properties": {
            "dimension": {
              "type": "string"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            }
          },
          "required": [
            "dimension"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "datum": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            }
          },
          "required": [
            "datum"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "frame": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            }
          },
          "required": [
            "frame"
          ],
          "type": "object"
        }
      ]
    },
    "Waiver": {
      "additionalProperties": false,
      "properties": {
        "accepted_by": {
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
        "accepted_by",
        "reason"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "applicable": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "component": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "declared": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "evaluated": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "explicit_standard": {
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "missing_checks": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "rows": {
      "items": {
        "$ref": "#/$defs/Row"
      },
      "type": "array"
    },
    "scope": {
      "$ref": "#/$defs/Scope"
    },
    "unmapped": {
      "items": {
        "$ref": "#/$defs/Check"
      },
      "type": "array"
    },
    "violations": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "scope",
    "component",
    "explicit_standard",
    "declared",
    "applicable",
    "evaluated",
    "violations",
    "missing_checks",
    "rows",
    "unmapped"
  ],
  "title": "AuditResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
catalog: {scope, obligations}, report: {scope, checks}. Both scopes name the same document, plane, edition and catalog_version. Match by rule and dimension, frame or datum ID on that model plane. Returns one row per obligation, counts and unmapped checks. A waiver never counts as a check. Read-only. No standards certification is implied.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "annotation.check.audit",
  "label": "Find Missing Annotation Checks",
  "panel": "",
  "params": "catalog: {scope, obligations}, report: {scope, checks}. Both scopes name the same document, plane, edition and catalog_version. Match by rule and dimension, frame or datum ID on that model plane. Returns one row per obligation, counts and unmapped checks. A waiver never counts as a check. Read-only. No standards certification is implied.",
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
| 0.79.0 (current) | added | not compared |

Metadata changes are not a compatibility guarantee.
