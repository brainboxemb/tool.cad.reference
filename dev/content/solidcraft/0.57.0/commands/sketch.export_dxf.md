{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "sketch.export_dxf",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/sketch.export_dxf.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/sketch.export_dxf.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/sketch.export_dxf.json)

## Input JSON Schema

Save a sketch's curves as an ASCII DXF: to the file \`path\`, or, without it, as text in the reply. Construction curves are left out; splines and other curves are written as line segments.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` join ` | ` boolean \| null ` | No | \`true\` writes closed loops as LWPOLYLINE with arc bulges. Default: false (LINE and ARC). | default: ` null ` |
| ` layer ` | ` string \| null ` | No | The layer of the profiles (blank: the default). Default: \`0\`. | default: ` null ` |
| ` layers ` | ` string \| null ` | No | \`single\` (any case, the default): everything on \`layer\`; \`roles\`: outer loops on \`OUTLINE\` and holes on \`CUT\`. | default: ` null ` |
| ` path ` | ` string \| null ` | No | The file to write. Default (also when blank): none, and the DXF text is returned. | default: ` null ` |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) \| ` null ` | No | The sketch: its feature id or its name. Default: the one being edited. |  |
| ` units ` | ` string \| null ` | No | The drawing's units (any case): \`design\` (the design's length unit), \`mm\`, \`in\` or \`inch\`, \`cm\`, \`m\` or \`ft\`. Default: mm. | default: ` null ` |


### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchTarget `](#input-json-schema-type-sketchtarget)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type SketchTarget

` integer ` \| ` string `

The sketch: its feature id or its name (default: the one being edited).

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `
- ` anyOf 2 ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "SketchTarget": {
      "anyOf": [
        {
          "minimum": 0,
          "type": "integer"
        },
        {
          "type": "string"
        }
      ],
      "description": "The sketch: its feature id or its name (default: the one being edited)."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Save a sketch's curves as an ASCII DXF: to the file `path`, or, without it, as text in the\nreply. Construction curves are left out; splines and other curves are written as line\nsegments.",
  "properties": {
    "join": {
      "default": null,
      "description": "`true` writes closed loops as LWPOLYLINE with arc bulges. Default: false (LINE and ARC).",
      "type": [
        "boolean",
        "null"
      ]
    },
    "layer": {
      "default": null,
      "description": "The layer of the profiles (blank: the default). Default: `0`.",
      "type": [
        "string",
        "null"
      ]
    },
    "layers": {
      "default": null,
      "description": "`single` (any case, the default): everything on `layer`; `roles`: outer loops on\n`OUTLINE` and holes on `CUT`.",
      "type": [
        "string",
        "null"
      ]
    },
    "path": {
      "default": null,
      "description": "The file to write. Default (also when blank): none, and the DXF text is returned.",
      "type": [
        "string",
        "null"
      ]
    },
    "sketch": {
      "anyOf": [
        {
          "$ref": "#/$defs/SketchTarget"
        },
        {
          "type": "null"
        }
      ],
      "description": "The sketch: its feature id or its name. Default: the one being edited."
    },
    "units": {
      "default": null,
      "description": "The drawing's units (any case): `design` (the design's length unit), `mm`, `in` or\n`inch`, `cm`, `m` or `ft`. Default: mm.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "title": "ExportDxfParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.export\_dxf\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
    {
      "description": "With a `path`: the file was written.",
      "properties": {
        "entities": {
          "description": "How many entities it holds.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "path": {
          "description": "The file written, as given.",
          "type": "string"
        }
      },
      "required": [
        "path",
        "entities"
      ],
      "type": "object"
    },
    {
      "description": "Without one: the DXF as text.",
      "properties": {
        "dxf": {
          "description": "The DXF file's text.",
          "type": "string"
        },
        "entities": {
          "description": "How many entities it holds.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "dxf",
        "entities"
      ],
      "type": "object"
    }
  ],
  "description": "What `sketch.export_dxf` returns.",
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
    }
  },
  "title": "ExportDxfResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
sketch?: id|name (default active); path?: file to write (else the DXF text is returned); units?: "design" | "in" | "inch" | "mm" | "cm" | "m" | "ft" (default mm); layer?: profile layer name (default "0"); layers?: "single" | "roles" (default "single": all on `layer`; "roles": outer on "OUTLINE", holes on "CUT"); join?: bool (default false: R12 LINE/ARC; true: closed loops as LWPOLYLINE with arc bulges)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "sketch_dxf",
  "id": "sketch.export_dxf",
  "label": "Save As DXF",
  "panel": "",
  "params": "sketch?: id|name (default active); path?: file to write (else the DXF text is returned); units?: \"design\" | \"in\" | \"inch\" | \"mm\" | \"cm\" | \"m\" | \"ft\" (default mm); layer?: profile layer name (default \"0\"); layers?: \"single\" | \"roles\" (default \"single\": all on `layer`; \"roles\": outer on \"OUTLINE\", holes on \"CUT\"); join?: bool (default false: R12 LINE/ARC; true: closed loops as LWPOLYLINE with arc bulges)",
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
| [0.61.0](../../0.61.0/commands/sketch.export_dxf.md) | metadata changed | input: modified, output: modified |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/sketch.export_dxf.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/sketch.export_dxf.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/sketch.export_dxf.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/sketch.export_dxf.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/sketch.export_dxf.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/sketch.export_dxf.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/sketch.export_dxf.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/sketch.export_dxf.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/sketch.export_dxf.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/sketch.export_dxf.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
