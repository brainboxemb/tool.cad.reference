{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "sheet.export_dxf — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-sheet.export_dxf.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/sheet.export_dxf.md)

[Current command](../commands/sheet.export_dxf.md)

## Input: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/DxfProfile ` | See value pair 1 | See value pair 1 |
| ` /properties/profile ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /$defs/DxfProfile `

**0.45.0**

Not present.

**0.48.1**

```json
{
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
}
```

#### Value pair 2: ` /properties/profile `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/DxfProfile"
    },
    {
      "type": "null"
    }
  ],
  "description": "A DXF profile: which layer, colour and linetype each role is written with, and the roles\nleft out. A profile file's path, or the profile itself as an object\n(`docs/formats/dxf-profiles.md`). Default: the standard layers. Not with `layers: single`."
}
```

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/DxfFile/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /anyOf ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /anyOf `

**0.45.0**

```json
[
  {
    "description": "The DXF went to `path`.",
    "properties": {
      "bends": {
        "description": "How many bend lines the drawing has, which its notes and bend layers describe.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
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
]
```

**0.48.1**

```json
[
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
]
```

Native metadata comparison only; runtime compatibility is not verified.
