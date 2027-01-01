{
  "referenceBackend": "solidcraft",
  "referenceCategory": "annotation",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "annotation.check",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/annotation.check.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/annotation.check.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/annotation.check.json)

## Input JSON Schema

What \`annotation.check\` takes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer \| null ` | No | Only this component's annotations (default: every component's). | default: ` null `; minimum: ` 0 `; format: ` "uint64" ` |
| ` coverage ` | ` boolean ` | No | Include the per-occurrence rule report for annotation.check.compare. | default: ` false ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `annotation.check` takes.",
  "properties": {
    "component": {
      "default": null,
      "description": "Only this component's annotations (default: every component's).",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "coverage": {
      "default": false,
      "description": "Include the per-occurrence rule report for annotation.check.compare.",
      "type": "boolean"
    }
  },
  "title": "CheckParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`annotation.check\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` counts ` | ` array ` of ([` CheckCount `](#output-json-schema-type-checkcount)) | Yes |  |  |
| ` findings ` | ` array ` of ([` CheckFinding `](#output-json-schema-type-checkfinding)) | Yes |  |  |
| ` coverage ` | [` CoverageReport `](#output-json-schema-type-coveragereport) \| ` null ` | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` unchecked ` | ` array ` of ([` UncheckedResult `](#output-json-schema-type-uncheckedresult)) | No | What the rules couldn't judge (left out when there is none). |  |


### Structure: ` counts `

- ` Array item ` — [` CheckCount `](#output-json-schema-type-checkcount)

### Structure: ` coverage `

- ` anyOf 1 ` — [` CoverageReport `](#output-json-schema-type-coveragereport)
- ` anyOf 2 ` — ` null `

### Structure: ` findings `

- ` Array item ` — [` CheckFinding `](#output-json-schema-type-checkfinding)

### Structure: ` unchecked `

- ` Array item ` — [` UncheckedResult `](#output-json-schema-type-uncheckedresult)

### Referenced types

#### Output JSON Schema type CheckCount

` object `

How many findings of one kind.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` count ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` kind ` | [` CheckKind `](#output-json-schema-type-checkkind) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type CheckFinding

` object `

One thing \`annotation.check\` found.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` fix ` | ` string ` | Yes | What fixes it, with the command that does it. |  |
| ` kind ` | [` CheckKind `](#output-json-schema-type-checkkind) | Yes |  |  |
| ` object ` | [` CheckedRecord `](#output-json-schema-type-checkedrecord) | Yes |  |  |
| ` why ` | ` string ` | Yes | What is wrong. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` plane ` | ` integer \| null ` | No | The plane it is on (none for a bend note on no plane, or a dimension of an ordinary sketch). | minimum: ` 0 `; format: ` "uint64" ` |
| ` sketch ` | ` integer \| null ` | No | The sketch it is in, for a dimension of an ordinary sketch. | minimum: ` 0 `; format: ` "uint64" ` |


#### Output JSON Schema type CheckKind

` "lost" ` \| ` "ambiguous" ` \| ` "suppressed" ` \| ` "failed" ` \| ` "unmeasurable" ` \| ` "missing_datum" ` \| ` "invalid_frame" ` \| ` "duplicate_datum" ` \| ` "other_component" ` \| ` "not_a_size" ` \| ` "turned_part" ` \| ` "shape_mismatch" ` \| ` "self_datum" ` \| ` "angle_mismatch" ` \| ` "no_datum_axis" ` \| ` "zone_shape" `

What a finding of \`annotation.check\` is about.

- ` oneOf 1 ` — ` "lost" `: What it references is gone from the model.
- ` oneOf 2 ` — ` "ambiguous" `: Its name finds several faces or edges, and none is chosen.
- ` oneOf 3 ` — ` "suppressed" `: A feature it depends on is suppressed or rolled back.
- ` oneOf 4 ` — ` "failed" `: A feature it depends on failed.
- ` oneOf 5 ` — ` "unmeasurable" `: It can't be worked out yet (for example on a placed component).
- ` oneOf 6 ` — ` "missing_datum" `: A frame names a datum letter no datum feature of its component has.
- ` oneOf 7 ` — ` "invalid_frame" `: A frame whose grammar its component's standard or its pick refuses.
- ` oneOf 8 ` — ` "duplicate_datum" `: A datum feature whose letters another of its component has too.
- ` oneOf 9 ` — ` "other_component" `: A frame or datum feature on a face or edge of a body of another component.
- ` oneOf 10 ` — ` "not_a_size" `: A frame or datum feature on a plane dimension that measures no feature of size: a location, a pitch, a length along an arc, or two faces that face the same way.
- ` oneOf 11 ` — ` "turned_part" `: A plane with dimensions that an older version put on a face of a part standing turned: they measure the face as if seen from another side.
- ` oneOf 12 ` — ` "shape_mismatch" `: A form tolerance on a shape it is not the form of, such as flatness on a hole's wall.
- ` oneOf 13 ` — ` "self_datum" `: A frame that names its own feature as a datum.
- ` oneOf 14 ` — ` "angle_mismatch" `: Parallelism or perpendicularity whose first datum with a direction isn't at 0° or 90° to its feature.
- ` oneOf 15 ` — ` "no_datum_axis" `: A runout with no datum that gives an axis.
- ` oneOf 16 ` — ` "zone_shape" `: A diameter zone on a feature with no axis.

#### Output JSON Schema type CheckedRecord

` object `

The record a finding names.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` not specified ` | Yes | Its id; a dimension's constraint id. |  |
| ` kind ` | ` string ` | Yes | \`plane\`, \`frame\`, \`datum\`, \`dimension\` or \`bend\_note\`. |  |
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


#### Output JSON Schema type CoverageReport

` object `

Snapshot of the checks actually offered by this checker. No inspection or compliance result.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` checker_version ` | ` string ` | Yes |  |  |
| ` design_sha256 ` | ` string ` | Yes | SHA-256 of the saved file, or \`unsaved:\` plus a digest valid only for this checker version. |  |
| ` format ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint32" ` |
| ` rows ` | ` array ` of ([` CoverageRow `](#output-json-schema-type-coveragerow)) | Yes |  |  |
| ` scope ` | ` string ` | Yes | \`all\` or \`component:\<id\>\`. |  |
| ` standards ` | ` array ` of ([` CoverageStandard `](#output-json-schema-type-coveragestandard)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type CoverageRow

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` key ` | [` CoverageKey `](#output-json-schema-type-coveragekey) | Yes |  |  |
| ` outcome ` | [` Outcome `](#output-json-schema-type-outcome) | Yes |  |  |
| ` revision ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint32" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type CoverageStandard

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` edition ` | ` string ` | Yes |  |  |
| ` standard ` | ` string ` | Yes |  |  |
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

#### Output JSON Schema type UncheckedResult

` object `

A frame a rule of what fits what couldn't judge: not wrong, and not known to be right.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` object ` | [` CheckedRecord `](#output-json-schema-type-checkedrecord) | Yes |  |  |
| ` plane ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` rule ` | [` CheckKind `](#output-json-schema-type-checkkind) | Yes | The rule, by the kind its finding would have. |  |
| ` why ` | ` string ` | Yes | What couldn't be told. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "CheckCount": {
      "description": "How many findings of one kind.",
      "properties": {
        "count": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "kind": {
          "$ref": "#/$defs/CheckKind"
        }
      },
      "required": [
        "kind",
        "count"
      ],
      "type": "object"
    },
    "CheckFinding": {
      "description": "One thing `annotation.check` found.",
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
        "fix": {
          "description": "What fixes it, with the command that does it.",
          "type": "string"
        },
        "kind": {
          "$ref": "#/$defs/CheckKind"
        },
        "object": {
          "$ref": "#/$defs/CheckedRecord"
        },
        "plane": {
          "description": "The plane it is on (none for a bend note on no plane, or a dimension of an ordinary sketch).",
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "sketch": {
          "description": "The sketch it is in, for a dimension of an ordinary sketch.",
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "why": {
          "description": "What is wrong.",
          "type": "string"
        }
      },
      "required": [
        "kind",
        "object",
        "component",
        "why",
        "fix"
      ],
      "type": "object"
    },
    "CheckKind": {
      "description": "What a finding of `annotation.check` is about.",
      "oneOf": [
        {
          "const": "lost",
          "description": "What it references is gone from the model.",
          "type": "string"
        },
        {
          "const": "ambiguous",
          "description": "Its name finds several faces or edges, and none is chosen.",
          "type": "string"
        },
        {
          "const": "suppressed",
          "description": "A feature it depends on is suppressed or rolled back.",
          "type": "string"
        },
        {
          "const": "failed",
          "description": "A feature it depends on failed.",
          "type": "string"
        },
        {
          "const": "unmeasurable",
          "description": "It can't be worked out yet (for example on a placed component).",
          "type": "string"
        },
        {
          "const": "missing_datum",
          "description": "A frame names a datum letter no datum feature of its component has.",
          "type": "string"
        },
        {
          "const": "invalid_frame",
          "description": "A frame whose grammar its component's standard or its pick refuses.",
          "type": "string"
        },
        {
          "const": "duplicate_datum",
          "description": "A datum feature whose letters another of its component has too.",
          "type": "string"
        },
        {
          "const": "other_component",
          "description": "A frame or datum feature on a face or edge of a body of another component.",
          "type": "string"
        },
        {
          "const": "not_a_size",
          "description": "A frame or datum feature on a plane dimension that measures no feature of size: a\nlocation, a pitch, a length along an arc, or two faces that face the same way.",
          "type": "string"
        },
        {
          "const": "turned_part",
          "description": "A plane with dimensions that an older version put on a face of a part standing turned: they measure\nthe face as if seen from another side.",
          "type": "string"
        },
        {
          "const": "shape_mismatch",
          "description": "A form tolerance on a shape it is not the form of, such as flatness on a hole's wall.",
          "type": "string"
        },
        {
          "const": "self_datum",
          "description": "A frame that names its own feature as a datum.",
          "type": "string"
        },
        {
          "const": "angle_mismatch",
          "description": "Parallelism or perpendicularity whose first datum with a direction isn't at 0° or 90° to its\nfeature.",
          "type": "string"
        },
        {
          "const": "no_datum_axis",
          "description": "A runout with no datum that gives an axis.",
          "type": "string"
        },
        {
          "const": "zone_shape",
          "description": "A diameter zone on a feature with no axis.",
          "type": "string"
        }
      ]
    },
    "CheckedRecord": {
      "description": "The record a finding names.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "description": "Its id; a dimension's constraint id."
        },
        "kind": {
          "description": "`plane`, `frame`, `datum`, `dimension` or `bend_note`.",
          "type": "string"
        }
      },
      "required": [
        "kind",
        "id"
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
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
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
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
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
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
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
    },
    "UncheckedResult": {
      "description": "A frame a rule of what fits what couldn't judge: not wrong, and not known to be right.",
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
        "object": {
          "$ref": "#/$defs/CheckedRecord"
        },
        "plane": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "rule": {
          "$ref": "#/$defs/CheckKind",
          "description": "The rule, by the kind its finding would have."
        },
        "why": {
          "description": "What couldn't be told.",
          "type": "string"
        }
      },
      "required": [
        "rule",
        "object",
        "plane",
        "component",
        "why"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `annotation.check` returns.",
  "properties": {
    "counts": {
      "items": {
        "$ref": "#/$defs/CheckCount"
      },
      "type": "array"
    },
    "coverage": {
      "anyOf": [
        {
          "$ref": "#/$defs/CoverageReport"
        },
        {
          "type": "null"
        }
      ]
    },
    "findings": {
      "items": {
        "$ref": "#/$defs/CheckFinding"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "unchecked": {
      "description": "What the rules couldn't judge (left out when there is none).",
      "items": {
        "$ref": "#/$defs/UncheckedResult"
      },
      "type": "array"
    }
  },
  "required": [
    "findings",
    "counts"
  ],
  "title": "CheckResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
component?: id (default: every component), coverage?: bool (default: false) → {coverage?: report for annotation.check.compare, findings: [{kind, object: {kind: plane|frame|datum|dimension|bend_note, id}, plane?, component, why, fix}], counts: [{kind, count}], unchecked?: [{rule, object, plane, component, why}]}: what makes the model annotations wrong, in plane order (on each plane: the plane, its dimensions, datums, frames), then the dimensions of ordinary sketches that have a tolerance or are exact (sketch: the sketch's id, in place of plane), then the bend notes. kind is one of a closed list: lost, ambiguous, suppressed, failed, unmeasurable (a plane, frame, datum, dimension or bend note whose reference isn't found as one thing, depends on a suppressed or failed feature, or can't be worked out yet; a plane's dimensions, frames and datums are not listed again for their plane's status), missing_datum (a frame naming a datum letter no datum feature of its component has), invalid_frame (a frame whose grammar its component's standard or its pick refuses), duplicate_datum (a datum feature whose letters another of its component has too), other_component (a frame or datum feature on a face or edge of a body of another component than its plane's), not_a_size (a frame or datum feature on a plane dimension that measures no feature of size: one end at the centre of a circle or arc, a pattern's spacing, a length along an arc, or two faces that face the same way), turned_part (a plane with dimensions that an older version put on a face of a part standing turned: they can measure wrong lengths until the plane and its dimensions are made again), shape_mismatch (a form tolerance on a shape it is not the form of, such as flatness on a hole's wall), self_datum (a frame naming its own feature as a datum), angle_mismatch (parallelism or perpendicularity whose first datum with a direction isn't at 0° or 90° to its feature), no_datum_axis (a runout with no datum that gives an axis), zone_shape (a diameter zone on the distance between two flat faces). The last five are read off the exact model and are the rules annotation.choices {plane, controls} answers by; unchecked lists each frame they couldn't judge (a free-form face, a datum not found) and why. fix says what fixes it and with which command. Lost records are kept, never deleted. Read-only: the same design always gives the same answer.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "annotation.check",
  "label": "Check Annotations",
  "panel": "",
  "params": "component?: id (default: every component), coverage?: bool (default: false) → {coverage?: report for annotation.check.compare, findings: [{kind, object: {kind: plane|frame|datum|dimension|bend_note, id}, plane?, component, why, fix}], counts: [{kind, count}], unchecked?: [{rule, object, plane, component, why}]}: what makes the model annotations wrong, in plane order (on each plane: the plane, its dimensions, datums, frames), then the dimensions of ordinary sketches that have a tolerance or are exact (sketch: the sketch's id, in place of plane), then the bend notes. kind is one of a closed list: lost, ambiguous, suppressed, failed, unmeasurable (a plane, frame, datum, dimension or bend note whose reference isn't found as one thing, depends on a suppressed or failed feature, or can't be worked out yet; a plane's dimensions, frames and datums are not listed again for their plane's status), missing_datum (a frame naming a datum letter no datum feature of its component has), invalid_frame (a frame whose grammar its component's standard or its pick refuses), duplicate_datum (a datum feature whose letters another of its component has too), other_component (a frame or datum feature on a face or edge of a body of another component than its plane's), not_a_size (a frame or datum feature on a plane dimension that measures no feature of size: one end at the centre of a circle or arc, a pattern's spacing, a length along an arc, or two faces that face the same way), turned_part (a plane with dimensions that an older version put on a face of a part standing turned: they can measure wrong lengths until the plane and its dimensions are made again), shape_mismatch (a form tolerance on a shape it is not the form of, such as flatness on a hole's wall), self_datum (a frame naming its own feature as a datum), angle_mismatch (parallelism or perpendicularity whose first datum with a direction isn't at 0° or 90° to its feature), no_datum_axis (a runout with no datum that gives an axis), zone_shape (a diameter zone on the distance between two flat faces). The last five are read off the exact model and are the rules annotation.choices {plane, controls} answers by; unchecked lists each frame they couldn't judge (a free-form face, a datum not found) and why. fix says what fixes it and with which command. Lost records are kept, never deleted. Read-only: the same design always gives the same answer.",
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
| 0.79.0 (current) | metadata changed | input: modified, output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | metadata changed | output: modified |
| 0.74.0 | metadata changed | output: modified |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
