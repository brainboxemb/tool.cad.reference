{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "property_form",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/property_form.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/property_form.json)

Properties \> Property forms

## Upstream example (not replay-verified)

```json
{
  "name": "Purchasing",
  "owner": "C1",
  "query": "property_form"
}
```

## Native reference text

Properties > Property forms

| Query | Fields | Result |
|---|---|---|
| `property_form` | `name`, `owner`, `values` (optional, as `apply_property_form` takes them) | `name`, `owner`, `fields`: each field's definition with `index`, `label` (the key when none is set), `required`, `value` (the value the owner shows, for `yes_no` true or false, a plain number without its label, a quantity with its unit; else the default; else null), `from` (`value`: the owner's own; `inherited`: its component's on an occurrence, or a library's; `default`; `empty`), `type` (the shown property's); a value that refers to others as written and a number shown rounded as its value, so that the form applied unchanged keeps them; an `own_type` field also `base` (its type's) and `values` (the texts of the values its type allows, when it lists them). With `values`, also `problems`: `field` (its index), `label`, `message`; empty when the values can be applied |
