{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "document.certify_geometry — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-document.certify_geometry.html"
}

**Added** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Current command](../commands/document.certify_geometry.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Turn \"Certify geometry\" on or off for the design (Document Settings). On, the design's\nblends, corner patches and offset sheets are built with their bounds proved; off (the default\nfor new designs) they are built by sampling their exact definitions, several times faster,\nand the blend faces so built are proved when something asks for the proof (an export). The\ndesign is evaluated again under the new setting. One undo step; the same setting again\nchanges nothing.",
    "properties": {
      "on": {
        "description": "Whether the design proves its geometry's bounds.",
        "type": "boolean"
      }
    },
    "required": [
      "on"
    ],
    "title": "DocumentCertifyGeometryParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `document.certify_geometry` returns.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "on": {
        "description": "The design's setting now.",
        "type": "boolean"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "on"
    ],
    "title": "DocumentCertifyGeometryResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
