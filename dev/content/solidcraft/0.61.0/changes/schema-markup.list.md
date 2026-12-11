{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "markup.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-markup.list.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/markup.list.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "List a design's review markups, with where each one's face, edge, body, feature or\ncomponent stands in the model now.",
    "properties": {
      "set": {
        "default": null,
        "description": "The set's file (`…markups.json`). Default: the one beside the design's file.",
        "type": [
          "string",
          "null"
        ]
      },
      "status": {
        "default": null,
        "description": "Only the markups with this status: `open`, `resolved` or `rejected`. Default: all.",
        "type": [
          "string",
          "null"
        ]
      }
    },
    "title": "MarkupListParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "MarkupAnchor": {
        "description": "What a markup is on, as the set keeps it. `kind` says which: `face` (`body`, `maker`: the\nfeature that made the body, `face`: its lasting name, `at`, `config`?), `edge` (`body`,\n`maker`, `edge`, `at`, `config`?), `body` (`body`, `maker`, `at`?, `config`?), `feature`\n(`feature`: its id, `name`, `at`?), `occurrence` (`path`, `name`, `at`?), `point` (`at`),\n`view` (nothing: the markup's view) or `unanchored` (`why`, `given`?).",
        "properties": {
          "at": {
            "description": "The point marked (mm), where it was then.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": [
              "array",
              "null"
            ]
          },
          "body": {
            "type": [
              "string",
              "null"
            ]
          },
          "config": {
            "description": "The configuration active when it was marked.",
            "type": [
              "string",
              "null"
            ]
          },
          "edge": {
            "type": [
              "string",
              "null"
            ]
          },
          "face": {
            "type": [
              "string",
              "null"
            ]
          },
          "feature": {
            "format": "uint64",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "given": {
            "type": [
              "string",
              "null"
            ]
          },
          "kind": {
            "type": "string"
          },
          "maker": {
            "format": "uint64",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          },
          "name": {
            "type": [
              "string",
              "null"
            ]
          },
          "path": {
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
          "why": {
            "type": [
              "string",
              "null"
            ]
          }
        },
        "required": [
          "kind"
        ],
        "type": "object"
      },
      "MarkupCounts": {
        "description": "How many markups have each status.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "open": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "rejected": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "resolved": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "open",
          "resolved",
          "rejected"
        ],
        "type": "object"
      },
      "MarkupFound": {
        "description": "Where a markup's anchor stands in the model now. `state`: `anchored` (there, at `at`),\n`moved` (there, now at `at`, `moved_by` mm from `was`), `hidden` (the history marker, a\nsuppression or another configuration leaves it out of the model; still in the design),\n`gone` (deleted or replaced: `why` says what it was, in words) or `unchecked` (it could not be\nmeasured: `why`).",
        "properties": {
          "at": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": [
              "array",
              "null"
            ]
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "moved_by": {
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "state": {
            "type": "string"
          },
          "was": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": [
              "array",
              "null"
            ]
          },
          "why": {
            "type": [
              "string",
              "null"
            ]
          }
        },
        "required": [
          "state"
        ],
        "type": "object"
      },
      "MarkupImage": {
        "description": "A picture on a markup.",
        "properties": {
          "at": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "by": {
            "type": "string"
          },
          "bytes": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "file": {
            "description": "`<guid>.png` or `.jpg`: the picture's entry in the design.",
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "in_design": {
            "description": "Whether the design holds the picture's bytes (not after an undo past `markup.image`).",
            "type": "boolean"
          },
          "name": {
            "type": "string"
          }
        },
        "required": [
          "file",
          "name",
          "by",
          "at",
          "bytes",
          "in_design"
        ],
        "type": "object"
      },
      "MarkupMessage": {
        "description": "One message of a markup's thread.",
        "properties": {
          "at": {
            "description": "Unix seconds.",
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "by": {
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "reviewer": {
            "description": "Written by the markup's maker.",
            "type": "boolean"
          },
          "text": {
            "type": "string"
          }
        },
        "required": [
          "by",
          "at",
          "text",
          "reviewer"
        ],
        "type": "object"
      },
      "MarkupOutcome": {
        "description": "Who closed a markup, why and when (Unix seconds).",
        "properties": {
          "at": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "by": {
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "reason": {
            "type": "string"
          }
        },
        "required": [
          "by",
          "reason",
          "at"
        ],
        "type": "object"
      },
      "MarkupRow": {
        "description": "One markup as `markup.list` gives it.",
        "properties": {
          "anchor": {
            "$ref": "#/$defs/MarkupAnchor"
          },
          "by": {
            "description": "Who made it: the reviewer.",
            "type": "string"
          },
          "changed": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "found": {
            "$ref": "#/$defs/MarkupFound"
          },
          "guid": {
            "type": "string"
          },
          "id": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "images": {
            "items": {
              "$ref": "#/$defs/MarkupImage"
            },
            "type": "array"
          },
          "made": {
            "description": "Unix seconds.",
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "note": {
            "description": "The thread's first message.",
            "type": "string"
          },
          "outcome": {
            "anyOf": [
              {
                "$ref": "#/$defs/MarkupOutcome"
              },
              {
                "type": "null"
              }
            ]
          },
          "status": {
            "description": "`open`, `resolved` or `rejected`.",
            "type": "string"
          },
          "thread": {
            "items": {
              "$ref": "#/$defs/MarkupMessage"
            },
            "type": "array"
          },
          "view": {
            "anyOf": [
              {
                "$ref": "#/$defs/MarkupView"
              },
              {
                "type": "null"
              }
            ]
          }
        },
        "required": [
          "id",
          "guid",
          "status",
          "note",
          "thread",
          "anchor",
          "found",
          "images",
          "by",
          "made",
          "changed"
        ],
        "type": "object"
      },
      "MarkupView": {
        "additionalProperties": false,
        "description": "The camera a markup is seen from: the orbit camera's target (mm), yaw and pitch (degrees),\ndistance (mm, above 0) and field of view (degrees, 0 for orthographic, below 180).",
        "properties": {
          "distance": {
            "format": "double",
            "type": "number"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "fov": {
            "default": 0.0,
            "description": "Default: 0 (orthographic).",
            "format": "double",
            "type": "number"
          },
          "pitch": {
            "format": "double",
            "type": "number"
          },
          "target": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "yaw": {
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "target",
          "yaw",
          "pitch",
          "distance",
          "fov"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "The result of `markup.list`.",
    "properties": {
      "counts": {
        "$ref": "#/$defs/MarkupCounts",
        "description": "Over the whole set, whatever `status` asked for."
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
      "markups": {
        "description": "In the set's order (oldest first), only those of `status` when it was given.",
        "items": {
          "$ref": "#/$defs/MarkupRow"
        },
        "type": "array"
      },
      "set": {
        "description": "The set's file.",
        "type": "string"
      }
    },
    "required": [
      "set",
      "format",
      "counts",
      "markups"
    ],
    "title": "MarkupList",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
