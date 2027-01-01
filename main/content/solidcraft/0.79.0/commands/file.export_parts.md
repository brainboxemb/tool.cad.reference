{
  "referenceBackend": "solidcraft",
  "referenceCategory": "file",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "file.export_parts",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/file.export_parts.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/file.export_parts.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/file.export_parts.json)

## Input JSON Schema

One STEP file for each part the bill of materials counts, in the part's own coordinates.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` folder ` | ` string ` | Yes | Where the files go; made when it is missing. |  |
| ` components ` | ` array \| null ` | No | Only these components, by id or name (default: every part). |  |
| ` dry_run ` | ` boolean \| null ` | No | Write nothing and list what would be written (default false). | default: ` null ` |
| ` name ` | ` string \| null ` | No | The file name without extension (default \`\{part\_number\}\_rev\{revision\}\`): \`\{component\}\`, \`\{design\}\` and the part properties in braces stand for their values. | default: ` null ` |
| ` overwrite ` | ` boolean \| null ` | No | Replace files that are already there (default false: refused, nothing written). | default: ` null ` |


### Structure: ` components `

- ` Array item ` — [` ComponentRef `](#input-json-schema-type-componentref)

### Referenced types

#### Input JSON Schema type ComponentRef

` number \| string `

A component's id (a number) or its name.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "ComponentRef": {
      "description": "A component's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "One STEP file for each part the bill of materials counts, in the part's own coordinates.",
  "properties": {
    "components": {
      "description": "Only these components, by id or name (default: every part).",
      "items": {
        "$ref": "#/$defs/ComponentRef"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "dry_run": {
      "default": null,
      "description": "Write nothing and list what would be written (default false).",
      "type": [
        "boolean",
        "null"
      ]
    },
    "folder": {
      "description": "Where the files go; made when it is missing.",
      "type": "string"
    },
    "name": {
      "default": null,
      "description": "The file name without extension (default `{part_number}_rev{revision}`): `{component}`, `{design}`\nand the part properties in braces stand for their values.",
      "type": [
        "string",
        "null"
      ]
    },
    "overwrite": {
      "default": null,
      "description": "Replace files that are already there (default false: refused, nothing written).",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "required": [
    "folder"
  ],
  "title": "ExportPartsParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`file.export\_parts\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dry_run ` | ` boolean ` | Yes | Nothing was written. |  |
| ` files ` | ` array ` of ([` PartFile `](#output-json-schema-type-partfile)) | Yes |  |  |
| ` folder ` | ` string ` | Yes |  |  |
| ` skipped ` | ` array ` of ([` SkippedPart `](#output-json-schema-type-skippedpart)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` problems ` | ` array ` of (` string `) | No | In a dry run: why the export would be refused. |  |
| ` warnings ` | ` array ` of (` string `) | No | What a file leaves out or changes, each after its component's name. |  |


### Structure: ` files `

- ` Array item ` — [` PartFile `](#output-json-schema-type-partfile)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` problems `

- ` Array item ` — ` string `

### Structure: ` skipped `

- ` Array item ` — [` SkippedPart `](#output-json-schema-type-skippedpart)

### Structure: ` warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type PartFile

` object `

A part and its file.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes | The component, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` path ` | ` string ` | Yes |  |  |
| ` quantity ` | ` integer ` | Yes | How many the bill of materials counts. | minimum: ` 0 `; format: ` "uint64" ` |
| ` bytes ` | ` integer \| null ` | No | The size of the file written; none in a dry run. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` part_number ` | ` string ` | No |  |  |
| ` revision ` | ` string ` | No |  |  |


#### Output JSON Schema type SkippedPart

` object `

A component without a file, and why.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes | The component, by id (0: the design itself). | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` reason ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "PartFile": {
      "description": "A part and its file.",
      "properties": {
        "bytes": {
          "description": "The size of the file written; none in a dry run.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "component": {
          "description": "The component, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "type": "string"
        },
        "part_number": {
          "type": "string"
        },
        "path": {
          "type": "string"
        },
        "quantity": {
          "description": "How many the bill of materials counts.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "revision": {
          "type": "string"
        }
      },
      "required": [
        "component",
        "name",
        "quantity",
        "path"
      ],
      "type": "object"
    },
    "SkippedPart": {
      "description": "A component without a file, and why.",
      "properties": {
        "component": {
          "description": "The component, by id (0: the design itself).",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "type": "string"
        },
        "reason": {
          "type": "string"
        }
      },
      "required": [
        "component",
        "name",
        "reason"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `file.export_parts` returns.",
  "properties": {
    "dry_run": {
      "description": "Nothing was written.",
      "type": "boolean"
    },
    "files": {
      "items": {
        "$ref": "#/$defs/PartFile"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "folder": {
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "problems": {
      "description": "In a dry run: why the export would be refused.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "skipped": {
      "items": {
        "$ref": "#/$defs/SkippedPart"
      },
      "type": "array"
    },
    "warnings": {
      "description": "What a file leaves out or changes, each after its component's name.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "folder",
    "dry_run",
    "files",
    "skipped"
  ],
  "title": "ExportPartsResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
folder: where the files go (made when missing); name?: the file name without extension (default "{part_number}_rev{revision}"; {component}, {design} and the part properties in braces stand for their values); components?: [ids or names] (default: every part); overwrite?: bool (default false: refused when a file is already there); dry_run?: bool (default false; true writes nothing and gives the same list) → one STEP file for each part the bill of materials counts as normal or inseparable, once however often it is placed, in the part's own coordinates and with its part number and revision. A normal part's file has its own bodies (the parts placed in it have files of their own), an inseparable one's everything placed inside it. Nothing is written when a part has no value for a property its file name uses, or when two parts get one file name (overwrite doesn't change that): the error names them, and a dry run lists them as problems. Never opens a dialog and leaves the design as it is. → folder, dry_run, files: [{component, name, part_number?, revision?, quantity, path, bytes?}], skipped: [{component, name, reason}] (purchased and reference parts, components without bodies or with mesh bodies only, and the design's own bodies), problems?, warnings?
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "export",
  "id": "file.export_parts",
  "label": "Export Each Part as STEP",
  "panel": "",
  "params": "folder: where the files go (made when missing); name?: the file name without extension (default \"{part_number}_rev{revision}\"; {component}, {design} and the part properties in braces stand for their values); components?: [ids or names] (default: every part); overwrite?: bool (default false: refused when a file is already there); dry_run?: bool (default false; true writes nothing and gives the same list) → one STEP file for each part the bill of materials counts as normal or inseparable, once however often it is placed, in the part's own coordinates and with its part number and revision. A normal part's file has its own bodies (the parts placed in it have files of their own), an inseparable one's everything placed inside it. Nothing is written when a part has no value for a property its file name uses, or when two parts get one file name (overwrite doesn't change that): the error names them, and a dry run lists them as problems. Never opens a dialog and leaves the design as it is. → folder, dry_run, files: [{component, name, part_number?, revision?, quantity, path, bytes?}], skipped: [{component, name, reason}] (purchased and reference parts, components without bodies or with mesh bodies only, and the design's own bodies), problems?, warnings?",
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
| 0.79.0 (current) | added | not compared |

Metadata changes are not a compatibility guarantee.
