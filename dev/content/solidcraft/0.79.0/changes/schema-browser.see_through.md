{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "browser.see_through — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-browser.see_through.html"
}

**Added** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

[Current command](../commands/browser.see_through.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "FoldPath": {
        "description": "A placement, by the occurrence ids from the design down.",
        "items": {
          "minimum": 0,
          "type": "integer"
        },
        "maxItems": 64,
        "minItems": 1,
        "type": "array"
      },
      "OpacityBodies": {
        "description": "Bodies, by name; a placed copy's name (`KB (K:2)`) is that copy alone.",
        "items": {
          "minLength": 1,
          "type": "string"
        },
        "maxItems": 10000,
        "minItems": 1,
        "type": "array"
      },
      "PlacementPaths": {
        "description": "Placements, each by the occurrence ids from the design down; each with its descendants.",
        "items": {
          "$ref": "#/$defs/FoldPath"
        },
        "maxItems": 10000,
        "minItems": 1,
        "type": "array"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Draw bodies and placements see-through, or as opaque as their appearances say once all of them\nare see-through: the ones given, or the selection. The percentages are `browser.opacity`'s.",
    "properties": {
      "bodies": {
        "$ref": "#/$defs/OpacityBodies"
      },
      "paths": {
        "$ref": "#/$defs/PlacementPaths",
        "description": "Exact placements, each by its occurrence ids: each with everything in it."
      }
    },
    "title": "BrowserSeeThroughParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "OpacityState": {
        "description": "How opaque bodies and placements are drawn in the modelling view, where below 100%.",
        "properties": {
          "bodies": {
            "additionalProperties": {
              "format": "uint8",
              "maximum": 255,
              "minimum": 0,
              "type": "integer"
            },
            "description": "Bodies by name: percent, 0 to 99. Present when there are any.",
            "type": "object"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "placements": {
            "description": "Placements, each with everything in it. Present when there are any.",
            "items": {
              "$ref": "#/$defs/PlacementOpacityState"
            },
            "type": "array"
          }
        },
        "type": "object"
      },
      "PlacementOpacityState": {
        "description": "One placement drawn below 100% opacity.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "path": {
            "description": "Its occurrence path.",
            "items": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          },
          "percent": {
            "description": "Percent, 0 to 99.",
            "format": "uint8",
            "maximum": 255,
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "path",
          "percent"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `browser.opacity` and `browser.see_through` return.",
    "properties": {
      "changed": {
        "description": "How many bodies and placements it was asked for.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "opacity": {
        "$ref": "#/$defs/OpacityState",
        "description": "The bodies and placements below 100% now."
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "percent": {
        "description": "What was asked for.",
        "format": "uint8",
        "maximum": 255,
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "percent",
      "changed",
      "opacity"
    ],
    "title": "BrowserOpacityResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
