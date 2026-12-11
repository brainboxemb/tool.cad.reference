{
  "referenceBackend": "solidcraft",
  "referenceCategory": "component",
  "referenceKind": "command",
  "referenceVersion": "0.48.1",
  "title": "component.update_links",
  "type": "reference",
  "url": "/solidcraft/0.48.1/commands/component.update_links.html"
}

[Registry JSON](../../../../solidcraft/0.48.1/commands/component.update_links.json) · [Exact engine.describe JSON](../../../../solidcraft/0.48.1/describe/component.update_links.json)

## Input JSON Schema

Read the linked designs again and replace the bodies of the components whose file changed, as one undo step. Without \`component\` or \`components\`, every linked component is read. A component that is not linked is refused.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | [` ComponentRef `](#input-json-schema-type-componentref) | No | One linked component, by id or name. Not with \`components\`. |  |
| ` components ` | [` ComponentList `](#input-json-schema-type-componentlist) | No | Linked components, by id or name. Not with \`component\`. With a list, an update goes on past a design it cannot read: that component keeps its bodies, is named in \`failed\` and gets a warning. |  |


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
  "description": "Read the linked designs again and replace the bodies of the components whose file changed,\nas one undo step. Without `component` or `components`, every linked component is read. A\ncomponent that is not linked is refused.",
  "not": {
    "required": [
      "component",
      "components"
    ]
  },
  "properties": {
    "component": {
      "$ref": "#/$defs/ComponentRef",
      "description": "One linked component, by id or name. Not with `components`."
    },
    "components": {
      "$ref": "#/$defs/ComponentList",
      "description": "Linked components, by id or name. Not with `component`. With a list, an update goes on\npast a design it cannot read: that component keeps its bodies, is named in `failed` and\ngets a warning."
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
component?: id or name (default: every linked component); components?: a list of ids or names, which goes on past a design it cannot read (that one keeps its bodies, is named in failed and gets a warning) — reads the linked designs again and replaces their bodies where they changed, and their part properties (part number, revision…) where the design changed them and this design did not, as one undo step; → updated, unchanged, failed ([{component, name, error}]), warnings (also joints whose faces are gone or that no longer solve)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "update",
  "id": "component.update_links",
  "label": "Update Links",
  "panel": "",
  "params": "component?: id or name (default: every linked component); components?: a list of ids or names, which goes on past a design it cannot read (that one keeps its bodies, is named in failed and gets a warning) — reads the linked designs again and replaces their bodies where they changed, and their part properties (part number, revision…) where the design changed them and this design did not, as one undo step; → updated, unchanged, failed ([{component, name, error}]), warnings (also joints whose faces are gone or that no longer solve)",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/component.update_links.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/component.update_links.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/component.update_links.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/component.update_links.md) | unchanged | output: modified |
| [0.53.0](../../0.53.0/commands/component.update_links.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/component.update_links.md) | metadata changed | unchanged |
| [0.50.0](../../0.50.0/commands/component.update_links.md) | metadata changed | unchanged |
| [0.49.0](../../0.49.0/commands/component.update_links.md) | metadata changed | input: modified |
| 0.48.1 (current) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/component.update_links.md) | metadata changed | unchanged |
| [0.43.0](../../0.43.0/commands/component.update_links.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/component.update_links.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
