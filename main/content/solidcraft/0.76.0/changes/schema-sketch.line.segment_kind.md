{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "sketch.line.segment_kind — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/schema-sketch.line.segment_kind.html"
}

**Added** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

[Current command](../commands/sketch.line.segment_kind.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "SegmentKind": {
        "description": "What the Line tool draws with each click.",
        "oneOf": [
          {
            "const": "line",
            "description": "A straight line.",
            "type": "string"
          },
          {
            "const": "arc",
            "description": "An arc, by the way the pointer leaves the chain's last point.",
            "type": "string"
          }
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Switch the window's Line tool between lines and arcs, until switched again, while its chain\nis being drawn and its option for arcs by pointer direction is on. Changes nothing in the\ndesign; to draw such an arc in a call, use `sketch.arc.tangent` with `direction`.",
    "properties": {
      "kind": {
        "anyOf": [
          {
            "$ref": "#/$defs/SegmentKind"
          },
          {
            "type": "null"
          }
        ],
        "default": null,
        "description": "What to draw from here on. Default: the other of the two."
      }
    },
    "title": "SegmentKindParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "SegmentKind": {
        "description": "What the Line tool draws with each click.",
        "oneOf": [
          {
            "const": "line",
            "description": "A straight line.",
            "type": "string"
          },
          {
            "const": "arc",
            "description": "An arc, by the way the pointer leaves the chain's last point.",
            "type": "string"
          }
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `sketch.line.segment_kind` returns. The window switches its Line tool; the design is not\nchanged and nothing is added to undo.",
    "properties": {
      "created": {
        "description": "What the command added to its sketch: the ids the sketch has now and did not before.",
        "properties": {
          "constraints": {
            "description": "Constraint ids, dimensions not among them.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "curves": {
            "description": "Curve ids.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "dimensions": {
            "description": "Dimension ids.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "points": {
            "description": "Point ids.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "wires": {
            "description": "The ids of 3D curves, when the command made any.",
            "items": {
              "type": "string"
            },
            "type": "array"
          }
        },
        "required": [
          "points",
          "curves",
          "constraints",
          "dimensions"
        ],
        "type": "object"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "kind": {
        "anyOf": [
          {
            "$ref": "#/$defs/SegmentKind"
          },
          {
            "type": "null"
          }
        ],
        "description": "What was asked for; left out when the call asked for the other of the two."
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "switched": {
        "description": "Whether the window's Line tool switched; left out where there is no window. False when the\ntool draws that already, or when there is nothing to switch (the status line says why).",
        "type": [
          "boolean",
          "null"
        ]
      }
    },
    "title": "SegmentKindResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
