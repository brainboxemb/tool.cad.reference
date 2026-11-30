{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "sheet.export_dxf — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-sheet.export_dxf.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/sheet.export_dxf.md)

[Current command](../commands/sheet.export_dxf.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/DxfUnits ` | **Not present** | ` {"description": "mm or inches, in any case.", "pattern": "^([Mm][Mm]\|[Ii][Nn][Cc][Hh][Ee][Ss])$", "type": "string"} ` |
| ` /properties/hardware_notes ` | See value pair 2 | See value pair 2 |
| ` /properties/layers/description ` | ` "roles: the layer for each role. single: every entity on layer 0. Default: roles." ` | `` "roles: the layer for each role (and, with `hardware_notes`, layer HARDWARE).\nsingle: every entity on layer 0, with no hardware notes. Default: roles." `` |
| ` /properties/markings ` | **Not present** | ` {"default": null, "description": "The markings: the letters' contours on TEXT/ETCH and the bend notes. Default: true; false\nleaves them out, for a cutter that would etch them.", "type": ["boolean", "null"]} ` |
| ` /properties/units ` | See value pair 5 | See value pair 5 |

#### Value pair 2: ` /properties/hardware_notes `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "default": null,
  "description": "A note beside each press-in hardware hole on layer HARDWARE, `M3 nut`, as high as\n`note_height`; not with `layers: single`. Default: false, so the file for a shop is the\nsheet and its mounting holes only.",
  "type": [
    "boolean",
    "null"
  ]
}
```

#### Value pair 5: ` /properties/units `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/DxfUnits"
    },
    {
      "type": "null"
    }
  ],
  "description": "mm: the drawing in millimetres ($INSUNITS 4). inches: every coordinate, radius and text\nheight in inches ($INSUNITS 1, $MEASUREMENT 0), the bend notes' radii and the pocket\nlayers' depths in inches too. Default: mm."
}
```

Native metadata comparison only; runtime compatibility is not verified.
