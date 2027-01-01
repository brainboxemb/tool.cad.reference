{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "property_forms",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/property_forms.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/property_forms.json)

Properties \> Property forms

## Upstream example (not replay-verified)

```json
{
  "names": [
    "Purchasing"
  ],
  "query": "property_forms"
}
```

## Native reference text

Properties > Property forms

| Query | Fields | Result |
|---|---|---|
| `property_forms` | `names` (optional: only these forms) | `forms`: `name`, `fields` as saved; `file`: the text of a forms file with them (`{"format": "mitcad-property-forms", "version": 1, "forms": [...]}`; version 2 when a field has an editor other than `text`, `number`, `yes_no` and `choice`) |

### Properties > Property forms

A property form is a named, ordered list of fields that fills in typed
properties ([Properties](#properties)) the same way on every component:
consistent keys, types and allowed values without typing them each time.
Each field writes one property, named by its `set` and `key`, with an
`editor`: `text` (kept as typed, leading zeros too), `number` (in the
property's unit when it is a quantity), `yes_no`, or `choice` (one of its
`choices`); or, the types Add Property offers, `integer`,
`length`, `area`, `volume`, `mass`, `angle`, `date`, or `own_type` with
the design's own type in `own_type`. A field of one of these makes a
property of that type when the owner has none (one of the same base it
has keeps its type) and reads its value as `set_property` does: a number
in the type's unit, a value with its unit (`359.6 mm`), or
`{param:Name}` of a parameter that fits (an `area` field refuses a length
parameter: `Face: the parameter is a length, not an area`). A `number`
field on an existing length still writes the length. A field may have a
`label` (shown instead of the key), a `default` (shown when the owner has
no value yet) and be `required`. The design keeps its forms (file field
`property_forms`, in the order they were saved); a forms file takes them
to another design. A forms file is written as version 2 when a field
has an editor other than `text`, `number`, `yes_no` and `choice`, else as version 1 (older MitCad
versions read it as before); files of both versions are read.

| Command | Fields | Result |
|---|---|---|
| `save_property_form` | `name`, `fields`: each `set`, `key`, `editor`, and optionally `label`, `own_type` (an `own_type` field's type, only there), `choices` (a `choice` field's, at least one, none twice), `default` (text; a number or numeric text; `true`/`false` or `yes`/`no`; one of the choices), `required` | `name`, `fields` (how many). A new form, or the form of that name (case does not matter) replaced in its place; undo step `Save Property Form <name>` (nothing to recompute), none when nothing changes. Refused: no name, no fields, a set and key twice, the `Computed` set or a print settings set, a `choice` field without choices or another field with them, a default its editor does not take |
| `remove_property_form` | `name` | `{}`; undo step `Remove Property Form <name>`. The properties it filled in stay |
| `apply_property_form` | `name`, `owner` (a component, occurrence or body by id or name), `values`: one per field in the form's order (text, a number, `true`/`false`; `null` or blank text for an empty field) | `owner`, `changed` (how many properties changed). Every field is checked first; a blank required field or a value that does not fit refuses the whole form, its message naming each field (`Material number needs a value; Weight needs a number, not “12x”`). Then each value that differs from the one the owner shows is set as an ordinary typed property (`set_property` underneath: the existing property's type when the editor fits it, an own type's allowed values checked, else the editor's type: `text`, `number`, `boolean`, or the type the editor names; a parameter reference that does not fit says why), and a blank field removes the owner's own value; all as one undo step `Apply <form>`, none when nothing changes |
| `import_property_forms` | `text`: a forms file's text (the `property_forms` query's `file`) | `names`: its forms, in the file's order, each one new or replacing the design's form of its name. Every form is checked first: one that cannot be kept, or a text that is no forms file, refuses the file. One undo step `Import Property Forms`, none when nothing changes |
