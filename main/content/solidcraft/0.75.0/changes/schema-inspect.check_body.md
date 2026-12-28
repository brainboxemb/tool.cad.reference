{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "inspect.check_body — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/schema-inspect.check_body.html"
}

**Added** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

[Current command](../commands/inspect.check_body.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "StringList": {
        "anyOf": [
          {
            "type": "string"
          },
          {
            "items": {
              "type": "string"
            },
            "maxItems": 10000,
            "type": "array"
          }
        ],
        "description": "A name, or a list of names."
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Check whether bodies are sound: what the kernel's own check refuses, faces that cross, open\nedges and very short edges. It repairs nothing and changes nothing.",
    "properties": {
      "bodies": {
        "anyOf": [
          {
            "$ref": "#/$defs/StringList"
          },
          {
            "type": "null"
          }
        ],
        "description": "The bodies to check, by name. Default (or an empty list): every body of the design, hidden\nones too."
      },
      "tiny_mm": {
        "default": null,
        "description": "An edge shorter than this is a `short_edge`, in mm: above 0, at most 1000000. Default: 0.05.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      }
    },
    "title": "CheckBodyParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "CheckedBody": {
        "description": "What was found on one body.",
        "properties": {
          "body": {
            "description": "The body, by name.",
            "type": "string"
          },
          "closed": {
            "description": "Whether every edge has faces on both sides.",
            "type": "boolean"
          },
          "errors": {
            "description": "How many errors it has.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "findings": {
            "description": "The findings, errors first: at most 200.",
            "items": {
              "$ref": "#/$defs/Finding"
            },
            "type": "array"
          },
          "findings_total": {
            "description": "How many findings there are, when `findings` leaves some out.",
            "format": "uint",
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
          "notes": {
            "description": "How many notes it has.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "body",
          "closed",
          "errors",
          "notes",
          "findings"
        ],
        "type": "object"
      },
      "Finding": {
        "description": "One finding on a body.",
        "properties": {
          "at": {
            "description": "Where it is, `[x, y, z]` in mm in the world: the middle of the edge, or the point where the\nfaces cross. Left out for `invalid`.",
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
          "edge": {
            "description": "The edge's index in the body, as `model.edges` lists it. Left out where no edge is named.",
            "format": "uint",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          },
          "face": {
            "description": "The face's index in the body, as `model.faces` lists it. Left out where no face is named.",
            "format": "uint",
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
          "kind": {
            "$ref": "#/$defs/FindingKind",
            "description": "What it is: `invalid` (the kernel's check refuses the body), `crossing` (an edge runs\nthrough the inside of a face), `open_edge` (a face on one side only), `crowded_edge` (used\nmore than twice) or `short_edge` (shorter than `tiny_mm`)."
          },
          "length_mm": {
            "description": "The edge's exact length in mm, for an open, crowded or short edge.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "severity": {
            "$ref": "#/$defs/Severity",
            "description": "`error` or `note`. An open edge is an error on a body that should be closed and a note on a\nsurface body."
          },
          "why": {
            "description": "Why it is listed, in words.",
            "type": "string"
          }
        },
        "required": [
          "kind",
          "severity",
          "why"
        ],
        "type": "object"
      },
      "FindingKind": {
        "description": "What a finding is. (No doc on the variants: they would make the schema a `oneOf` of constants\ninstead of a plain `enum`.)",
        "enum": [
          "invalid",
          "crossing",
          "open_edge",
          "crowded_edge",
          "short_edge"
        ],
        "type": "string"
      },
      "NotChecked": {
        "description": "A body, or a part of its check, that was not done.",
        "properties": {
          "body": {
            "description": "The body, by name.",
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "why": {
            "description": "What was not checked, and why.",
            "type": "string"
          }
        },
        "required": [
          "body",
          "why"
        ],
        "type": "object"
      },
      "Severity": {
        "description": "How much a finding matters: an `error` makes the body unsound, a `note` is worth knowing.",
        "enum": [
          "error",
          "note"
        ],
        "type": "string"
      },
      "Verdict": {
        "description": "The answer over every body checked: `sound` (nothing found), `usable` (notes only) or `errors`\n(at least one error).",
        "enum": [
          "sound",
          "usable",
          "errors"
        ],
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `inspect.check_body` returns.",
    "properties": {
      "bodies": {
        "description": "Each body looked at, in the design's order or the order asked for.",
        "items": {
          "$ref": "#/$defs/CheckedBody"
        },
        "type": "array"
      },
      "complete": {
        "description": "Whether every check ran on every body asked for.",
        "type": "boolean"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "not_checked": {
        "description": "What was not checked (left out when `complete`).",
        "items": {
          "$ref": "#/$defs/NotChecked"
        },
        "type": "array"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "verdict": {
        "anyOf": [
          {
            "$ref": "#/$defs/Verdict"
          },
          {
            "type": "null"
          }
        ],
        "description": "`sound`, `usable` or `errors`; `null` when no error was found but the check is not complete:\nwhat was not checked is never called sound."
      }
    },
    "required": [
      "verdict",
      "complete",
      "bodies"
    ],
    "title": "CheckBodyResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
