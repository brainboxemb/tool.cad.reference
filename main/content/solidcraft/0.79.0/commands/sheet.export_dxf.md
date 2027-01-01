{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sheet",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sheet.export_dxf",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sheet.export_dxf.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sheet.export_dxf.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sheet.export_dxf.json)

## Input JSON Schema

Export a sheet's flat pattern as a DXF drawing (AutoCAD 2000, mm): the outline, the cut-outs, the letters, the bend lines and their notes, each on the layer for its role.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bend_lines ` | ` boolean \| null ` | No | The bend lines on layers BEND\_UP and BEND\_DOWN. Default: true; false leaves them out, for a cutter that would cut them. | default: ` null ` |
| ` bend_notes ` | ` boolean \| null ` | No | A note beside each bend line, \`B1 UP 90° R1\`, and each formed bead, \`BEAD UP D2 W10\`, on layer BEND\_NOTES. Default: false. | default: ` null ` |
| ` body ` | ` string \| null ` | No | The sheet metal body. Default: the last sheet. Not with \`per\_body\`. | default: ` null ` |
| ` curves ` | [` DxfCurves `](#input-json-schema-type-dxfcurves) \| ` null ` | No | exact: an ellipse as ELLIPSE, splines, text outlines and the other Béziers as SPLINE. arcs: tangent arcs and lines within 0.001 mm, for machines that read only those. Default: exact. |  |
| ` hardware_notes ` | ` boolean \| null ` | No | A note beside each press-in hardware hole on layer HARDWARE, \`M3 nut\`, as high as \`note\_height\`; not with \`layers: single\`. Default: false, so the file for a shop is the sheet and its mounting holes only. | default: ` null ` |
| ` layers ` | [` DxfLayers `](#input-json-schema-type-dxflayers) \| ` null ` | No | roles: the layer for each role (and, with \`hardware\_notes\`, layer HARDWARE). single: every entity on layer 0, with no hardware notes. Default: roles. |  |
| ` markings ` | ` boolean \| null ` | No | The markings: the letters' contours on TEXT/ETCH and the notes of bends and formed beads. Default: true; false leaves them out, for a cutter that would etch them. The notes beside hardware holes are asked for on their own (\`hardware\_notes\`). | default: ` null ` |
| ` note_height ` | [` DxfNoteHeight `](#input-json-schema-type-dxfnoteheight) \| ` null ` | No | How high the letters of \`bend\_notes\` and \`hardware\_notes\` are, in mm. Default: 3; a call with neither doesn't use it, but a value out of range is refused either way. |  |
| ` path ` | ` string \| null ` | No | The file to write. Default (or blank): no file, and the reply holds the DXF text. With \`per\_body\`, one file per sheet body, \`\<path\>-\<body\>.dxf\`. | default: ` null ` |
| ` per_body ` | ` boolean \| null ` | No | A file for every sheet body, or their DXF texts when there is no \`path\`. Not with \`body\`. Default: false. | default: ` null ` |
| ` profile ` | [` DxfProfile `](#input-json-schema-type-dxfprofile) \| ` null ` | No | A DXF profile: which layer, colour and linetype each role is written with, and the roles left out. A profile file's path, or the profile itself as an object (\`docs/formats/dxf-profiles.md\`). Default: the standard layers. Not with \`layers: single\`. |  |
| ` text ` | [` DxfText `](#input-json-schema-type-dxftext) \| ` null ` | No | cut: the letters text cut through the sheet are cut contours on layer TEXT. etch: single contours on layer ETCH, and the sheet keeps its material there. Text machined to a depth is always on ETCH. Default: cut. |  |
| ` units ` | [` DxfUnits `](#input-json-schema-type-dxfunits) \| ` null ` | No | mm: the drawing in millimetres ($INSUNITS 4). inches: every coordinate, radius and text height in inches ($INSUNITS 1, $MEASUREMENT 0), the bend notes' radii and the pocket layers' depths in inches too. Default: mm. |  |


### Structure: ` curves `

- ` anyOf 1 ` — [` DxfCurves `](#input-json-schema-type-dxfcurves)
- ` anyOf 2 ` — ` null `

### Structure: ` layers `

- ` anyOf 1 ` — [` DxfLayers `](#input-json-schema-type-dxflayers)
- ` anyOf 2 ` — ` null `

### Structure: ` note_height `

- ` anyOf 1 ` — [` DxfNoteHeight `](#input-json-schema-type-dxfnoteheight)
- ` anyOf 2 ` — ` null `

### Structure: ` profile `

- ` anyOf 1 ` — [` DxfProfile `](#input-json-schema-type-dxfprofile)
- ` anyOf 2 ` — ` null `

### Structure: ` text `

- ` anyOf 1 ` — [` DxfText `](#input-json-schema-type-dxftext)
- ` anyOf 2 ` — ` null `

### Structure: ` units `

- ` anyOf 1 ` — [` DxfUnits `](#input-json-schema-type-dxfunits)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type DxfCurves

` string `

exact or arcs, in any case. pattern: ` "^([Ee][Xx][Aa][Cc][Tt]\|[Aa][Rr][Cc][Ss])$" `


#### Input JSON Schema type DxfLayers

` string `

roles or single, in any case. pattern: ` "^([Rr][Oo][Ll][Ee][Ss]\|[Ss][Ii][Nn][Gg][Ll][Ee])$" `


#### Input JSON Schema type DxfNoteHeight

` number `

How high a bend note's letters are, in mm. minimum: ` 0.1 `; maximum: ` 100.0 `


#### Input JSON Schema type DxfProfile

` string ` \| ` object `

A DXF profile file's path, or the profile itself: \{format: "solidcraft-dxf-profile", version?, name?, note?, roles?: \{\<role\>: \{on?, layer?, color?, linetype?\}\}\}.

- ` anyOf 1 ` — ` string `: minLength: ` 1 `
- ` anyOf 2 ` — ` object `

#### Input JSON Schema type DxfText

` string `

cut or etch, in any case. pattern: ` "^([Cc][Uu][Tt]\|[Ee][Tt][Cc][Hh])$" `


#### Input JSON Schema type DxfUnits

` string `

mm or inches, in any case. pattern: ` "^([Mm][Mm]\|[Ii][Nn][Cc][Hh][Ee][Ss])$" `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "DxfCurves": {
      "description": "exact or arcs, in any case.",
      "pattern": "^([Ee][Xx][Aa][Cc][Tt]|[Aa][Rr][Cc][Ss])$",
      "type": "string"
    },
    "DxfLayers": {
      "description": "roles or single, in any case.",
      "pattern": "^([Rr][Oo][Ll][Ee][Ss]|[Ss][Ii][Nn][Gg][Ll][Ee])$",
      "type": "string"
    },
    "DxfNoteHeight": {
      "description": "How high a bend note's letters are, in mm.",
      "maximum": 100.0,
      "minimum": 0.1,
      "type": "number"
    },
    "DxfProfile": {
      "anyOf": [
        {
          "minLength": 1,
          "type": "string"
        },
        {
          "required": [
            "format"
          ],
          "type": "object"
        }
      ],
      "description": "A DXF profile file's path, or the profile itself: {format: \"solidcraft-dxf-profile\", version?, name?, note?, roles?: {<role>: {on?, layer?, color?, linetype?}}}."
    },
    "DxfText": {
      "description": "cut or etch, in any case.",
      "pattern": "^([Cc][Uu][Tt]|[Ee][Tt][Cc][Hh])$",
      "type": "string"
    },
    "DxfUnits": {
      "description": "mm or inches, in any case.",
      "pattern": "^([Mm][Mm]|[Ii][Nn][Cc][Hh][Ee][Ss])$",
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Export a sheet's flat pattern as a DXF drawing (AutoCAD 2000, mm): the outline, the cut-outs,\nthe letters, the bend lines and their notes, each on the layer for its role.",
  "properties": {
    "bend_lines": {
      "default": null,
      "description": "The bend lines on layers BEND_UP and BEND_DOWN. Default: true; false leaves them out, for\na cutter that would cut them.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "bend_notes": {
      "default": null,
      "description": "A note beside each bend line, `B1 UP 90° R1`, and each formed bead, `BEAD UP D2 W10`, on\nlayer BEND_NOTES. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "body": {
      "default": null,
      "description": "The sheet metal body. Default: the last sheet. Not with `per_body`.",
      "type": [
        "string",
        "null"
      ]
    },
    "curves": {
      "anyOf": [
        {
          "$ref": "#/$defs/DxfCurves"
        },
        {
          "type": "null"
        }
      ],
      "description": "exact: an ellipse as ELLIPSE, splines, text outlines and the other Béziers as SPLINE.\narcs: tangent arcs and lines within 0.001 mm, for machines that read only those.\nDefault: exact."
    },
    "hardware_notes": {
      "default": null,
      "description": "A note beside each press-in hardware hole on layer HARDWARE, `M3 nut`, as high as\n`note_height`; not with `layers: single`. Default: false, so the file for a shop is the\nsheet and its mounting holes only.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "layers": {
      "anyOf": [
        {
          "$ref": "#/$defs/DxfLayers"
        },
        {
          "type": "null"
        }
      ],
      "description": "roles: the layer for each role (and, with `hardware_notes`, layer HARDWARE).\nsingle: every entity on layer 0, with no hardware notes. Default: roles."
    },
    "markings": {
      "default": null,
      "description": "The markings: the letters' contours on TEXT/ETCH and the notes of bends and formed beads.\nDefault: true; false leaves them out, for a cutter that would etch them. The notes beside\nhardware holes are asked for on their own (`hardware_notes`).",
      "type": [
        "boolean",
        "null"
      ]
    },
    "note_height": {
      "anyOf": [
        {
          "$ref": "#/$defs/DxfNoteHeight"
        },
        {
          "type": "null"
        }
      ],
      "description": "How high the letters of `bend_notes` and `hardware_notes` are, in mm. Default: 3; a call\nwith neither doesn't use it, but a value out of range is refused either way."
    },
    "path": {
      "default": null,
      "description": "The file to write. Default (or blank): no file, and the reply holds the DXF text. With\n`per_body`, one file per sheet body, `<path>-<body>.dxf`.",
      "type": [
        "string",
        "null"
      ]
    },
    "per_body": {
      "default": null,
      "description": "A file for every sheet body, or their DXF texts when there is no `path`. Not with `body`.\nDefault: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "profile": {
      "anyOf": [
        {
          "$ref": "#/$defs/DxfProfile"
        },
        {
          "type": "null"
        }
      ],
      "description": "A DXF profile: which layer, colour and linetype each role is written with, and the roles\nleft out. A profile file's path, or the profile itself as an object\n(`docs/formats/dxf-profiles.md`). Default: the standard layers. Not with `layers: single`."
    },
    "text": {
      "anyOf": [
        {
          "$ref": "#/$defs/DxfText"
        },
        {
          "type": "null"
        }
      ],
      "description": "cut: the letters text cut through the sheet are cut contours on layer TEXT. etch: single\ncontours on layer ETCH, and the sheet keeps its material there. Text machined to a depth\nis always on ETCH. Default: cut."
    },
    "units": {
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
  },
  "title": "ExportDxfParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sheet.export\_dxf\` returns: the file it wrote, the DXF text, or one of each per sheet body.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

This schema is composed with ` anyOf `. Each object variant is shown separately; the exact JSON Schema below remains authoritative.

### anyOf variant 1

The DXF went to \`path\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bends ` | ` integer ` | Yes | How many bend lines the drawing has, which its notes and bend layers describe. | minimum: ` 0 `; format: ` "uint" ` |
| ` path ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### anyOf variant 2

No \`path\`: the DXF text.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bends ` | ` integer ` | Yes | How many bend lines the drawing has. | minimum: ` 0 `; format: ` "uint" ` |
| ` dxf ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### anyOf variant 3

\`per\_body\`: one entry per sheet body, in the order the design lists them.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` files ` | ` array ` of ([` DxfFile `](#output-json-schema-type-dxffile)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |



### Referenced types

#### Output JSON Schema type DxfFile

` object `

One sheet's DXF in a \`per\_body\` reply: the file it wrote, or its text when there is no path.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bends ` | ` integer ` | Yes | How many bend lines this drawing has. | minimum: ` 0 `; format: ` "uint" ` |
| ` body ` | ` string ` | Yes | The sheet metal body this drawing is for. |  |
| ` dxf ` | ` string \| null ` | No | The DXF text. Left out when it went to a file. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` path ` | ` string \| null ` | No | The file this drawing went to. Left out when there is no \`path\`. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "DxfFile": {
      "description": "One sheet's DXF in a `per_body` reply: the file it wrote, or its text when there is no path.",
      "properties": {
        "bends": {
          "description": "How many bend lines this drawing has.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "body": {
          "description": "The sheet metal body this drawing is for.",
          "type": "string"
        },
        "dxf": {
          "description": "The DXF text. Left out when it went to a file.",
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "path": {
          "description": "The file this drawing went to. Left out when there is no `path`.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "body",
        "bends"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
    {
      "description": "The DXF went to `path`.",
      "properties": {
        "bends": {
          "description": "How many bend lines the drawing has, which its notes and bend layers describe.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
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
        "path": {
          "type": "string"
        }
      },
      "required": [
        "path",
        "bends"
      ],
      "type": "object"
    },
    {
      "description": "No `path`: the DXF text.",
      "properties": {
        "bends": {
          "description": "How many bend lines the drawing has.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "dxf": {
          "type": "string"
        },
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
        }
      },
      "required": [
        "dxf",
        "bends"
      ],
      "type": "object"
    },
    {
      "description": "`per_body`: one entry per sheet body, in the order the design lists them.",
      "properties": {
        "files": {
          "items": {
            "$ref": "#/$defs/DxfFile"
          },
          "type": "array"
        },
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
        }
      },
      "required": [
        "files"
      ],
      "type": "object"
    }
  ],
  "description": "What `sheet.export_dxf` returns: the file it wrote, the DXF text, or one of each per sheet body.",
  "title": "ExportDxfResult"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
body?, path?, units?: mm|inches (default mm: the drawing in millimetres, $INSUNITS 4; inches: every coordinate, radius and text height in inches, $INSUNITS 1, $MEASUREMENT 0, the bend notes' radii and the pocket layers' depths in inches too), curves?: exact|arcs (default exact: an ellipse as ELLIPSE, splines, text outlines and other Béziers as SPLINE; arcs: tangent arcs and lines within 0.001 mm, for machines that read only those), text?: cut|etch (default cut: letters that text cut through the sheet are cut contours on layer TEXT; etch: single contours on layer ETCH and the sheet keeps its material there; text machined to a depth is always on ETCH), bend_notes?: bool (default false: a note beside each bend line on layer BEND_NOTES, `B1 UP 90° R1`, its angle the included angle when the body's rule has angle_display: included, and beside each formed bead), note_height?: mm (default 3), hardware_notes?: bool (default false: the file is the sheet and its mounting holes, with no mention of the press-in hardware; true: a note beside each press-in hardware hole on layer HARDWARE, `M3 nut`, as high as note_height, with layers: roles), bend_lines?: bool (default true; false leaves BEND_UP and BEND_DOWN out, for a cutter that would cut them), markings?: bool (default true; false leaves the letter contours on TEXT/ETCH and the notes of bends and formed beads out, for a cutter that would etch them; hardware_notes has its own switch), layers?: roles|single (default roles, the layers below; single: every entity on layer 0), profile?: a DXF profile file's path, or the profile as an object (which layer, colour and linetype each role is written with, and the roles left out; docs/formats/dxf-profiles.md; default: the layers below; not with layers: single), per_body?: bool (a file for every sheet body, `<path>-<body>.dxf`, or their DXF texts without a path → files: [{body, path | dxf, bends}]; not with `body`) → DXF (AutoCAD 2000, in `units`): layers OUTLINE (the outer contour), CUT (what is cut out inside it), TEXT or ETCH (letters), BEND_UP and BEND_DOWN (dashed centre lines), BEND_NOTES, POCKET_<BOTTOM|TOP|INTERNAL>_Z<from>_TO_<to>_MM (one per side and depth, named in `_IN` with their inches in an inches drawing), PERFORATION, and FORM_UP and FORM_DOWN (a bead's dashed centreline and footprint, its note `BEAD UP D2 W10` on BEND_NOTES), and HARDWARE (only with hardware_notes: true and layers: roles); inner contours come before the outline
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "dxf",
  "id": "sheet.export_dxf",
  "label": "Export Flat Pattern as DXF",
  "panel": "",
  "params": "body?, path?, units?: mm|inches (default mm: the drawing in millimetres, $INSUNITS 4; inches: every coordinate, radius and text height in inches, $INSUNITS 1, $MEASUREMENT 0, the bend notes' radii and the pocket layers' depths in inches too), curves?: exact|arcs (default exact: an ellipse as ELLIPSE, splines, text outlines and other Béziers as SPLINE; arcs: tangent arcs and lines within 0.001 mm, for machines that read only those), text?: cut|etch (default cut: letters that text cut through the sheet are cut contours on layer TEXT; etch: single contours on layer ETCH and the sheet keeps its material there; text machined to a depth is always on ETCH), bend_notes?: bool (default false: a note beside each bend line on layer BEND_NOTES, `B1 UP 90° R1`, its angle the included angle when the body's rule has angle_display: included, and beside each formed bead), note_height?: mm (default 3), hardware_notes?: bool (default false: the file is the sheet and its mounting holes, with no mention of the press-in hardware; true: a note beside each press-in hardware hole on layer HARDWARE, `M3 nut`, as high as note_height, with layers: roles), bend_lines?: bool (default true; false leaves BEND_UP and BEND_DOWN out, for a cutter that would cut them), markings?: bool (default true; false leaves the letter contours on TEXT/ETCH and the notes of bends and formed beads out, for a cutter that would etch them; hardware_notes has its own switch), layers?: roles|single (default roles, the layers below; single: every entity on layer 0), profile?: a DXF profile file's path, or the profile as an object (which layer, colour and linetype each role is written with, and the roles left out; docs/formats/dxf-profiles.md; default: the layers below; not with layers: single), per_body?: bool (a file for every sheet body, `<path>-<body>.dxf`, or their DXF texts without a path → files: [{body, path | dxf, bends}]; not with `body`) → DXF (AutoCAD 2000, in `units`): layers OUTLINE (the outer contour), CUT (what is cut out inside it), TEXT or ETCH (letters), BEND_UP and BEND_DOWN (dashed centre lines), BEND_NOTES, POCKET_<BOTTOM|TOP|INTERNAL>_Z<from>_TO_<to>_MM (one per side and depth, named in `_IN` with their inches in an inches drawing), PERFORATION, and FORM_UP and FORM_DOWN (a bead's dashed centreline and footprint, its note `BEAD UP D2 W10` on BEND_NOTES), and HARDWARE (only with hardware_notes: true and layers: roles); inner contours come before the outline",
  "ribbon": [
    {
      "group": "Output",
      "in_menu": false,
      "label": "Export DXF",
      "tab": "Sheet Metal"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | metadata changed | input: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | metadata changed | unchanged |
| 0.48.1 | metadata changed | input: modified, output: modified |
| 0.45.0 | metadata changed | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
