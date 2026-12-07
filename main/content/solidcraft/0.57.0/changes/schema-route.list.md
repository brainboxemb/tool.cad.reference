{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "route.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/schema-route.list.html"
}

**Added** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Current command](../commands/route.list.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "List the saved routes. Takes an empty object.",
    "title": "RouteListParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "RouteAnchorBroken": {
        "description": "Why a saved route's anchor is broken.",
        "oneOf": [
          {
            "const": "path",
            "description": "The occurrence path no longer resolves: an instance on it is gone, suppressed, or no\nlonger under the one before it.",
            "type": "string"
          },
          {
            "const": "point",
            "description": "The anchor does not have a finite world point.",
            "type": "string"
          },
          {
            "const": "component",
            "description": "The path now places a different component than the anchor was made on: the part was\nreplaced.",
            "type": "string"
          },
          {
            "const": "source",
            "description": "The linked source under the anchor changed: the part was re-sourced. Re-attach the\nanchor to accept the new source.",
            "type": "string"
          }
        ]
      },
      "RouteAnchorShown": {
        "description": "One anchor of a listed route: where it sits now, or why it cannot be read.",
        "oneOf": [
          {
            "description": "The anchor resolves: the occurrence it sits on, by name, and its world point.",
            "properties": {
              "anchor": {
                "description": "The anchor's place in the route's list (0 first).",
                "format": "uint",
                "minimum": 0,
                "type": "integer"
              },
              "at": {
                "description": "The anchor's world point, in mm, at the shown placement. Pass this as `point`.",
                "items": {
                  "format": "double",
                  "type": "number"
                },
                "maxItems": 3,
                "minItems": 3,
                "type": "array"
              },
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "occurrence": {
                "description": "The occurrence the anchor sits on, by name (\"root\" for the root).",
                "type": "string"
              },
              "path": {
                "description": "The exact occurrence path from the root (empty for the root itself). Pass this as\n`occurrence` when creating or editing a route from these anchors.",
                "items": {
                  "format": "uint64",
                  "minimum": 0,
                  "type": "integer"
                },
                "type": "array"
              },
              "radius": {
                "description": "The anchor's own bend radius in mm, or `null` if none was given.",
                "format": "double",
                "type": [
                  "number",
                  "null"
                ]
              },
              "round": {
                "description": "Whether the cable may round past this corner instead of passing through it.",
                "type": "boolean"
              },
              "state": {
                "const": "at",
                "type": "string"
              }
            },
            "required": [
              "state",
              "anchor",
              "occurrence",
              "path",
              "at",
              "radius",
              "round"
            ],
            "type": "object"
          },
          {
            "description": "The anchor is broken: its part was deleted, suppressed, reparented or replaced, or the\nlinked source under it was re-read. The route keeps it until it is re-attached.",
            "properties": {
              "anchor": {
                "description": "The anchor's place in the route's list (0 first).",
                "format": "uint",
                "minimum": 0,
                "type": "integer"
              },
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "reason": {
                "$ref": "#/$defs/RouteAnchorBroken"
              },
              "state": {
                "const": "broken",
                "type": "string"
              }
            },
            "required": [
              "state",
              "anchor",
              "reason"
            ],
            "type": "object"
          }
        ]
      },
      "RouteShown": {
        "description": "One listed route.",
        "properties": {
          "anchors": {
            "description": "The route's anchors, in order, each with where it sits or why it cannot be read.",
            "items": {
              "$ref": "#/$defs/RouteAnchorShown"
            },
            "type": "array"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "name": {
            "description": "The route's name.",
            "type": "string"
          },
          "od": {
            "description": "The route's outside diameter, in mm, or `null`: none was given.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "route": {
            "description": "The route's id.",
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "route",
          "name",
          "od",
          "anchors"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `route.list` returns.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "routes": {
        "description": "The design's routes.",
        "items": {
          "$ref": "#/$defs/RouteShown"
        },
        "type": "array"
      }
    },
    "required": [
      "routes"
    ],
    "title": "RouteListed",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
