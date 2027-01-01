{
  "referenceBackend": "solidcraft",
  "referenceCategory": "annotation",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "annotation.check.compare",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/annotation.check.compare.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/annotation.check.compare.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/annotation.check.compare.json)

Compare Annotation Checks

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` after ` | [` CoverageReport `](#input-json-schema-type-coveragereport) | Yes |  |  |
| ` before ` | [` CoverageReport `](#input-json-schema-type-coveragereport) | Yes |  |  |


### Referenced types

#### Input JSON Schema type CoverageKey

` object `

Stable within one design. Neither the order of the rows nor a rule revision identifies a check.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` id ` | ` string ` | Yes |  |  |
| ` kind ` | ` string ` | Yes |  |  |
| ` occurrence ` | ` array ` of (` integer `) | Yes | Full path of occurrence IDs. Empty at the root. |  |
| ` rule ` | ` string ` | Yes |  |  |
| ` target ` | ` string ` | Yes | Target kind and a digest of its saved reference, without paths or body names in clear text. |  |
| ` plane ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` sketch ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint64" ` |


#### Input JSON Schema type CoverageReport

` object `

Snapshot of the checks actually offered by this checker. No inspection or compliance result.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` checker_version ` | ` string ` | Yes |  |  |
| ` design_sha256 ` | ` string ` | Yes | SHA-256 of the saved file, or \`unsaved:\` plus a digest valid only for this checker version. |  |
| ` format ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint32" ` |
| ` rows ` | ` array ` of ([` CoverageRow `](#input-json-schema-type-coveragerow)) | Yes |  |  |
| ` scope ` | ` string ` | Yes | \`all\` or \`component:\<id\>\`. |  |
| ` standards ` | ` array ` of ([` CoverageStandard `](#input-json-schema-type-coveragestandard)) | Yes |  |  |


#### Input JSON Schema type CoverageRow

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` key ` | [` CoverageKey `](#input-json-schema-type-coveragekey) | Yes |  |  |
| ` outcome ` | [` Outcome `](#input-json-schema-type-outcome) | Yes |  |  |
| ` revision ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint32" ` |


#### Input JSON Schema type CoverageStandard

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` edition ` | ` string ` | Yes |  |  |
| ` standard ` | ` string ` | Yes |  |  |


#### Input JSON Schema type Outcome

` string ` \| ` object ` \| ` object `



- ` oneOf 1 ` — ` string `: enum: ` ["evaluated", "not_applicable"] `
- ` oneOf 2 ` — ` object `
    - ` finding ` — ` string ` (required in this object)
- ` oneOf 3 ` — ` object `
    - ` unchecked ` — ` string ` (required in this object)

### Exact Input JSON Schema

```json
{
  "$defs": {
    "CoverageKey": {
      "additionalProperties": false,
      "description": "Stable within one design. Neither the order of the rows nor a rule revision identifies a check.",
      "properties": {
        "component": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "id": {
          "type": "string"
        },
        "kind": {
          "type": "string"
        },
        "occurrence": {
          "description": "Full path of occurrence IDs. Empty at the root.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "plane": {
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "rule": {
          "type": "string"
        },
        "sketch": {
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "target": {
          "description": "Target kind and a digest of its saved reference, without paths or body names in clear text.",
          "type": "string"
        }
      },
      "required": [
        "component",
        "occurrence",
        "kind",
        "id",
        "target",
        "rule"
      ],
      "type": "object"
    },
    "CoverageReport": {
      "additionalProperties": false,
      "description": "Snapshot of the checks actually offered by this checker. No inspection or compliance result.",
      "properties": {
        "checker_version": {
          "type": "string"
        },
        "design_sha256": {
          "description": "SHA-256 of the saved file, or `unsaved:` plus a digest valid only for this checker version.",
          "type": "string"
        },
        "format": {
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        },
        "rows": {
          "items": {
            "$ref": "#/$defs/CoverageRow"
          },
          "type": "array"
        },
        "scope": {
          "description": "`all` or `component:<id>`.",
          "type": "string"
        },
        "standards": {
          "items": {
            "$ref": "#/$defs/CoverageStandard"
          },
          "type": "array"
        }
      },
      "required": [
        "format",
        "design_sha256",
        "scope",
        "standards",
        "checker_version",
        "rows"
      ],
      "type": "object"
    },
    "CoverageRow": {
      "additionalProperties": false,
      "properties": {
        "key": {
          "$ref": "#/$defs/CoverageKey"
        },
        "outcome": {
          "$ref": "#/$defs/Outcome"
        },
        "revision": {
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "key",
        "revision",
        "outcome"
      ],
      "type": "object"
    },
    "CoverageStandard": {
      "additionalProperties": false,
      "properties": {
        "component": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "edition": {
          "type": "string"
        },
        "standard": {
          "type": "string"
        }
      },
      "required": [
        "component",
        "standard",
        "edition"
      ],
      "type": "object"
    },
    "Outcome": {
      "oneOf": [
        {
          "enum": [
            "evaluated",
            "not_applicable"
          ],
          "type": "string"
        },
        {
          "additionalProperties": false,
          "properties": {
            "finding": {
              "type": "string"
            }
          },
          "required": [
            "finding"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "unchecked": {
              "type": "string"
            }
          },
          "required": [
            "unchecked"
          ],
          "type": "object"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "after": {
      "$ref": "#/$defs/CoverageReport"
    },
    "before": {
      "$ref": "#/$defs/CoverageReport"
    }
  },
  "required": [
    "before",
    "after"
  ],
  "title": "CompareChecks",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` changed_findings ` | ` array ` of ([` CoverageChange `](#output-json-schema-type-coveragechange)) | Yes |  |  |
| ` incompatible ` | ` array ` of (` string `) | Yes | Any entry prevents comparison. |  |
| ` lost_coverage ` | ` array ` of ([` CoverageChange `](#output-json-schema-type-coveragechange)) | Yes |  |  |
| ` newly_evaluated ` | ` array ` of ([` CoverageChange `](#output-json-schema-type-coveragechange)) | Yes |  |  |
| ` unknown ` | ` array ` of ([` CoverageChange `](#output-json-schema-type-coveragechange)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` changed_findings `

- ` Array item ` — [` CoverageChange `](#output-json-schema-type-coveragechange)

### Structure: ` incompatible `

- ` Array item ` — ` string `

### Structure: ` lost_coverage `

- ` Array item ` — [` CoverageChange `](#output-json-schema-type-coveragechange)

### Structure: ` newly_evaluated `

- ` Array item ` — [` CoverageChange `](#output-json-schema-type-coveragechange)

### Structure: ` unknown `

- ` Array item ` — [` CoverageChange `](#output-json-schema-type-coveragechange)

### Referenced types

#### Output JSON Schema type CoverageChange

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` after ` | [` Outcome `](#output-json-schema-type-outcome) \| ` null ` | Yes |  |  |
| ` before ` | [` Outcome `](#output-json-schema-type-outcome) \| ` null ` | Yes | Null means that the report did not include this row. |  |
| ` key ` | [` CoverageKey `](#output-json-schema-type-coveragekey) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type CoverageKey

` object `

Stable within one design. Neither the order of the rows nor a rule revision identifies a check.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` id ` | ` string ` | Yes |  |  |
| ` kind ` | ` string ` | Yes |  |  |
| ` occurrence ` | ` array ` of (` integer `) | Yes | Full path of occurrence IDs. Empty at the root. |  |
| ` plane ` | ` integer \| null ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` rule ` | ` string ` | Yes |  |  |
| ` sketch ` | ` integer \| null ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` target ` | ` string ` | Yes | Target kind and a digest of its saved reference, without paths or body names in clear text. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Outcome

` string ` \| ` object ` \| ` object `



- ` oneOf 1 ` — ` string `: enum: ` ["evaluated", "not_applicable"] `
- ` oneOf 2 ` — ` object `
    - ` finding ` — ` string ` (required in this object)
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
- ` oneOf 3 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` unchecked ` — ` string ` (required in this object)

### Exact Output JSON Schema

```json
{
  "$defs": {
    "CoverageChange": {
      "properties": {
        "after": {
          "anyOf": [
            {
              "$ref": "#/$defs/Outcome"
            },
            {
              "type": "null"
            }
          ]
        },
        "before": {
          "anyOf": [
            {
              "$ref": "#/$defs/Outcome"
            },
            {
              "type": "null"
            }
          ],
          "description": "Null means that the report did not include this row."
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "key": {
          "$ref": "#/$defs/CoverageKey"
        }
      },
      "required": [
        "key",
        "before",
        "after"
      ],
      "type": "object"
    },
    "CoverageKey": {
      "additionalProperties": false,
      "description": "Stable within one design. Neither the order of the rows nor a rule revision identifies a check.",
      "properties": {
        "component": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "type": "string"
        },
        "kind": {
          "type": "string"
        },
        "occurrence": {
          "description": "Full path of occurrence IDs. Empty at the root.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "plane": {
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "rule": {
          "type": "string"
        },
        "sketch": {
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "target": {
          "description": "Target kind and a digest of its saved reference, without paths or body names in clear text.",
          "type": "string"
        }
      },
      "required": [
        "component",
        "occurrence",
        "plane",
        "sketch",
        "kind",
        "id",
        "target",
        "rule"
      ],
      "type": "object"
    },
    "Outcome": {
      "oneOf": [
        {
          "enum": [
            "evaluated",
            "not_applicable"
          ],
          "type": "string"
        },
        {
          "additionalProperties": false,
          "properties": {
            "finding": {
              "type": "string"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            }
          },
          "required": [
            "finding"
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
            "unchecked": {
              "type": "string"
            }
          },
          "required": [
            "unchecked"
          ],
          "type": "object"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "changed_findings": {
      "items": {
        "$ref": "#/$defs/CoverageChange"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "incompatible": {
      "description": "Any entry prevents comparison.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "lost_coverage": {
      "items": {
        "$ref": "#/$defs/CoverageChange"
      },
      "type": "array"
    },
    "newly_evaluated": {
      "items": {
        "$ref": "#/$defs/CoverageChange"
      },
      "type": "array"
    },
    "unknown": {
      "items": {
        "$ref": "#/$defs/CoverageChange"
      },
      "type": "array"
    }
  },
  "required": [
    "incompatible",
    "lost_coverage",
    "newly_evaluated",
    "changed_findings",
    "unknown"
  ],
  "title": "CoverageDiff",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
before, after: two saved coverage objects from annotation.check → {incompatible, lost_coverage, newly_evaluated, changed_findings, unknown}. Compares only the reports. Missing baseline rows are unknown. No standards certification is implied.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "annotation.check.compare",
  "label": "Compare Annotation Checks",
  "panel": "",
  "params": "before, after: two saved coverage objects from annotation.check → {incompatible, lost_coverage, newly_evaluated, changed_findings, unknown}. Compares only the reports. Missing baseline rows are unknown. No standards certification is implied.",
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
