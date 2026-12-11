{
  "referenceBackend": "solidcraft",
  "referenceCategory": "weld",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "weld.status",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/weld.status.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/weld.status.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/weld.status.json)

## Input JSON Schema

Where the design's welds stand with their parts as they are now: each found again by its picks' names and built there. Read only: nothing is saved.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer \| null ` | No | One weld, by the identity weld.create returned; left out: every weld. | minimum: ` 0 `; format: ` "uint64" ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Where the design's welds stand with their parts as they are now: each found again by its picks'\nnames and built there. Read only: nothing is saved.",
  "properties": {
    "id": {
      "description": "One weld, by the identity weld.create returned; left out: every weld.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    }
  },
  "title": "WeldStatusParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Each weld's status, in the design's order.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` welds ` | ` array ` of ([` WeldStatusEntry `](#output-json-schema-type-weldstatusentry)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` welds `

- ` Array item ` — [` WeldStatusEntry `](#output-json-schema-type-weldstatusentry)

### Referenced types

#### Output JSON Schema type WeldStatusEntry

` object `

One weld's status.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes | Weld identity. | minimum: ` 0 `; format: ` "uint64" ` |
| ` number ` | ` string ` | Yes | Visible weld number, W1, W2, etc. |  |
| ` status ` | [` WeldStatusKind `](#output-json-schema-type-weldstatuskind) | Yes |  |  |
| ` faces ` | ` array ` of (` integer `) | No | ambiguous: the pieces it was split into (that part's face indices), offered to pick from. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` fits_mm ` | ` number \| null ` | No | no\_longer\_fits: that size's value, mm. | format: ` "double" ` |
| ` part ` | ` string \| null ` | No | ambiguous: the part whose face was split. |  |
| ` size ` | ` string \| null ` | No | no\_longer\_fits: the size that fits, its name among the weld's sizes (d, w, …). |  |
| ` why ` | ` string \| null ` | No | Why, in the builder's words: for every status but built. |  |


#### Output JSON Schema type WeldStatusKind

` string `

Built: where its picks' names are now. no\_longer\_fits: its picks are found but a size no longer fits. lost: a part, face or edge it was picked on is gone. ambiguous: a face it was picked on is split into pieces. failed: its picks are found but it does not build there. suppressed: a part, face or edge it was picked on is made by a suppressed or rolled back feature. weld.status only reports this: it builds each weld on a copy of the design and keeps no shape. enum: ` ["built", "no_longer_fits", "lost", "ambiguous", "failed", "suppressed"] `


### Exact Output JSON Schema

```json
{
  "$defs": {
    "WeldStatusEntry": {
      "description": "One weld's status.",
      "properties": {
        "faces": {
          "description": "ambiguous: the pieces it was split into (that part's face indices), offered to pick from.",
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "fits_mm": {
          "description": "no_longer_fits: that size's value, mm.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "id": {
          "description": "Weld identity.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "number": {
          "description": "Visible weld number, W1, W2, etc.",
          "type": "string"
        },
        "part": {
          "description": "ambiguous: the part whose face was split.",
          "type": [
            "string",
            "null"
          ]
        },
        "size": {
          "description": "no_longer_fits: the size that fits, its name among the weld's sizes (d, w, …).",
          "type": [
            "string",
            "null"
          ]
        },
        "status": {
          "$ref": "#/$defs/WeldStatusKind"
        },
        "why": {
          "description": "Why, in the builder's words: for every status but built.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "id",
        "number",
        "status"
      ],
      "type": "object"
    },
    "WeldStatusKind": {
      "description": "Built: where its picks' names are now. no_longer_fits: its picks are found but a size no longer\nfits. lost: a part, face or edge it was picked on is gone. ambiguous: a face it was picked on is\nsplit into pieces. failed: its picks are found but it does not build there. suppressed: a part,\nface or edge it was picked on is made by a suppressed or rolled back feature. weld.status only\nreports this: it builds each weld on a copy of the design and keeps no shape.",
      "enum": [
        "built",
        "no_longer_fits",
        "lost",
        "ambiguous",
        "failed",
        "suppressed"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "Each weld's status, in the design's order.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "welds": {
      "items": {
        "$ref": "#/$defs/WeldStatusEntry"
      },
      "type": "array"
    }
  },
  "required": [
    "welds"
  ],
  "title": "WeldStatuses",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
id?: one weld's identity (else every weld) → welds: [{id, number, status: built|no_longer_fits|lost|ambiguous|failed|suppressed, why?, size?, fits_mm?, part?, faces?}], each weld found again by its picks' names on the parts as they are now; nothing saved
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "weld",
  "id": "weld.status",
  "label": "Weld Status",
  "panel": "",
  "params": "id?: one weld's identity (else every weld) → welds: [{id, number, status: built|no_longer_fits|lost|ambiguous|failed|suppressed, why?, size?, fits_mm?, part?, faces?}], each weld found again by its picks' names on the parts as they are now; nothing saved",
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
| 0.61.0 (current) | added | not compared |

Metadata changes are not a compatibility guarantee.
