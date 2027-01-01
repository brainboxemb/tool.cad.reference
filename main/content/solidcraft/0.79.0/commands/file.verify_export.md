{
  "referenceBackend": "solidcraft",
  "referenceCategory": "file",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "file.verify_export",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/file.verify_export.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/file.verify_export.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/file.verify_export.json)

## Input JSON Schema

Check an exported drawing PDF or SVG, or a STEP file, against the design it was made from.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string ` | Yes | The exported file: a .pdf, .svg or .step written with a provenance stamp. |  |
| ` design ` | ` string \| null ` | No | The design file to check it against. Default: the design's current file. | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Check an exported drawing PDF or SVG, or a STEP file, against the design it was made from.",
  "properties": {
    "design": {
      "default": null,
      "description": "The design file to check it against. Default: the design's current file.",
      "type": [
        "string",
        "null"
      ]
    },
    "path": {
      "description": "The exported file: a .pdf, .svg or .step written with a provenance stamp.",
      "type": "string"
    }
  },
  "required": [
    "path"
  ],
  "title": "VerifyExportParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`file.verify\_export\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` design ` | ` string ` | Yes | The design file it was checked against. |  |
| ` design_hash ` | ` string ` | Yes | The design file's content fingerprint now. |  |
| ` kind ` | ` string ` | Yes | Its kind: pdf, svg or step. |  |
| ` path ` | ` string ` | Yes | The export checked. |  |
| ` signature ` | [` ExportSignature `](#output-json-schema-type-exportsignature) | Yes |  |  |
| ` status ` | ` string ` | Yes | \`match\`: the export was made from exactly the design's current content; \`changed\`: the design changed since (or the export is of another design); \`not\_stamped\`: the export carries no stamp to check. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` newest_revision ` | ` string \| null ` | No | That drawing's newest revision in the design now. |  |
| ` provenance_head ` | ` string \| null ` | No | The head of the design file's provenance chain now, when it has one. |  |
| ` provenance_head_matches ` | ` boolean \| null ` | No | The stamped provenance head is the design's head now. None when the export named none. |  |
| ` revision_in_design ` | ` boolean \| null ` | No | The stamped revision is one the design's drawing of that name still lists. None for an export with no revision, or a drawing the design no longer has. |  |
| ` stamp ` | [` StampReport `](#output-json-schema-type-stampreport) \| ` null ` | No | What the export's stamp says. |  |


### Structure: ` stamp `

- ` anyOf 1 ` — [` StampReport `](#output-json-schema-type-stampreport)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Output JSON Schema type ExportSignature

` object `

What the design's signature says about the export.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` covers_export ` | ` boolean ` | Yes | A verified signed save of the design signed exactly the content the export was made from. |  |
| ` status ` | ` string ` | Yes | The design file's signature: \`unsigned\`, \`valid\`, \`not\_covered\` (signed earlier, saved since without a key), \`invalid\` or \`unsupported\`, as \`file.verify\` reports it. |  |
| ` fingerprint ` | ` string \| null ` | No | That record's key fingerprint. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` reason ` | ` string \| null ` | No | Why the signature is invalid or unsupported. |  |
| ` record ` | ` integer \| null ` | No | Which record did, counted from 0, oldest first. | minimum: ` 0 `; format: ` "uint" ` |
| ` signer ` | ` string \| null ` | No | That record's signer: an OpenPGP user id, or a key's short id. |  |


#### Output JSON Schema type StampReport

` object `

What a provenance stamp says, as an export carries it. Digests are SHA-256 in lowercase hex.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` design ` | ` string ` | Yes | The design's name. |  |
| ` design_hash ` | ` string ` | Yes | The design's content fingerprint: SHA-256 of its document and every authoritative part, the content a signature binds (caches, previews and signatures left out). |  |
| ` version ` | ` string ` | Yes | The SolidCraft version that wrote the export. |  |
| ` drawing ` | ` string \| null ` | No | The drawing the export shows (drawing exports only). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` line ` | ` string \| null ` | No | The line drawn on the sheet (drawing exports only). It names the signer by name and the last 8 hex digits of its key's fingerprint, never the user id's email address. |  |
| ` provenance_head ` | ` string \| null ` | No | The SHA-256 of the newest record of the design's provenance chain, when it had one. |  |
| ` revision ` | ` string \| null ` | No | The drawing's newest revision when it was exported. |  |
| ` signer ` | ` string \| null ` | No | Who signed exactly the content exported: an OpenPGP user id, or a key's short id. |  |
| ` signer_fingerprint ` | ` string \| null ` | No | That signer's key fingerprint. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ExportSignature": {
      "description": "What the design's signature says about the export.",
      "properties": {
        "covers_export": {
          "description": "A verified signed save of the design signed exactly the content the export was made from.",
          "type": "boolean"
        },
        "fingerprint": {
          "description": "That record's key fingerprint.",
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "reason": {
          "description": "Why the signature is invalid or unsupported.",
          "type": [
            "string",
            "null"
          ]
        },
        "record": {
          "description": "Which record did, counted from 0, oldest first.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "signer": {
          "description": "That record's signer: an OpenPGP user id, or a key's short id.",
          "type": [
            "string",
            "null"
          ]
        },
        "status": {
          "description": "The design file's signature: `unsigned`, `valid`, `not_covered` (signed earlier, saved since\nwithout a key), `invalid` or `unsupported`, as `file.verify` reports it.",
          "type": "string"
        }
      },
      "required": [
        "status",
        "covers_export"
      ],
      "type": "object"
    },
    "StampReport": {
      "description": "What a provenance stamp says, as an export carries it. Digests are SHA-256 in lowercase hex.",
      "properties": {
        "design": {
          "description": "The design's name.",
          "type": "string"
        },
        "design_hash": {
          "description": "The design's content fingerprint: SHA-256 of its document and every authoritative part,\nthe content a signature binds (caches, previews and signatures left out).",
          "type": "string"
        },
        "drawing": {
          "description": "The drawing the export shows (drawing exports only).",
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "line": {
          "description": "The line drawn on the sheet (drawing exports only). It names the signer by name and the\nlast 8 hex digits of its key's fingerprint, never the user id's email address.",
          "type": [
            "string",
            "null"
          ]
        },
        "provenance_head": {
          "description": "The SHA-256 of the newest record of the design's provenance chain, when it had one.",
          "type": [
            "string",
            "null"
          ]
        },
        "revision": {
          "description": "The drawing's newest revision when it was exported.",
          "type": [
            "string",
            "null"
          ]
        },
        "signer": {
          "description": "Who signed exactly the content exported: an OpenPGP user id, or a key's short id.",
          "type": [
            "string",
            "null"
          ]
        },
        "signer_fingerprint": {
          "description": "That signer's key fingerprint.",
          "type": [
            "string",
            "null"
          ]
        },
        "version": {
          "description": "The SolidCraft version that wrote the export.",
          "type": "string"
        }
      },
      "required": [
        "design",
        "design_hash",
        "version"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `file.verify_export` returns.",
  "properties": {
    "design": {
      "description": "The design file it was checked against.",
      "type": "string"
    },
    "design_hash": {
      "description": "The design file's content fingerprint now.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "kind": {
      "description": "Its kind: pdf, svg or step.",
      "type": "string"
    },
    "newest_revision": {
      "description": "That drawing's newest revision in the design now.",
      "type": [
        "string",
        "null"
      ]
    },
    "path": {
      "description": "The export checked.",
      "type": "string"
    },
    "provenance_head": {
      "description": "The head of the design file's provenance chain now, when it has one.",
      "type": [
        "string",
        "null"
      ]
    },
    "provenance_head_matches": {
      "description": "The stamped provenance head is the design's head now. None when the export named none.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "revision_in_design": {
      "description": "The stamped revision is one the design's drawing of that name still lists. None for an\nexport with no revision, or a drawing the design no longer has.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "signature": {
      "$ref": "#/$defs/ExportSignature"
    },
    "stamp": {
      "anyOf": [
        {
          "$ref": "#/$defs/StampReport"
        },
        {
          "type": "null"
        }
      ],
      "description": "What the export's stamp says."
    },
    "status": {
      "description": "`match`: the export was made from exactly the design's current content; `changed`: the\ndesign changed since (or the export is of another design); `not_stamped`: the export carries\nno stamp to check.",
      "type": "string"
    }
  },
  "required": [
    "path",
    "kind",
    "design",
    "status",
    "design_hash",
    "signature"
  ],
  "title": "VerifyExportResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path: an exported .pdf, .svg or .step file; design? (default: the design's current file) → {path, kind, design, status: match | changed | not_stamped, stamp?: {design, drawing?, revision?, design_hash, provenance_head?, signer?, signer_fingerprint?, version}, design_hash, provenance_head?, provenance_head_matches?, revision_in_design?, newest_revision?, signature: {status: unsigned | valid | not_covered | invalid | unsupported, reason?, covers_export, record?, signer?, fingerprint?}}. Checks the provenance stamp a drawing export (stamp, on by default for PDF) or a STEP export (stamp: true) carries against the design file: match when the export was made from exactly the file's content, changed when the design changed since; which drawing revision it shows and whether the design still lists it; and whether a verified signed save of the design signed the exported content. An unsigned design reports signature status unsigned, not an error. Reads local files only.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "shield",
  "id": "file.verify_export",
  "label": "Verify Export",
  "panel": "",
  "params": "path: an exported .pdf, .svg or .step file; design? (default: the design's current file) → {path, kind, design, status: match | changed | not_stamped, stamp?: {design, drawing?, revision?, design_hash, provenance_head?, signer?, signer_fingerprint?, version}, design_hash, provenance_head?, provenance_head_matches?, revision_in_design?, newest_revision?, signature: {status: unsigned | valid | not_covered | invalid | unsupported, reason?, covers_export, record?, signer?, fingerprint?}}. Checks the provenance stamp a drawing export (stamp, on by default for PDF) or a STEP export (stamp: true) carries against the design file: match when the export was made from exactly the file's content, changed when the design changed since; which drawing revision it shows and whether the design still lists it; and whether a verified signed save of the design signed the exported content. An unsigned design reports signature status unsigned, not an error. Reads local files only.",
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
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
