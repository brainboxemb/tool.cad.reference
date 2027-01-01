{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.template.import",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.template.import.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.template.import.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.template.import.json)

## Input JSON Schema

Make a drawing template from another program's sheet format, saved as SVG.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` file ` | ` string ` | Yes | The SVG file to read, at most 4096 bytes long. |  |
| ` dry_run ` | ` boolean ` | No | Answer what the template would hold without writing it. | default: ` false ` |
| ` path ` | ` string \| null ` | No | The .scdwg template file to write (none with \`dry\_run\`). A .json name, as templates had, gets the .scdwg file beside it with the same name. | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Make a drawing template from another program's sheet format, saved as SVG.",
  "properties": {
    "dry_run": {
      "default": false,
      "description": "Answer what the template would hold without writing it.",
      "type": "boolean"
    },
    "file": {
      "description": "The SVG file to read, at most 4096 bytes long.",
      "type": "string"
    },
    "path": {
      "default": null,
      "description": "The .scdwg template file to write (none with `dry_run`). A .json name, as templates had,\ngets the .scdwg file beside it with the same name.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "file"
  ],
  "title": "ImportParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`drawing.template.import\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curves ` | ` integer ` | Yes | How many curves the sketch of its sheet format has. | minimum: ` 0 `; format: ` "uint" ` |
| ` dry_run ` | ` boolean ` | Yes |  |  |
| ` fields ` | ` array ` of ([` ImportedField `](#output-json-schema-type-importedfield)) | Yes | The texts the file marks as fields, and what each one reads. |  |
| ` sheet ` | [` ImportedSheet `](#output-json-schema-type-importedsheet) | Yes | The paper the template's sheet takes. |  |
| ` texts ` | ` integer ` | Yes | How many notes its sheet format has, its fields among them. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |
| ` path ` | ` string \| null ` | No | The file written; none for a dry run. |  |
| ` renamed_from ` | ` string \| null ` | No | The .json path asked for, when the .scdwg file went beside it instead. |  |
| ` skipped ` | ` array ` of ([` SkippedCount `](#output-json-schema-type-skippedcount)) | No | What the file holds that the template leaves out, by kind and count. |  |


### Structure: ` fields `

- ` Array item ` — [` ImportedField `](#output-json-schema-type-importedfield)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` skipped `

- ` Array item ` — [` SkippedCount `](#output-json-schema-type-skippedcount)

### Referenced types

#### Output JSON Schema type ImportedField

` object `

A text the file marks as a field.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes |  |  |
| ` text ` | ` string ` | Yes | The text the file shows for it. |  |
| ` cell ` | ` string \| null ` | No | The built-in title block cell it reads the same as; none when it reads a property or keeps its text. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` property ` | ` string \| null ` | No | The drawing property it reads, which starts as \`text\`; none when it reads as a cell does or keeps its text. |  |


#### Output JSON Schema type ImportedSheet

` object `

The paper an imported sheet takes.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` orientation ` | ` string ` | Yes | \`landscape\` or \`portrait\`. |  |
| ` size_mm ` | ` array ` of (` number `) | Yes | Its width and height as it lies, in millimetres. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` standard ` | ` string \| null ` | No | The standard size it matches within 2 mm, such as \`a3\`; none for a size of its own. |  |


#### Output JSON Schema type SkippedCount

` object `

A kind of thing and how many there were.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` count ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` kind ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ImportedField": {
      "description": "A text the file marks as a field.",
      "properties": {
        "cell": {
          "description": "The built-in title block cell it reads the same as; none when it reads a property or keeps its text.",
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "type": "string"
        },
        "property": {
          "description": "The drawing property it reads, which starts as `text`; none when it reads as a cell does\nor keeps its text.",
          "type": [
            "string",
            "null"
          ]
        },
        "text": {
          "description": "The text the file shows for it.",
          "type": "string"
        }
      },
      "required": [
        "name",
        "text"
      ],
      "type": "object"
    },
    "ImportedSheet": {
      "description": "The paper an imported sheet takes.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "orientation": {
          "description": "`landscape` or `portrait`.",
          "type": "string"
        },
        "size_mm": {
          "description": "Its width and height as it lies, in millimetres.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "standard": {
          "description": "The standard size it matches within 2 mm, such as `a3`; none for a size of its own.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "size_mm",
        "orientation"
      ],
      "type": "object"
    },
    "SkippedCount": {
      "description": "A kind of thing and how many there were.",
      "properties": {
        "count": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "kind": {
          "type": "string"
        }
      },
      "required": [
        "kind",
        "count"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `drawing.template.import` returns.",
  "properties": {
    "curves": {
      "description": "How many curves the sketch of its sheet format has.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "dry_run": {
      "type": "boolean"
    },
    "fields": {
      "description": "The texts the file marks as fields, and what each one reads.",
      "items": {
        "$ref": "#/$defs/ImportedField"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "path": {
      "description": "The file written; none for a dry run.",
      "type": [
        "string",
        "null"
      ]
    },
    "renamed_from": {
      "description": "The .json path asked for, when the .scdwg file went beside it instead.",
      "type": [
        "string",
        "null"
      ]
    },
    "sheet": {
      "$ref": "#/$defs/ImportedSheet",
      "description": "The paper the template's sheet takes."
    },
    "skipped": {
      "description": "What the file holds that the template leaves out, by kind and count.",
      "items": {
        "$ref": "#/$defs/SkippedCount"
      },
      "type": "array"
    },
    "texts": {
      "description": "How many notes its sheet format has, its fields among them.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "sheet",
    "curves",
    "texts",
    "fields",
    "dry_run"
  ],
  "title": "ImportResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
file: an .svg file, another program's sheet format; path?: the .scdwg template to write (needed unless dry_run; a .json name gets the .scdwg file beside it, with the same name); dry_run?: true to answer without writing → {path?, renamed_from?, sheet: {size_mm, standard?, orientation}, curves, texts, fields: [{name, text, cell? | property?}], skipped?: [{kind, count}], dry_run}. The file's page becomes the template's one sheet (a standard size when within 2 mm, else its own), with no SolidCraft border or title block: its line work is one sheet sketch with everything fixed, and each text a sheet note, both the sheet's format: read-only, and replaced by drawing.template.apply. A text marked as a field (data-field, or freecad:editable) fills in where it stands: named as a built-in title block cell (title, scale, drawing_number, …) it reads what the cell does, named project, description or license that drawing property (drawing.properties.set changes it), and any other keeps its text, listed with neither cell nor property. Turned text is skipped. drawing.create and drawing.template.apply take the file written. Changes nothing in the design.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "open",
  "id": "drawing.template.import",
  "label": "Import Drawing Template",
  "panel": "",
  "params": "file: an .svg file, another program's sheet format; path?: the .scdwg template to write (needed unless dry_run; a .json name gets the .scdwg file beside it, with the same name); dry_run?: true to answer without writing → {path?, renamed_from?, sheet: {size_mm, standard?, orientation}, curves, texts, fields: [{name, text, cell? | property?}], skipped?: [{kind, count}], dry_run}. The file's page becomes the template's one sheet (a standard size when within 2 mm, else its own), with no SolidCraft border or title block: its line work is one sheet sketch with everything fixed, and each text a sheet note, both the sheet's format: read-only, and replaced by drawing.template.apply. A text marked as a field (data-field, or freecad:editable) fills in where it stands: named as a built-in title block cell (title, scale, drawing_number, …) it reads what the cell does, named project, description or license that drawing property (drawing.properties.set changes it), and any other keeps its text, listed with neither cell nor property. Turned text is skipped. drawing.create and drawing.template.apply take the file written. Changes nothing in the design.",
  "ribbon": [],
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
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
