{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "route.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/schema-route.edit.html"
}

**Added** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Current command](../commands/route.edit.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "RouteAnchorParam": {
        "additionalProperties": false,
        "description": "One anchor of a route: a point on a part, as Motion Trace's `occurrence` and `point`.",
        "properties": {
          "occurrence": {
            "anyOf": [
              {
                "type": [
                  "number",
                  "string"
                ]
              },
              {
                "items": {
                  "minimum": 0,
                  "type": "integer"
                },
                "maxItems": 64,
                "type": "array"
              }
            ],
            "description": "An occurrence or component id or name (0 or \"root\": root), or the full occurrence path (up to 64 ids; [] is root). When saving an anchor, the reference must resolve to one placement; use an occurrence id or full path to resolve ambiguity. An ad-hoc check uses the first placement."
          },
          "point": {
            "anyOf": [
              {
                "items": {
                  "type": "number"
                },
                "maxItems": 3,
                "minItems": 3,
                "type": "array"
              },
              {
                "properties": {
                  "x": {
                    "type": "number"
                  },
                  "y": {
                    "type": "number"
                  },
                  "z": {
                    "type": "number"
                  }
                },
                "required": [
                  "x",
                  "y",
                  "z"
                ],
                "type": "object"
              }
            ],
            "description": "The traced point, in world coordinates (mm) where the parts are placed now: [x, y, z] or {x, y, z}, smaller than 1e7 mm from the origin."
          },
          "radius": {
            "default": null,
            "description": "The smallest bend radius this anchor's bend allows, in mm (above 0). A saved rounded\ncorner needs its own radius. In an ad-hoc check, this defaults to the call's `radius`.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "round": {
            "default": false,
            "description": "Whether the cable may round past this corner at its radius, instead of passing through\nit. Only a corner between two spans can be rounded: the first and last anchors are the\ncable's ends. Default: the cable passes through.",
            "type": "boolean"
          }
        },
        "required": [
          "occurrence",
          "point"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Change a saved route: its name, its outside diameter, or its whole list of anchors. One\nundo step.",
    "properties": {
      "anchors": {
        "description": "The route's new anchors, replacing them all, in `route.check`'s form. Default: keep them.",
        "items": {
          "$ref": "#/$defs/RouteAnchorParam"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "name": {
        "default": null,
        "description": "The route's new name; blank text keeps the name.",
        "type": [
          "string",
          "null"
        ]
      },
      "od": {
        "description": "The route's new outside diameter, in mm (above 0). `null` clears it; omit to keep it.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "route": {
        "description": "A saved route, by id (a number) or name.",
        "type": [
          "number",
          "string"
        ]
      }
    },
    "required": [
      "route"
    ],
    "title": "RouteEditParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `route.edit` returns.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "name": {
        "description": "The route's name.",
        "type": "string"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "route": {
        "description": "The route's id, unchanged by the edit.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "route",
      "name"
    ],
    "title": "RouteEdited",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
