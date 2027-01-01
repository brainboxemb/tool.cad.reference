{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "apply_property_form",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/apply_property_form.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/apply_property_form.json)

Properties \> Property forms

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/apply_property_form.json)

## Native command JSON Schema

Applies a property form to a component, occurrence or body: every field is checked first, and a blank required field or a value that does not fit its editor refuses the whole form, naming the fields. Then each value that differs from the one shown is set as an ordinary typed property, and a blank field removes the owner's own value; all as one undo step, none when nothing changes. Result: owner, changed (how many properties changed). Its reference: model\_reference \{"command": "apply\_property\_form"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "apply_property_form" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The form | minLength: ` 1 ` |
| ` owner ` | ` string ` | Yes | The owner by id or name: a component (C2, C0 the root), an occurrence (O3, Wall:2, O1/O4) or a body (F7.b0) | minLength: ` 1 ` |
| ` values ` | ` array ` of (` string \| number \| boolean \| null `) | Yes | One value per field, in the form's order; null or empty text for an empty field |  |


### Structure: ` values `

- ` Array item ` — ` string \| number \| boolean \| null `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "apply_property_form",
    "name": "Purchasing",
    "owner": "C1",
    "values": [
      "000123",
      "Acme Steel",
      "2.5",
      true
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Applies a property form to a component, occurrence or body: every field is checked first, and a blank required field or a value that does not fit its editor refuses the whole form, naming the fields. Then each value that differs from the one shown is set as an ordinary typed property, and a blank field removes the owner's own value; all as one undo step, none when nothing changes. Result: owner, changed (how many properties changed). Its reference: model_reference {\"command\": \"apply_property_form\"}.",
  "examples": [
    {
      "cmd": "apply_property_form",
      "name": "Purchasing",
      "owner": "C1",
      "values": [
        "000123",
        "Acme Steel",
        "2.5",
        true
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "apply_property_form"
    },
    "name": {
      "description": "The form",
      "minLength": 1,
      "type": "string"
    },
    "owner": {
      "description": "The owner by id or name: a component (C2, C0 the root), an occurrence (O3, Wall:2, O1/O4) or a body (F7.b0)",
      "minLength": 1,
      "type": "string"
    },
    "values": {
      "description": "One value per field, in the form's order; null or empty text for an empty field",
      "items": {
        "type": [
          "string",
          "number",
          "boolean",
          "null"
        ]
      },
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "name",
    "owner",
    "values"
  ],
  "title": "apply_property_form",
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
| `apply_property_form` | `name`, `owner` (a component, occurrence or body by id or name), `values`: one per field in the form's order (text, a number, `true`/`false`; `null` or blank text for an empty field) | `owner`, `changed` (how many properties changed). Every field is checked first; a blank required field or a value that does not fit refuses the whole form, its message naming each field (`Material number needs a value; Weight needs a number, not “12x”`). Then each value that differs from the one the owner shows is set as an ordinary typed property (`set_property` underneath: the existing property's type when the editor fits it, an own type's allowed values checked, else the editor's type: `text`, `number`, `boolean`, or the type the editor names; a parameter reference that does not fit says why), and a blank field removes the owner's own value; all as one undo step `Apply <form>`, none when nothing changes |

### Properties > Property forms

| Query | Fields | Result |
|---|---|---|
| `property_forms` | `names` (optional: only these forms) | `forms`: `name`, `fields` as saved; `file`: the text of a forms file with them (`{"format": "mitcad-property-forms", "version": 1, "forms": [...]}`; version 2 when a field has an editor other than `text`, `number`, `yes_no` and `choice`) |
| `property_form` | `name`, `owner`, `values` (optional, as `apply_property_form` takes them) | `name`, `owner`, `fields`: each field's definition with `index`, `label` (the key when none is set), `required`, `value` (the value the owner shows, for `yes_no` true or false, a plain number without its label, a quantity with its unit; else the default; else null), `from` (`value`: the owner's own; `inherited`: its component's on an occurrence, or a library's; `default`; `empty`), `type` (the shown property's); a value that refers to others as written and a number shown rounded as its value, so that the form applied unchanged keeps them; an `own_type` field also `base` (its type's) and `values` (the texts of the values its type allows, when it lists them). With `values`, also `problems`: `field` (its index), `label`, `message`; empty when the values can be applied |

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
