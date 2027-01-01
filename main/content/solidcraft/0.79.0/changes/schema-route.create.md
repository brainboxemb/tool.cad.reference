{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "route.create — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-route.create.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/route.create.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/RouteGuideParam ` | See value pair 1 | See value pair 1 |
| ` /properties/guide ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /$defs/RouteGuideParam `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "additionalProperties": false,
  "description": "A support face meeting a perpendicular face at a rounded edge. The guide extends\nindefinitely along the edge (`along` × `normal`), not just across the part's width.",
  "properties": {
    "along": {
      "description": "A nonzero world direction `[x, y, z]` in the support face, perpendicular to `normal`.\nPoints across the edge from the support towards the far side, not along the edge.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "normal": {
      "description": "The support face's outward normal towards the cable, a nonzero world direction `[x, y, z]`.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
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
      "description": "The part the point is on: an occurrence's id (a number) or name (0 or \"root\": the root), at its first placement, or an occurrence path of ids (one instance inside sub-assemblies, at most 64)."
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
      "description": "A world point in mm on the edge where the faces would meet before rounding."
    },
    "radius": {
      "description": "The guide's fillet radius in mm, not a minimum bend radius for the cable. At contact\non the round, the centreline is this radius plus half the cable's `od` from its axis.",
      "exclusiveMinimum": 0,
      "maximum": 1000000.0,
      "type": "number"
    }
  },
  "required": [
    "occurrence",
    "point",
    "along",
    "normal",
    "radius"
  ],
  "type": "object"
}
```

#### Value pair 2: ` /properties/guide `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/RouteGuideParam"
    },
    {
      "type": "null"
    }
  ],
  "description": "The rounded-edge support the cable is installed against: the guide `route.check`\nreads, `{occurrence, point, along, normal, radius}`. Solving, `route.accept` and the\nCable body keep the cable around the corner as the parts move — pushed, never pulled.\nNeeds `od` and `lengths` or `cut_length`. Not with a ribbon `section`. Default: none."
}
```

Native metadata comparison only; runtime compatibility is not verified.
