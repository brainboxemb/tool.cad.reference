{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "file.verify_export — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-file.verify_export.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/file.verify_export.md)

## Native metadata

```json
{
  "input": {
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
  },
  "output": {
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
}
```

Native metadata comparison only; runtime compatibility is not verified.
