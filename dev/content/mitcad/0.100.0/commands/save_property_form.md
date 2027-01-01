{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "save_property_form",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/save_property_form.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/save_property_form.json)

Properties \> Property forms

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/save_property_form.json)

## Native command JSON Schema

Saves a property form: a new one, or the form of that name replaced in its place. Its fields are shown in order; each writes one typed property. One undo step that recomputes nothing, none when nothing changes. Result: name, fields (how many). Its reference: model\_reference \{"command": "save\_property\_form"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "save_property_form" ` | Yes |  |  |
| ` fields ` | ` array ` of (` object `) | Yes | The fields, in the order the form shows them | minItems: ` 1 ` |
| ` name ` | ` string ` | Yes | The form's name; case does not matter | minLength: ` 1 ` |


### Structure: ` fields `

- ` Array item ` — ` object `: A field: the property it writes and how it is edited
    - ` choices ` — ` array ` of (` string `): A choice field's values, in order
        - ` Array item ` — ` string `
    - ` default ` — ` string \| number \| boolean `: The value shown when the owner has none: text, a number, true or false, or one of the choices
    - ` editor ` — ` string ` (required in this object): text (kept as typed, leading zeros too), number (in the property's unit when it is a quantity), yes\_no, choice (one of choices), or the type it writes when the owner has none: integer, length, area, volume, mass, angle (a number in the type's unit, a value with its unit, or \{param:Name\}), date, own\_type (the type in own\_type); enum: ` ["text", "number", "yes_no", "choice", "integer", "length", "area", "volume", "mass", "angle", "date", "own_type"] `
    - ` key ` — ` string ` (required in this object): The property key (Supplier)
    - ` label ` — ` string `: What the form shows beside the field; the key when left out
    - ` own_type ` — ` string `: An own\_type field's type: one of the design's own property types
    - ` required ` — ` boolean `: The form cannot be applied while the field is blank; default: ` false `
    - ` set ` — ` string ` (required in this object): The property set (Purchasing)

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "save_property_form",
    "fields": [
      {
        "editor": "text",
        "key": "Material number",
        "required": true,
        "set": "Purchasing"
      },
      {
        "choices": [
          "Acme Steel",
          "Nordic Metals"
        ],
        "default": "Acme Steel",
        "editor": "choice",
        "key": "Supplier",
        "set": "Purchasing"
      },
      {
        "editor": "number",
        "key": "Weight",
        "set": "Purchasing"
      },
      {
        "default": false,
        "editor": "yes_no",
        "key": "Stocked",
        "set": "Purchasing"
      }
    ],
    "name": "Purchasing"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Saves a property form: a new one, or the form of that name replaced in its place. Its fields are shown in order; each writes one typed property. One undo step that recomputes nothing, none when nothing changes. Result: name, fields (how many). Its reference: model_reference {\"command\": \"save_property_form\"}.",
  "examples": [
    {
      "cmd": "save_property_form",
      "fields": [
        {
          "editor": "text",
          "key": "Material number",
          "required": true,
          "set": "Purchasing"
        },
        {
          "choices": [
            "Acme Steel",
            "Nordic Metals"
          ],
          "default": "Acme Steel",
          "editor": "choice",
          "key": "Supplier",
          "set": "Purchasing"
        },
        {
          "editor": "number",
          "key": "Weight",
          "set": "Purchasing"
        },
        {
          "default": false,
          "editor": "yes_no",
          "key": "Stocked",
          "set": "Purchasing"
        }
      ],
      "name": "Purchasing"
    }
  ],
  "properties": {
    "cmd": {
      "const": "save_property_form"
    },
    "fields": {
      "description": "The fields, in the order the form shows them",
      "items": {
        "additionalProperties": false,
        "description": "A field: the property it writes and how it is edited",
        "properties": {
          "choices": {
            "description": "A choice field's values, in order",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "default": {
            "description": "The value shown when the owner has none: text, a number, true or false, or one of the choices",
            "type": [
              "string",
              "number",
              "boolean"
            ]
          },
          "editor": {
            "description": "text (kept as typed, leading zeros too), number (in the property's unit when it is a quantity), yes_no, choice (one of choices), or the type it writes when the owner has none: integer, length, area, volume, mass, angle (a number in the type's unit, a value with its unit, or {param:Name}), date, own_type (the type in own_type)",
            "enum": [
              "text",
              "number",
              "yes_no",
              "choice",
              "integer",
              "length",
              "area",
              "volume",
              "mass",
              "angle",
              "date",
              "own_type"
            ],
            "type": "string"
          },
          "key": {
            "description": "The property key (Supplier)",
            "type": "string"
          },
          "label": {
            "description": "What the form shows beside the field; the key when left out",
            "type": "string"
          },
          "own_type": {
            "description": "An own_type field's type: one of the design's own property types",
            "type": "string"
          },
          "required": {
            "default": false,
            "description": "The form cannot be applied while the field is blank",
            "type": "boolean"
          },
          "set": {
            "description": "The property set (Purchasing)",
            "type": "string"
          }
        },
        "required": [
          "set",
          "key",
          "editor"
        ],
        "type": "object"
      },
      "minItems": 1,
      "type": "array"
    },
    "name": {
      "description": "The form's name; case does not matter",
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "name",
    "fields"
  ],
  "title": "save_property_form",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Properties > Property forms

| Command | Fields | Result |
|---|---|---|
| `save_property_form` | `name`, `fields`: each `set`, `key`, `editor`, and optionally `label`, `own_type` (an `own_type` field's type, only there), `choices` (a `choice` field's, at least one, none twice), `default` (text; a number or numeric text; `true`/`false` or `yes`/`no`; one of the choices), `required` | `name`, `fields` (how many). A new form, or the form of that name (case does not matter) replaced in its place; undo step `Save Property Form <name>` (nothing to recompute), none when nothing changes. Refused: no name, no fields, a set and key twice, the `Computed` set or a print settings set, a `choice` field without choices or another field with them, a default its editor does not take |

### Properties > Property forms

```json
{"cmd": "save_property_form", "name": "Purchasing", "fields": [
  {"set": "Purchasing", "key": "Material number", "editor": "text", "required": true},
  {"set": "Purchasing", "key": "Supplier", "editor": "choice",
   "choices": ["Acme Steel", "Nordic Metals"], "default": "Acme Steel"},
  {"set": "Purchasing", "key": "Weight", "editor": "number"},
  {"set": "Purchasing", "key": "Stocked", "editor": "yes_no", "default": false}]}
{"cmd": "apply_property_form", "name": "Purchasing", "owner": "C1",
 "values": ["000123", "Nordic Metals", "2.5", true]}
→ {"owner": "C1", "changed": 4}
```

Code: `core/model/src/document/property_forms.rs` (`PropertyForm`,
`Document::apply_property_form` and the rest),
`core/model-api/src/property_forms.rs`. Tests:
`core/model-tests/appearance/src/property_forms_tests.rs` (two forms
saved, switched and kept by the file; one form applied to two components
and imported into another design; blank required and invalid values
refusing the whole form by field; one undo step; a populated form
reopened with a material number's leading zeros and a yes/no; an
occurrence's inherited values; a quantity and an own type; refused
definitions). The window:
[app/COMMANDS.md](../../../../app/COMMANDS-3.md#property-forms-mitcad3247).
