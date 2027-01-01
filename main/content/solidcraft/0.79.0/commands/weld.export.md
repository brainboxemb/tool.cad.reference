{
  "referenceBackend": "solidcraft",
  "referenceCategory": "weld",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "weld.export",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/weld.export.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/weld.export.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/weld.export.json)

## Input JSON Schema

The design's saved welds as a list for quality assurance: what each weld's record holds, nothing measured, built or worked out beyond the sums the list names. Read only.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bom ` | ` boolean ` | No | csv only: start the file with a UTF-8 byte order mark, which Excel needs to read it as UTF-8. | default: ` false ` |
| ` format ` | [` WeldExportFormat `](#input-json-schema-type-weldexportformat) \| ` null ` | No | csv or json; left out: by the path's ending, else json. |  |
| ` ids ` | ` array \| null ` | No | Only these welds, by the identity weld.create returned. One that does not exist is refused. |  |
| ` numbers ` | ` array \| null ` | No | Only these welds, by their numbers (3 for W3). One that does not exist is refused. |  |
| ` path ` | ` string \| null ` | No | The file to write; left out: the text comes back in the reply. |  |
| ` process ` | ` array \| null ` | No | Only welds whose process is one of these ISO 4063 texts, exactly as saved (135, 131-D). |  |
| ` statuses ` | ` array \| null ` | No | Only welds whose weld.status is one of these (built, no\_longer\_fits, lost, ambiguous, failed, suppressed); fills the status columns as \`with\_status\` does. |  |
| ` weld_type ` | ` array \| null ` | No | Only welds of these types (fillet, butt, edge, plug, spot, seam, stud, surfacing, tack). |  |
| ` with_status ` | ` boolean ` | No | Fill each weld's \`status\` and \`status\_reason\` as weld.status gives them: each weld is found again on its parts as they are now and built on a copy of the design, which takes longer. Left out: those columns stay empty, and only a weld whose passes or intermittent lengths are not at hand is built, to list them. | default: ` false ` |


### Structure: ` format `

- ` anyOf 1 ` — [` WeldExportFormat `](#input-json-schema-type-weldexportformat)
- ` anyOf 2 ` — ` null `

### Structure: ` ids `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` numbers `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint32" `

### Structure: ` process `

- ` Array item ` — ` string `

### Structure: ` statuses `

- ` Array item ` — [` WeldStatusKind `](#input-json-schema-type-weldstatuskind)

### Structure: ` weld_type `

- ` Array item ` — ` string `

### Referenced types

#### Input JSON Schema type WeldExportFormat

` string `

The file a weld export writes. enum: ` ["csv", "json"] `


#### Input JSON Schema type WeldStatusKind

` string `

Built: where its picks' names are now. no\_longer\_fits: its picks are found but a size no longer fits. lost: a part, face or edge it was picked on is gone. ambiguous: a face it was picked on is split into pieces. failed: its picks are found but it does not build there. suppressed: a part, face or edge it was picked on is made by a suppressed or rolled back feature. converted: it is a body now (weld.to\_bodies, SY17); deleting that body lays it again. weld.status only reports this: it builds each weld on a copy of the design and keeps no shape. enum: ` ["built", "no_longer_fits", "lost", "ambiguous", "failed", "suppressed", "converted"] `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "WeldExportFormat": {
      "description": "The file a weld export writes.",
      "enum": [
        "csv",
        "json"
      ],
      "type": "string"
    },
    "WeldStatusKind": {
      "description": "Built: where its picks' names are now. no_longer_fits: its picks are found but a size no longer\nfits. lost: a part, face or edge it was picked on is gone. ambiguous: a face it was picked on is\nsplit into pieces. failed: its picks are found but it does not build there. suppressed: a part,\nface or edge it was picked on is made by a suppressed or rolled back feature. converted: it is a\nbody now (weld.to_bodies, SY17); deleting that body lays it again. weld.status only\nreports this: it builds each weld on a copy of the design and keeps no shape.",
      "enum": [
        "built",
        "no_longer_fits",
        "lost",
        "ambiguous",
        "failed",
        "suppressed",
        "converted"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "The design's saved welds as a list for quality assurance: what each weld's record holds, nothing\nmeasured, built or worked out beyond the sums the list names. Read only.",
  "properties": {
    "bom": {
      "default": false,
      "description": "csv only: start the file with a UTF-8 byte order mark, which Excel needs to read it as UTF-8.",
      "type": "boolean"
    },
    "format": {
      "anyOf": [
        {
          "$ref": "#/$defs/WeldExportFormat"
        },
        {
          "type": "null"
        }
      ],
      "description": "csv or json; left out: by the path's ending, else json."
    },
    "ids": {
      "description": "Only these welds, by the identity weld.create returned. One that does not exist is refused.",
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
    "numbers": {
      "description": "Only these welds, by their numbers (3 for W3). One that does not exist is refused.",
      "items": {
        "format": "uint32",
        "minimum": 0,
        "type": "integer"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "path": {
      "description": "The file to write; left out: the text comes back in the reply.",
      "type": [
        "string",
        "null"
      ]
    },
    "process": {
      "description": "Only welds whose process is one of these ISO 4063 texts, exactly as saved (135, 131-D).",
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "statuses": {
      "description": "Only welds whose weld.status is one of these (built, no_longer_fits, lost, ambiguous,\nfailed, suppressed); fills the status columns as `with_status` does.",
      "items": {
        "$ref": "#/$defs/WeldStatusKind"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "weld_type": {
      "description": "Only welds of these types (fillet, butt, edge, plug, spot, seam, stud, surfacing, tack).",
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "with_status": {
      "default": false,
      "description": "Fill each weld's `status` and `status_reason` as weld.status gives them: each weld is found\nagain on its parts as they are now and built on a copy of the design, which takes longer.\nLeft out: those columns stay empty, and only a weld whose passes or intermittent lengths are\nnot at hand is built, to list them.",
      "type": "boolean"
    }
  },
  "title": "WeldExportParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What a weld export wrote.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` format ` | [` WeldExportFormat `](#output-json-schema-type-weldexportformat) | Yes |  |  |
| ` welds ` | ` integer ` | Yes | How many welds the list holds. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |
| ` path ` | ` string \| null ` | No | The file written, when a path was given. |  |
| ` rows ` | ` integer \| null ` | No | How many rows the csv holds beside its header: one for each side of each weld. | minimum: ` 0 `; format: ` "uint" ` |
| ` text ` | ` string \| null ` | No | The list's text, when no path was given. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type WeldExportFormat

` string `

The file a weld export writes. enum: ` ["csv", "json"] `


### Exact Output JSON Schema

```json
{
  "$defs": {
    "WeldExportFormat": {
      "description": "The file a weld export writes.",
      "enum": [
        "csv",
        "json"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What a weld export wrote.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "format": {
      "$ref": "#/$defs/WeldExportFormat"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "path": {
      "description": "The file written, when a path was given.",
      "type": [
        "string",
        "null"
      ]
    },
    "rows": {
      "description": "How many rows the csv holds beside its header: one for each side of each weld.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "text": {
      "description": "The list's text, when no path was given.",
      "type": [
        "string",
        "null"
      ]
    },
    "welds": {
      "description": "How many welds the list holds.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "format",
    "welds"
  ],
  "title": "WeldExported",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
format?: csv|json (default: by the path's ending, else json); path?: the file to write (left out: the text comes back as text); bom?: true (csv only: a UTF-8 byte order mark first, for Excel); ids?: [weld identities]; numbers?: [weld numbers]; process?: [ISO 4063 texts as saved]; weld_type?: [types]; statuses?: [built|no_longer_fits|lost|ambiguous|failed|suppressed|converted] (each filter given narrows the list; a weld that does not exist is refused); with_status?: true (fill status and status_reason as weld.status gives them: each weld built on a copy of the design, which takes longer; statuses does it too) → {format, welds, rows? (csv), path?, text?}. Every saved weld is listed in number order, whether it builds or not: id, number, label, weld_type, process, position, wps, execution_class, quality, ndt, filler, tail_text, joint_length_mm, deposited_length_mm, passes, layer_count, pass_total, status, status_reason, and for each side its weld_type, size, spans and deposited_length_mm (an intermittent weld's lengths as laid on its joint: none left out or cut off is counted). JSON nests the sides in the weld; CSV has one row a side with the weld's values repeated. A value the record does not hold is null in JSON and empty in CSV (execution_class where the design has none, joint_length_mm always in this version; status and status_reason unless with_status or statuses is given). passes: as saved, else as the weld lays them by itself. Nothing is changed.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "weld",
  "id": "weld.export",
  "label": "Export Welds",
  "panel": "",
  "params": "format?: csv|json (default: by the path's ending, else json); path?: the file to write (left out: the text comes back as text); bom?: true (csv only: a UTF-8 byte order mark first, for Excel); ids?: [weld identities]; numbers?: [weld numbers]; process?: [ISO 4063 texts as saved]; weld_type?: [types]; statuses?: [built|no_longer_fits|lost|ambiguous|failed|suppressed|converted] (each filter given narrows the list; a weld that does not exist is refused); with_status?: true (fill status and status_reason as weld.status gives them: each weld built on a copy of the design, which takes longer; statuses does it too) → {format, welds, rows? (csv), path?, text?}. Every saved weld is listed in number order, whether it builds or not: id, number, label, weld_type, process, position, wps, execution_class, quality, ndt, filler, tail_text, joint_length_mm, deposited_length_mm, passes, layer_count, pass_total, status, status_reason, and for each side its weld_type, size, spans and deposited_length_mm (an intermittent weld's lengths as laid on its joint: none left out or cut off is counted). JSON nests the sides in the weld; CSV has one row a side with the weld's values repeated. A value the record does not hold is null in JSON and empty in CSV (execution_class where the design has none, joint_length_mm always in this version; status and status_reason unless with_status or statuses is given). passes: as saved, else as the weld lays them by itself. Nothing is changed.",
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
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
