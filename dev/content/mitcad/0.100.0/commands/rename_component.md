{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "rename_component",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/rename_component.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/rename_component.json)

Components and occurrences \> Component commands and queries

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/rename_component.json)

## Native command JSON Schema

Renames a component, by a name or by a text formula (one of the two). With a name, its only body, default-named (Body\<n\>) or named as the component is now, is renamed with it and the component's formula is taken off; a formula's value becomes the name and follows its parameters. Result: renamed\_body (uid, name) or null, and with a formula name. Its reference: model\_reference \{"command": "rename\_component"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "rename_component" ` | Yes |  |  |
| ` component ` | ` string ` | Yes | The component: its uid (C2; C0 the root) or name |  |
| ` formula ` | ` string ` | No | A text formula giving the name, e.g. 'Panel ' & Width: refused when it cannot be evaluated, gives an empty name or one another component has; leave out with name |  |
| ` name ` | ` string ` | No | Its new name (unique); leave out with formula | minLength: ` 1 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "rename_component",
    "component": "C2",
    "name": "Bracket"
  },
  {
    "cmd": "rename_component",
    "component": "C2",
    "formula": "'Panel ' & Width"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Renames a component, by a name or by a text formula (one of the two). With a name, its only body, default-named (Body<n>) or named as the component is now, is renamed with it and the component's formula is taken off; a formula's value becomes the name and follows its parameters. Result: renamed_body (uid, name) or null, and with a formula name. Its reference: model_reference {\"command\": \"rename_component\"}.",
  "examples": [
    {
      "cmd": "rename_component",
      "component": "C2",
      "name": "Bracket"
    },
    {
      "cmd": "rename_component",
      "component": "C2",
      "formula": "'Panel ' & Width"
    }
  ],
  "properties": {
    "cmd": {
      "const": "rename_component"
    },
    "component": {
      "description": "The component: its uid (C2; C0 the root) or name",
      "type": "string"
    },
    "formula": {
      "description": "A text formula giving the name, e.g. 'Panel ' & Width: refused when it cannot be evaluated, gives an empty name or one another component has; leave out with name",
      "type": "string"
    },
    "name": {
      "description": "Its new name (unique); leave out with formula",
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "component"
  ],
  "title": "rename_component",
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

Components and occurrences > Component commands and queries

| Command | Fields | Result |
|---|---|---|
| `rename_component` | `component` (uid or name), `name` (unique); or `formula` instead of `name` (not both): a text formula the name follows ([Names by formulas](core.md#names-by-formulas)) | `renamed_body`: `uid`, `name` of the body renamed with it, or null (always null with `formula`); with `formula` also `name` |

## Names by formulas

- `rename_component` and `rename_body` take `formula` instead of `name`
  (both at once are refused). The formula's text value, without the
  spaces around it, is the name; it is refused when it cannot be
  evaluated (an unknown name, a number, a syntax error), when it is empty,
  or when another component has it (a body: another body of its
  component). One undo step, the same label as a rename (`Rename Plate to
  Panel 600 mm`, `Rename Body to Oak top`). A component named by a formula
  does not rename its only default-named body with it: only a literal
  rename does that. The answer has `name`, the name given.

### Properties > Design properties

| Command | Fields | Result |
|---|---|---|
| `set_design_summary` | `title`, `subject`, `author`, `keywords`, `comments` (each optional: a field left out keeps its value; an empty or blank text removes the property), `component_name` (optional: the root component's name, as `rename_component` gives it, also in place of a formula; empty: the default again) | `changed` (how many changed), `summary` and `component_name` as the query's. A component name another component has refuses the whole command. One undo step, `Design Properties`; none when nothing changes. A user's text over an imported one keeps the import's value beside it (`edited` in `property_sets`) |

### BUILD: profile assemblies > A part's automatic name

A placed BUILD part is named after its designation (`Profile 30x30 B8
L=1000`, the library's pattern with the part's values; a second part of
the same designation `… L=1000 (1)`, as a free component name). The name
follows the designation while it is automatic:

- **Automatic** is a name equal to the designation it came from, or that
  with the ` (k)` suffix a free name adds. The record keeps that
  designation (`named_after`, set at placement and at each automatic
  rename); in a design saved without it, a name equal to the part's
  designation before the change (or with the suffix) counts as automatic.
  A name given at placement (`build_place`'s `name`), or set later
  (`rename_component`), is the user's and never changes.
