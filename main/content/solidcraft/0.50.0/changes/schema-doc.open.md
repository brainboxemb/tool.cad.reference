{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "doc.open — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-doc.open.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/doc.open.md)

[Current command](../commands/doc.open.md)

## Input: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /properties/color ` | See value pair 1 | See value pair 1 |
| ` /properties/components ` | **Not present** | ` {"description": "For a KiCad board only (ignored for other files): the components' 3D models. Default: true.", "type": "boolean"} ` |
| ` /properties/copper ` | **Not present** | `` {"anyOf": [{"enum": ["none", "overlay", "mesh"], "type": "string"}, {"type": "boolean"}], "description": "For a KiCad board only (ignored for other files): the copper, `overlay`, `none` or `mesh`.\nDefault: overlay."} `` |
| ` /properties/representation ` | **Not present** | `` {"description": "For a KiCad board only (ignored for other files): `mesh`.", "type": "string"} `` |
| ` /properties/silkscreen ` | **Not present** | ` {"description": "For a KiCad board only (ignored for other files): the silkscreen. Default: true.", "type": "boolean"} ` |
| ` /properties/tab ` | See value pair 6 | See value pair 6 |
| ` /properties/thickness ` | **Not present** | ` {"description": "For a KiCad board only (ignored for other files): its thickness in mm. Default: the board's.", "exclusiveMinimum": 0, "maximum": 1000, "type": "number"} ` |

#### Value pair 1: ` /properties/color `

**0.49.0**

Not present.

**0.50.0**

```json
{
  "anyOf": [
    {
      "description": "#rrggbb",
      "type": "string"
    },
    {
      "items": {
        "maximum": 255,
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    }
  ],
  "description": "For a KiCad board only (ignored for other files): the substrate colour."
}
```

#### Value pair 6: ` /properties/tab `

**0.49.0**

Not present.

**0.50.0**

```json
{
  "default": null,
  "description": "The desktop app only (ignored elsewhere): open the file as a design in a new tab at this\nplace among the tabs (0 the first, past the last at the end), never in place of the design\nshown; a design already open shows its tab instead. Given with `new_tab`, the place wins.",
  "format": "uint64",
  "minimum": 0,
  "type": [
    "integer",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
