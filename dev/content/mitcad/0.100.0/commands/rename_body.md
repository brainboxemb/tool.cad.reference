{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "rename_body",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/rename_body.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/rename_body.json)

Commands \> Timeline and parameters

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/rename_body.json)

## Native command JSON Schema

Renames a body, by a name or by a text formula (one of the two). A name takes off the body's formula; a formula's value becomes the name and follows its parameters. Result: name. Its reference: model\_reference \{"command": "rename\_body"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "rename_body" ` | Yes |  |  |
| ` uid ` | ` string ` | Yes | The body (its uid, F2.b0) | pattern: ` "^F(0\|[1-9][0-9]*)\\.b(0\|[1-9][0-9]*)$" ` |
| ` formula ` | ` string ` | No | A text formula giving the name, e.g. concat(Wood; ' top'): refused when it cannot be evaluated, gives an empty name or one another body of the component has; leave out with name |  |
| ` name ` | ` string ` | No | Its new name (unique in its component); leave out with formula | minLength: ` 1 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "rename_body",
    "name": "Lid",
    "uid": "F2.b0"
  },
  {
    "cmd": "rename_body",
    "formula": "'Lid ' & Width",
    "uid": "F2.b0"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Renames a body, by a name or by a text formula (one of the two). A name takes off the body's formula; a formula's value becomes the name and follows its parameters. Result: name. Its reference: model_reference {\"command\": \"rename_body\"}.",
  "examples": [
    {
      "cmd": "rename_body",
      "name": "Lid",
      "uid": "F2.b0"
    },
    {
      "cmd": "rename_body",
      "formula": "'Lid ' & Width",
      "uid": "F2.b0"
    }
  ],
  "properties": {
    "cmd": {
      "const": "rename_body"
    },
    "formula": {
      "description": "A text formula giving the name, e.g. concat(Wood; ' top'): refused when it cannot be evaluated, gives an empty name or one another body of the component has; leave out with name",
      "type": "string"
    },
    "name": {
      "description": "Its new name (unique in its component); leave out with formula",
      "minLength": 1,
      "type": "string"
    },
    "uid": {
      "description": "The body (its uid, F2.b0)",
      "pattern": "^F(0|[1-9][0-9]*)\\.b(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "uid"
  ],
  "title": "rename_body",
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

Commands > Timeline and parameters

| Command | Fields | Result |
|---|---|---|
| `rename_body` | `uid` (body), `name`; or `formula` instead of `name`: a text formula the name follows ([Names by formulas](#names-by-formulas)) | with `formula`: `name`, the name it gives |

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

#### Feature definitions > reference_faces, reference_edges > What a reference makes

- **`reference_faces`** makes one new body `<F>.b0`: every member of every
  source side by side in one compound (`Kernel::compound`), never sewn or
  fused. A whole solid, faces of two bodies that touch and single curves
  stay separate. A body of curves only is a body too (`body_kind` `empty`,
  its curves counted by `Kernel::free_curve_count`). Its solids and faces
  are picked and used as those of any body (a later Offset Surface of a
  face of the whole solid or of a copied face); its curves are drawn and
  exported with it and are picked by their names (below). The body is
  renamed with `rename_body`.

#### Feature definitions > reference_faces, reference_edges > Reference Geometry in exported files

- The body is written with its name (`rename_body`) to STEP, IGES and BRep,
  its curves included, alone (`bodies`) and with the whole design.

### Bodies > Looks and names of linked bodies

Each linked body is named after its body in the design (written into
`body_names` when the link is made, also by Replace with a Link): the
`bodies` query and the Browser show `Shutter Outline`, not a generated
`Body<n>`. A generated name of the
design is not given. Names stay unique within a component as `rename_body`
asks: a name another body of the component has gets the next numbered one
(`Louver (2)`); two components, two links of one design among them, may
have bodies of one name. When the link is read again, a body whose name is
still the one the design gave it (or a numbered one of it), a generated one
or none takes the design's current name; a name given with `rename_body` in
this design stays. A file link whose bodies show a generated name, or none,
where the design names them is read again once by `update_link` and
`update_links` although its file is unchanged, with the line `<component>
takes the body names of <file>`; it then takes its copies' looks too.
Library parts (named after their designation) and linked boards (named
after their layers) keep their naming.

### Visibility and display > Folders of the Bodies folder

- Body names are unique within a component (`rename_body` refuses a name
  another body of the same component has); bodies of different
  components may share one, as an imported design's do. A command that
  takes a body by name finds the first body of that name at the marker;
  give the uid where names repeat.
