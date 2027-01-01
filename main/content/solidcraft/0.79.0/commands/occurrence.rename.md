{
  "referenceBackend": "solidcraft",
  "referenceCategory": "occurrence",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "occurrence.rename",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/occurrence.rename.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/occurrence.rename.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/occurrence.rename.json)

## Input JSON Schema

Rename one placement of a component. The component and its other placements keep their names.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | [` ComponentName `](#input-json-schema-type-componentname) | Yes | The new name. One another placement or component has takes the next free number: \`Left (2)\`. A bare number or \`root\` is refused, as commands read those as ids. |  |
| ` occurrence ` | [` OccurrenceRef `](#input-json-schema-type-occurrenceref) | Yes | The occurrence, by id or name. |  |


### Referenced types

#### Input JSON Schema type ComponentName

` string `

Text with something in it; once surrounding blanks are cut, at most 128 characters. pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `


#### Input JSON Schema type OccurrenceRef

` number \| string `

An occurrence's id (a number) or its name.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "ComponentName": {
      "description": "Text with something in it; once surrounding blanks are cut, at most 128 characters.",
      "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
      "type": "string"
    },
    "OccurrenceRef": {
      "description": "An occurrence's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Rename one placement of a component. The component and its other placements keep their names.",
  "properties": {
    "name": {
      "$ref": "#/$defs/ComponentName",
      "description": "The new name. One another placement or component has takes the next free number:\n`Left (2)`. A bare number or `root` is refused, as commands read those as ids."
    },
    "occurrence": {
      "$ref": "#/$defs/OccurrenceRef",
      "description": "The occurrence, by id or name."
    }
  },
  "required": [
    "occurrence",
    "name"
  ],
  "title": "RenameOccurrenceParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`occurrence.rename\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes | Its name now, trimmed, with the number it took when the name was another's. |  |
| ` occurrence ` | ` integer ` | Yes | The occurrence, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `occurrence.rename` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "name": {
      "description": "Its name now, trimmed, with the number it took when the name was another's.",
      "type": "string"
    },
    "occurrence": {
      "description": "The occurrence, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "occurrence",
    "name"
  ],
  "title": "RenameOccurrenceResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
occurrence: id or name; name: 1 to 128 characters, trimmed (one another placement or component has takes the next free number; a bare number or `root` is refused). Names this placement only: its component and the other placements keep theirs. One inside a component placed more than once has the name in every copy of it. Named `Component:3`, it follows component.rename again. Refused for a placement a linked design keeps → occurrence, name
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "rename",
  "id": "occurrence.rename",
  "label": "Rename Instance",
  "panel": "",
  "params": "occurrence: id or name; name: 1 to 128 characters, trimmed (one another placement or component has takes the next free number; a bare number or `root` is refused). Names this placement only: its component and the other placements keep theirs. One inside a component placed more than once has the name in every copy of it. Named `Component:3`, it follows component.rename again. Refused for a placement a linked design keeps → occurrence, name",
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
