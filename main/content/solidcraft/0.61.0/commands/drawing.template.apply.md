{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "drawing.template.apply",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/drawing.template.apply.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/drawing.template.apply.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/drawing.template.apply.json)

## Input JSON Schema

Give each sheet of the drawing open the paper, drawing border and title block of a template's sheet, moving nothing.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` template ` | ` string ` | Yes | A built-in's name, as \`drawing.template.list\` lists it, or a .scdwgt template file (\`drawing.template.save\`; a .scdwg drawing file or a .json template file is read too). Its sheet in each sheet's place is applied, its last for the sheets past its own. |  |
| ` dry_run ` | ` boolean ` | No | True to answer what would change without changing anything. Default: false. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Give each sheet of the drawing open the paper, drawing border and title block of a template's\nsheet, moving nothing.",
  "properties": {
    "dry_run": {
      "description": "True to answer what would change without changing anything. Default: false.",
      "type": "boolean"
    },
    "template": {
      "description": "A built-in's name, as `drawing.template.list` lists it, or a .scdwgt template file\n(`drawing.template.save`; a .scdwg drawing file or a .json template file is read too). Its sheet in each sheet's place is applied, its last for the\nsheets past its own.",
      "type": "string"
    }
  },
  "required": [
    "template"
  ],
  "title": "TemplateApplyParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`drawing.template.apply\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` changed ` | ` array ` of ([` SheetTemplateChange `](#output-json-schema-type-sheettemplatechange)) | Yes | Each sheet that changes, in order. |  |
| ` dry_run ` | ` boolean ` | Yes | Whether the call only answered, changing nothing. |  |
| ` outside ` | ` array ` of ([` OutsideResult `](#output-json-schema-type-outsideresult)) | Yes | The views on a restyled sheet that fall outside its drawing space or over its title block. None is moved. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` changed `

- ` Array item ` — [` SheetTemplateChange `](#output-json-schema-type-sheettemplatechange)

### Structure: ` outside `

- ` Array item ` — [` OutsideResult `](#output-json-schema-type-outsideresult)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type BoxResult

` object `

A box on the sheet, in paper millimetres.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` max ` | ` array ` of (` number `) | Yes |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` min ` | ` array ` of (` number `) | Yes |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type OutsideResult

` object `

A view whose boundary leaves its sheet's drawing space, and where it sits.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` boundary_mm ` | [` BoxResult `](#output-json-schema-type-boxresult) | Yes |  |  |
| ` view ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` unmeasured ` | ` string \| null ` | No | With nothing to measure, why its boundary is the placeholder's, as \`extents.provenance\` names it in \`drawing.view.inspect\`. |  |


#### Output JSON Schema type SheetTemplateChange

` object `

A sheet a template changes, and what of it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` border ` | ` boolean ` | Yes | It takes the template sheet's drawing border. |  |
| ` lost ` | ` array ` of (` string `) | Yes | The cells whose typed text is dropped: the new block has no text cell of their name. |  |
| ` paper ` | ` boolean ` | Yes | It takes the template sheet's paper. |  |
| ` sheet ` | ` string ` | Yes |  |  |
| ` title_block ` | ` boolean ` | Yes | It takes the template sheet's title block. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` format ` | ` boolean ` | No | It takes the sketches and notes of the template sheet's format, in place of its own. Not given when it doesn't. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "BoxResult": {
      "description": "A box on the sheet, in paper millimetres.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "max": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "min": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        }
      },
      "required": [
        "min",
        "max"
      ],
      "type": "object"
    },
    "OutsideResult": {
      "description": "A view whose boundary leaves its sheet's drawing space, and where it sits.",
      "properties": {
        "boundary_mm": {
          "$ref": "#/$defs/BoxResult"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "unmeasured": {
          "description": "With nothing to measure, why its boundary is the placeholder's, as `extents.provenance`\nnames it in `drawing.view.inspect`.",
          "type": [
            "string",
            "null"
          ]
        },
        "view": {
          "type": "string"
        }
      },
      "required": [
        "view",
        "boundary_mm"
      ],
      "type": "object"
    },
    "SheetTemplateChange": {
      "description": "A sheet a template changes, and what of it.",
      "properties": {
        "border": {
          "description": "It takes the template sheet's drawing border.",
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "format": {
          "description": "It takes the sketches and notes of the template sheet's format, in place of its own. Not given when it doesn't.",
          "type": "boolean"
        },
        "lost": {
          "description": "The cells whose typed text is dropped: the new block has no text cell of their name.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "paper": {
          "description": "It takes the template sheet's paper.",
          "type": "boolean"
        },
        "sheet": {
          "type": "string"
        },
        "title_block": {
          "description": "It takes the template sheet's title block.",
          "type": "boolean"
        }
      },
      "required": [
        "sheet",
        "paper",
        "border",
        "title_block",
        "lost"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `drawing.template.apply` returns.",
  "properties": {
    "changed": {
      "description": "Each sheet that changes, in order.",
      "items": {
        "$ref": "#/$defs/SheetTemplateChange"
      },
      "type": "array"
    },
    "dry_run": {
      "description": "Whether the call only answered, changing nothing.",
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "outside": {
      "description": "The views on a restyled sheet that fall outside its drawing space or over its title block.\nNone is moved.",
      "items": {
        "$ref": "#/$defs/OutsideResult"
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
    "changed",
    "outside",
    "dry_run"
  ],
  "title": "TemplateApplyResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
template: a built-in's name (drawing.template.list) or a .scdwgt template file (drawing.template.save; a .scdwg drawing file or a .json template file is read too); dry_run?: true to answer without changing anything. Each sheet takes the paper, drawing border and title block of the template's sheet in its place (its last for sheets past its own); text typed over a cell stays while the new block has a text cell of that name. The sketches and notes of its sheet format (drawing.template.import) give way to the template's; others stay. Nothing moves → changed: [{sheet, paper, border, title_block, format?, lost: [cells whose typed text is dropped]}] for each sheet that changes, outside: the views on a restyled sheet that fall outside its drawing space or over its title block (as drawing.sheet.set lists them), dry_run. One undo step, none when nothing changes.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "settings",
  "id": "drawing.template.apply",
  "label": "Apply Drawing Template",
  "panel": "",
  "params": "template: a built-in's name (drawing.template.list) or a .scdwgt template file (drawing.template.save; a .scdwg drawing file or a .json template file is read too); dry_run?: true to answer without changing anything. Each sheet takes the paper, drawing border and title block of the template's sheet in its place (its last for sheets past its own); text typed over a cell stays while the new block has a text cell of that name. The sketches and notes of its sheet format (drawing.template.import) give way to the template's; others stay. Nothing moves → changed: [{sheet, paper, border, title_block, format?, lost: [cells whose typed text is dropped]}] for each sheet that changes, outside: the views on a restyled sheet that fall outside its drawing space or over its title block (as drawing.sheet.set lists them), dry_run. One undo step, none when nothing changes.",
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
| 0.61.0 (current) | metadata changed | output: modified |
| [0.57.0](../../0.57.0/commands/drawing.template.apply.md) | metadata changed | input: modified |
| [0.56.0](../../0.56.0/commands/drawing.template.apply.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/drawing.template.apply.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/drawing.template.apply.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/drawing.template.apply.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/drawing.template.apply.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/drawing.template.apply.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/drawing.template.apply.md) | metadata changed | input: modified, output: modified |
| [0.45.0](../../0.45.0/commands/drawing.template.apply.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
