{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "route.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-route.edit.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/route.edit.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/RouteAnchorParam/properties/normal ` | See value pair 1 | See value pair 1 |
| ` /$defs/RouteSectionParam ` | See value pair 2 | See value pair 2 |
| ` /properties/section ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/RouteSectionParam"}, {"type": "null"}], "description": "The route's new cross-section, as `route.create` takes it. `null` clears it (a round\ncable again); omit to keep it."} `` |

#### Value pair 1: ` /$defs/RouteAnchorParam/properties/normal `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "default": null,
  "description": "A flat cable's face normal at this anchor, as a world direction where the anchor's point\nis read, any length above 0 and not along the route there. It turns with the part. Read\nonly on a saved route with a ribbon `section`: the ribbon's face looks this way here, and\ntwists evenly to the next anchor that holds it. Default: held elsewhere (a rounded corner\nwithout one lies flat around its bend).",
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
}
```

#### Value pair 2: ` /$defs/RouteSectionParam `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "A cable's cross-section that is not round.",
  "oneOf": [
    {
      "description": "A flat cable (a ribbon): `width` across its face and `thickness` through it, in mm,\neach above 0, the width at least the thickness. It bends over its face; `route.check`\nflags a bend in its own plane (edgewise) and reports its twist.",
      "properties": {
        "kind": {
          "const": "ribbon",
          "type": "string"
        },
        "thickness": {
          "description": "Through it, mm.",
          "format": "double",
          "type": "number"
        },
        "width": {
          "description": "Across its face, mm.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "kind",
        "width",
        "thickness"
      ],
      "type": "object"
    }
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
