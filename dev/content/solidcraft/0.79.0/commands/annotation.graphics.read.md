{
  "referenceBackend": "solidcraft",
  "referenceCategory": "annotation",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "annotation.graphics.read",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/annotation.graphics.read.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/annotation.graphics.read.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/annotation.graphics.read.json)

Review Drawn PMI Text

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` feature ` | ` integer ` | Yes | Import feature returned by file.insert\_step. STEP ids are local to that file. | minimum: ` 0 `; format: ` "uint64" ` |
| ` items ` | ` array \| null ` | No | Top-level callouts or standalone occurrences. Omit for all in this file. |  |
| ` search ` | ` string \| null ` | No | Substring of the original text, name or kind hint. Ignores case. |  |


### Structure: ` items `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "feature": {
      "description": "Import feature returned by file.insert_step. STEP ids are local to that file.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "items": {
      "description": "Top-level callouts or standalone occurrences. Omit for all in this file.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "search": {
      "description": "Substring of the original text, name or kind hint. Ignores case.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "feature"
  ],
  "title": "ReviewParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` feature ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` readings ` | ` array ` of ([` Reading `](#output-json-schema-type-reading)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` readings `

- ` Array item ` — [` Reading `](#output-json-schema-type-reading)

### Referenced types

#### Output JSON Schema type Reading

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` faces ` | ` array ` of (` integer `) | Yes |  |  |
| ` item ` | ` integer ` | Yes | STEP record numbers, never ids of authored annotations or of model faces. | minimum: ` 0 `; format: ` "uint64" ` |
| ` kinds ` | ` array ` of (` string `) | Yes | Names on the drawn items. Hints only. |  |
| ` missing ` | ` array ` of (` integer `) | Yes |  |  |
| ` name ` | ` string ` | Yes |  |  |
| ` occurrences ` | ` array ` of (` integer `) | Yes |  |  |
| ` planes ` | ` array ` of (` integer `) | Yes |  |  |
| ` reasons ` | ` array ` of (` string `) | Yes |  |  |
| ` semantic ` | ` array ` of (` integer `) | Yes |  |  |
| ` state ` | [` ReviewState `](#output-json-schema-type-reviewstate) | Yes |  |  |
| ` texts ` | ` array ` of ([` SourceText `](#output-json-schema-type-sourcetext)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ReviewState

` "linked" ` \| ` "unknown" ` \| ` "check" `



- ` oneOf 1 ` — ` "linked" `: Linked to existing data, even if SolidCraft did not import the requirement.
- ` oneOf 2 ` — ` "unknown" `: Missing or ambiguous evidence.
- ` oneOf 3 ` — ` "check" `: Check the text, target and units before entering any values.

#### Output JSON Schema type SourceText

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` owner ` | ` integer ` | Yes | The callout or occurrence that owns this text. | minimum: ` 0 `; format: ` "uint64" ` |
| ` placement ` | ` integer \| null ` | Yes | Literal placement in the STEP file, when supplied. | minimum: ` 0 `; format: ` "uint64" ` |
| ` record ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` source ` | ` string ` | Yes | literal or validation |  |
| ` text ` | ` string ` | Yes | Decoded STEP string, including the original separators and signs. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "Reading": {
      "properties": {
        "faces": {
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "item": {
          "description": "STEP record numbers, never ids of authored annotations or of model faces.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "kinds": {
          "description": "Names on the drawn items. Hints only.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "missing": {
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "name": {
          "type": "string"
        },
        "occurrences": {
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "planes": {
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "reasons": {
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "semantic": {
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "state": {
          "$ref": "#/$defs/ReviewState"
        },
        "texts": {
          "items": {
            "$ref": "#/$defs/SourceText"
          },
          "type": "array"
        }
      },
      "required": [
        "item",
        "name",
        "occurrences",
        "kinds",
        "texts",
        "planes",
        "faces",
        "semantic",
        "missing",
        "state",
        "reasons"
      ],
      "type": "object"
    },
    "ReviewState": {
      "oneOf": [
        {
          "const": "linked",
          "description": "Linked to existing data, even if SolidCraft did not import the requirement.",
          "type": "string"
        },
        {
          "const": "unknown",
          "description": "Missing or ambiguous evidence.",
          "type": "string"
        },
        {
          "const": "check",
          "description": "Check the text, target and units before entering any values.",
          "type": "string"
        }
      ]
    },
    "SourceText": {
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "owner": {
          "description": "The callout or occurrence that owns this text.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "placement": {
          "description": "Literal placement in the STEP file, when supplied.",
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "record": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "source": {
          "description": "literal or validation",
          "type": "string"
        },
        "text": {
          "description": "Decoded STEP string, including the original separators and signs.",
          "type": "string"
        }
      },
      "required": [
        "owner",
        "record",
        "placement",
        "source",
        "text"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "feature": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "readings": {
      "items": {
        "$ref": "#/$defs/Reading"
      },
      "type": "array"
    }
  },
  "required": [
    "feature",
    "readings"
  ],
  "title": "ReviewResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
feature: Import id from file.insert_step, items?: [STEP callout ids] (default all), search?: substring of text, name or kind → readings with source texts, occurrences, plane and face records, semantic links, state and reasons. Linked items already have data. Check all other readings against the drawing before entering any requirement. Read-only.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "annotation.graphics.read",
  "label": "Review Drawn PMI Text",
  "panel": "",
  "params": "feature: Import id from file.insert_step, items?: [STEP callout ids] (default all), search?: substring of text, name or kind → readings with source texts, occurrences, plane and face records, semantic links, state and reasons. Linked items already have data. Check all other readings against the drawing before entering any requirement. Read-only.",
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
