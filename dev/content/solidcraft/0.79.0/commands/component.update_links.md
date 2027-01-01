{
  "referenceBackend": "solidcraft",
  "referenceCategory": "component",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "component.update_links",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/component.update_links.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/component.update_links.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/component.update_links.json)

## Input JSON Schema

Read the linked designs and STEP files again and replace the bodies of the components whose file changed, as one undo step. Without \`component\` or \`components\`, every linked component is read. A component that is not linked is refused.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` allow_failing_features ` | ` boolean \| null ` | No | Allow linked designs that currently have failing features to update using their surviving solid bodies instead of refusing them, reporting those failing features in \`warnings\`. Default \`false\`. |  |
| ` component ` | [` ComponentRef `](#input-json-schema-type-componentref) | No | One linked component, by id or name. Not with \`components\`. |  |
| ` components ` | [` ComponentList `](#input-json-schema-type-componentlist) | No | Linked components, by id or name. Not with \`component\`. With a list, or with neither key, an update goes on past a design or STEP file it cannot read: that component keeps its bodies, is named in \`failed\` and gets a warning. |  |
| ` keep_units ` | ` boolean \| null ` | No | A STEP part saved by a version that read an inch as 1 mm where the file writes it as a complex instance (up to 0.73.0) keeps the size it was saved with, also where its file changed. Default \`false\`: it gets its real size, with a warning. |  |
| ` linked_bodies ` | ` string ` | No | For a linked design that was itself saved without the bodies of its linked designs: which of those files are read for them. \`all\` (the default): every file the caller may read. \`folder\`: only files in this design's folder or the linked design's own; a linked design reaching further is not read, and is named in \`failed\` or refused. | enum: ` ["all", "folder"] ` |


### Referenced types

#### Input JSON Schema type ComponentList

` array ` of ([` ComponentRef `](#input-json-schema-type-componentref))

Components, each by id or name. minItems: ` 1 `; maxItems: ` 10000 `

- ` Array item ` — [` ComponentRef `](#input-json-schema-type-componentref)

#### Input JSON Schema type ComponentRef

` number \| string `

A component's id (a number) or its name.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "ComponentList": {
      "description": "Components, each by id or name.",
      "items": {
        "$ref": "#/$defs/ComponentRef"
      },
      "maxItems": 10000,
      "minItems": 1,
      "type": "array"
    },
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
  "description": "Read the linked designs and STEP files again and replace the bodies of the components whose file changed,\nas one undo step. Without `component` or `components`, every linked component is read. A\ncomponent that is not linked is refused.",
  "not": {
    "required": [
      "component",
      "components"
    ]
  },
  "properties": {
    "allow_failing_features": {
      "description": "Allow linked designs that currently have failing features to update using their surviving\nsolid bodies instead of refusing them, reporting those failing features in `warnings`.\nDefault `false`.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "component": {
      "$ref": "#/$defs/ComponentRef",
      "description": "One linked component, by id or name. Not with `components`."
    },
    "components": {
      "$ref": "#/$defs/ComponentList",
      "description": "Linked components, by id or name. Not with `component`. With a list, or with neither key,\nan update goes on past a design or STEP file it cannot read: that component keeps its bodies, is named in `failed` and\ngets a warning."
    },
    "keep_units": {
      "description": "A STEP part saved by a version that read an inch as 1 mm where the file writes it as a\ncomplex instance (up to 0.73.0) keeps the size it was saved with, also where its file\nchanged. Default `false`: it gets its real size, with a warning.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "linked_bodies": {
      "description": "For a linked design that was itself saved without the bodies of its linked designs: which\nof those files are read for them. `all` (the default): every file the caller may read.\n`folder`: only files in this design's folder or the linked design's own; a linked design\nreaching further is not read, and is named in `failed` or refused.",
      "enum": [
        "all",
        "folder"
      ],
      "type": "string"
    }
  },
  "title": "UpdateLinksParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`component.update\_links\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` failed ` | ` array ` of ([` LinkFailure `](#output-json-schema-type-linkfailure)) | Yes | With a \`components\` list: the designs that could not be read. |  |
| ` unchanged ` | ` array ` of (` string `) | Yes | The components read whose bodies did not change, by name. |  |
| ` updated ` | ` array ` of (` string `) | Yes | The components whose bodies changed, by name. |  |
| ` warnings ` | ` array ` of (` string `) | Yes | What the update noticed, also joints whose faces are gone or that no longer solve. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` failed `

- ` Array item ` — [` LinkFailure `](#output-json-schema-type-linkfailure)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` unchanged `

- ` Array item ` — ` string `

### Structure: ` updated `

- ` Array item ` — ` string `

### Structure: ` warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type LinkFailure

` object `

A linked design \`component.update\_links\` could not read: its component keeps its bodies.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes | The component, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` error ` | ` string ` | Yes | Why the design could not be read. |  |
| ` name ` | ` string ` | Yes |  |  |
| ` cycle ` | ` array \| null ` | No | If the update would form a cycle, the source paths in order, ending at the repeated file. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "LinkFailure": {
      "description": "A linked design `component.update_links` could not read: its component keeps its bodies.",
      "properties": {
        "component": {
          "description": "The component, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "cycle": {
          "description": "If the update would form a cycle, the source paths in order, ending at the repeated file.",
          "items": {
            "type": "string"
          },
          "type": [
            "array",
            "null"
          ]
        },
        "error": {
          "description": "Why the design could not be read.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "type": "string"
        }
      },
      "required": [
        "component",
        "name",
        "error"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `component.update_links` returns.",
  "properties": {
    "failed": {
      "description": "With a `components` list: the designs that could not be read.",
      "items": {
        "$ref": "#/$defs/LinkFailure"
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
    },
    "unchanged": {
      "description": "The components read whose bodies did not change, by name.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "updated": {
      "description": "The components whose bodies changed, by name.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "warnings": {
      "description": "What the update noticed, also joints whose faces are gone or that no longer solve.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "updated",
    "unchanged",
    "warnings",
    "failed"
  ],
  "title": "UpdateLinksResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
component?: id or name (default: every linked component); components?: a list of ids or names, which goes on past a design it cannot read (that one keeps its bodies, is named in failed and gets a warning); linked_bodies?: all|folder (a linked design that was itself saved without the bodies of its linked designs: which of those files are read for them; default all; folder: only files in this design's folder or the linked design's own, and a linked design reaching further is not read); keep_units?: bool (default false: a STEP part saved by a version that read an inch as 1 mm gets its real size; true: it keeps the size it was saved with, also where its file changed); allow_failing_features?: bool (default false: refuses a linked design with a failing feature; true: updates from surviving solid bodies and records failing features in warnings) — reads the linked design or STEP files again and replaces their bodies where they changed, and their part properties (part number, revision…) where the design changed them and this design did not, as one undo step; → updated, unchanged, failed ([{component, name, error}]), warnings (also features that newly fail and joints whose faces are gone or that no longer solve); a file an importer plugin read is read again by that plugin when its bytes changed, not when they did not, and not at all, with no plugin run, while it is outside the design's folder and its folder is not allowed (Preferences, General); a plugin that is gone, turned off or not the one named keeps the bodies and is named in failed; a KiCad board opened from a .kicad_pcb is read again by SolidCraft with the options it was opened with, replacing the component's bodies, under the same folder rule
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "update",
  "id": "component.update_links",
  "label": "Update Links",
  "panel": "",
  "params": "component?: id or name (default: every linked component); components?: a list of ids or names, which goes on past a design it cannot read (that one keeps its bodies, is named in failed and gets a warning); linked_bodies?: all|folder (a linked design that was itself saved without the bodies of its linked designs: which of those files are read for them; default all; folder: only files in this design's folder or the linked design's own, and a linked design reaching further is not read); keep_units?: bool (default false: a STEP part saved by a version that read an inch as 1 mm gets its real size; true: it keeps the size it was saved with, also where its file changed); allow_failing_features?: bool (default false: refuses a linked design with a failing feature; true: updates from surviving solid bodies and records failing features in warnings) — reads the linked design or STEP files again and replaces their bodies where they changed, and their part properties (part number, revision…) where the design changed them and this design did not, as one undo step; → updated, unchanged, failed ([{component, name, error}]), warnings (also features that newly fail and joints whose faces are gone or that no longer solve); a file an importer plugin read is read again by that plugin when its bytes changed, not when they did not, and not at all, with no plugin run, while it is outside the design's folder and its folder is not allowed (Preferences, General); a plugin that is gone, turned off or not the one named keeps the bodies and is named in failed; a KiCad board opened from a .kicad_pcb is read again by SolidCraft with the options it was opened with, replacing the component's bodies, under the same folder rule",
  "ribbon": [
    {
      "group": "Links",
      "in_menu": false,
      "label": "Update Links",
      "tab": "Insert"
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
| 0.79.0 (current) | metadata changed | input: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | output: modified |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | metadata changed | unchanged |
| 0.50.0 | metadata changed | unchanged |
| 0.49.0 | metadata changed | input: modified |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | metadata changed | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
