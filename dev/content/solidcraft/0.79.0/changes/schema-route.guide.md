{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "route.guide — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-route.guide.html"
}

**Added** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

[Current command](../commands/route.guide.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Read an outside right-angle guide from a part, as `route.edit` keeps it. The guide extends\nindefinitely along the edge. Check the actual parts with `route.check`'s `solved_against`.\nChanging the guide clears the accepted installation. One undo step.",
    "properties": {
      "edge": {
        "description": "A world point (mm) within 0.001 mm of a single edge as shown: a convex straight corner\nor an end arc or tangent edge of an outside quarter round. Seams, splines and ambiguous\npicks (including vertices and coincident copies) are refused.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "flip": {
        "default": null,
        "description": "Swap the support and far face directions. This does not change the obstacle or force\ncontact on either face. Default: false.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "radius": {
        "description": "A sharp corner needs a virtual round's radius in mm (above 0, at most 1e6). This does\nnot round the part or set the cable's minimum bend radius. For a real round this only\nchecks the radius; the part's own radius is kept.",
        "exclusiveMinimum": 0,
        "maximum": 1000000.0,
        "type": "number"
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
      "edge",
      "route"
    ],
    "title": "RouteGuideReadParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "RouteGuideShown": {
        "additionalProperties": false,
        "description": "A guide read off an edge, in world mm at the pose shown.",
        "properties": {
          "along": {
            "description": "Across the corner, from that face towards the far one.",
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
          "normal": {
            "description": "Out of the face the cable leans on.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "occurrence": {
            "description": "The part the corner sits on: an occurrence name, as `route.list` shows it.",
            "type": "string"
          },
          "point": {
            "description": "The corner's point: on the edge, or where the rounded corner's faces would meet.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "radius": {
            "description": "The corner's radius, in mm.",
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "occurrence",
          "point",
          "normal",
          "along",
          "radius"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "What `route.guide` returns: the route now carrying the guide, and the guide as it was read.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "guide": {
        "$ref": "#/$defs/RouteGuideShown",
        "description": "The support as it was read from the edge and kept: the part it sits on, the corner's\npoint, the two directions and the radius, all in world mm at the pose shown."
      },
      "name": {
        "description": "The route's name, unchanged.",
        "type": "string"
      },
      "route": {
        "description": "The route's id, unchanged.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "route",
      "name",
      "guide"
    ],
    "title": "RouteGuided",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
