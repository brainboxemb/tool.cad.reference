{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "file.export — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-file.export.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/file.export.md)

[Current command](../commands/file.export.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /properties/stamp ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/stamp `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "default": null,
  "description": "STEP (SolidCraft's own writer) only: add the design's provenance stamp to the header's\nFILE_DESCRIPTION, for `file.verify_export`. Default: false, the header as before; refused\nfor the other formats.",
  "type": [
    "boolean",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /$defs/ExportResult/properties/stamp ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/StampReport"}, {"type": "null"}], "description": "STEP with `stamp: true`: the provenance stamp its header carries."} `` |
| ` /$defs/StampReport ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /$defs/StampReport `

**0.54.1**

Not present.

**0.56.0**

```json
{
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
```

Native metadata comparison only; runtime compatibility is not verified.
