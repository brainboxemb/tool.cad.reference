{
  "referenceBackend": "solidcraft",
  "referenceCategory": "component",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "component.metadata.set",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/component.metadata.set.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/component.metadata.set.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/component.metadata.set.json)

## Input JSON Schema

Change a component's part properties in one undo step (all or nothing): \`part\_number\`, \`description\`, \`revision\` and \`bom\_type\`, \`values\` for several keys at once (also another tool's reverse-DNS keys), and \`properties\` for free properties. Not the design's own (\`document.metadata.set\`). Give at least one of them. A change that sets what is already there makes no undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` number \| string ` | Yes | The component, by id or name (0 or "root": the design itself). |  |
| ` bom_quantity ` | ` string \| null ` | No | What one placement means in a bill of materials, as an expression: a number of pieces (\`4\`) or a length (\`2.5 m\`), above 0. Empty text or null removes it (one piece). |  |
| ` bom_type ` | ` string \| null ` | No | How the component counts in the bill of materials: \`normal\`, \`phantom\`, \`reference\`, \`purchased\` or \`inseparable\`. Empty text or null: \`normal\`. |  |
| ` description ` | ` string \| null ` | No | The description: text of at most 4096 bytes. Empty text or null removes it. |  |
| ` finish ` | ` string \| null ` | No | The finish, free text of at most 4096 bytes: the coating or treatment with its colour or grade ("powder coat, RAL 9005, matt", "zinc plate, clear", "#4 brushed"). It is shown in a drawing's title block and parts list and in bills of materials. Empty text or null removes it. |  |
| ` material ` | ` string \| null ` | No | A static material: what its bill of materials rows say it is made of, in place of its bodies' materials (the mass stays). Empty text or null clears it. |  |
| ` name_split ` | ` object \| null ` | No | Derive properties for drawing fields from the name. Null removes the rule. |  |
| ` part_number ` | ` string \| null ` | No | The part number: text of at most 4096 bytes. Empty text or null removes it. |  |
| ` part_number_expression ` | ` string \| null ` | No | A text expression the part number follows as parameters change, as a sketch text's words (\`'STRIP-' + number(k, 0)\`, or a text parameter's name). Empty text or null removes it and keeps the part number; a \`part\_number\` given as text ends it. |  |
| ` properties ` | ` object ` | No | Free properties, \{name: text, …\}, at most 256 names (a name is 1 to 128 bytes of text without control characters; a number or boolean is kept as its text). Empty text or null removes a property. |  |
| ` revision ` | ` string \| null ` | No | The revision: text of at most 4096 bytes. Empty text or null removes it. |  |
| ` values ` | ` object ` | No | Several properties at once, \{key: value, …\}, at most 256 keys: SolidCraft's keys (the ones \`document.metadata\`'s \`properties\` lists) and \`bom\_type\`, which take text, or a reverse-DNS key such as \`com.example.tool\`, which takes an object. Each key reads its value as the parameter of the same name does (\`part\_number\`, \`bom\_type\`, …): for a text key, empty text or null removes it; for \`bom\_type\` it means \`normal\`. |  |
| ` virtual ` | ` boolean \| null ` | No | A component with no geometry (grease, a label): it can't be the active component or hold bodies, sketches or components. |  |


### Structure: ` name_split `

- ` left_property ` — ` string ` (required in this object): minLength: ` 1 `; maxLength: ` 128 `
- ` right_property ` — ` string ` (required in this object): minLength: ` 1 `; maxLength: ` 128 `
- ` separator ` — ` string ` (required in this object): minLength: ` 1 `; maxLength: ` 128 `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Change a component's part properties in one undo step (all or nothing): `part_number`,\n`description`, `revision` and `bom_type`, `values` for several keys at once (also another\ntool's reverse-DNS keys), and `properties` for free properties. Not the design's own\n(`document.metadata.set`). Give at least one of them. A change that sets what is already\nthere makes no undo step.",
  "properties": {
    "bom_quantity": {
      "description": "What one placement means in a bill of materials, as an expression: a number of pieces\n(`4`) or a length (`2.5 m`), above 0. Empty text or null removes it (one piece).",
      "type": [
        "string",
        "null"
      ]
    },
    "bom_type": {
      "description": "How the component counts in the bill of materials: `normal`, `phantom`, `reference`,\n`purchased` or `inseparable`. Empty text or null: `normal`.",
      "type": [
        "string",
        "null"
      ]
    },
    "component": {
      "description": "The component, by id or name (0 or \"root\": the design itself).",
      "type": [
        "number",
        "string"
      ]
    },
    "description": {
      "description": "The description: text of at most 4096 bytes. Empty text or null removes it.",
      "type": [
        "string",
        "null"
      ]
    },
    "finish": {
      "description": "The finish, free text of at most 4096 bytes: the coating or treatment with its colour or\ngrade (\"powder coat, RAL 9005, matt\", \"zinc plate, clear\", \"#4 brushed\"). It is shown in a\ndrawing's title block and parts list and in bills of materials. Empty text or null removes it.",
      "type": [
        "string",
        "null"
      ]
    },
    "material": {
      "description": "A static material: what its bill of materials rows say it is made of, in place of its\nbodies' materials (the mass stays). Empty text or null clears it.",
      "type": [
        "string",
        "null"
      ]
    },
    "name_split": {
      "additionalProperties": false,
      "description": "Derive properties for drawing fields from the name. Null removes the rule.",
      "properties": {
        "left_property": {
          "maxLength": 128,
          "minLength": 1,
          "type": "string"
        },
        "right_property": {
          "maxLength": 128,
          "minLength": 1,
          "type": "string"
        },
        "separator": {
          "maxLength": 128,
          "minLength": 1,
          "type": "string"
        }
      },
      "required": [
        "separator",
        "left_property",
        "right_property"
      ],
      "type": [
        "object",
        "null"
      ]
    },
    "part_number": {
      "description": "The part number: text of at most 4096 bytes. Empty text or null removes it.",
      "type": [
        "string",
        "null"
      ]
    },
    "part_number_expression": {
      "description": "A text expression the part number follows as parameters change, as a sketch text's words\n(`'STRIP-' + number(k, 0)`, or a text parameter's name). Empty text or null removes it and\nkeeps the part number; a `part_number` given as text ends it.",
      "type": [
        "string",
        "null"
      ]
    },
    "properties": {
      "additionalProperties": {
        "type": [
          "string",
          "number",
          "boolean",
          "null"
        ]
      },
      "description": "Free properties, {name: text, …}, at most 256 names (a name is 1 to 128 bytes of text without control characters; a number or boolean is kept as its text). Empty text or null removes a property.",
      "maxProperties": 256,
      "type": "object"
    },
    "revision": {
      "description": "The revision: text of at most 4096 bytes. Empty text or null removes it.",
      "type": [
        "string",
        "null"
      ]
    },
    "values": {
      "description": "Several properties at once, {key: value, …}, at most 256 keys: SolidCraft's keys (the ones `document.metadata`'s `properties` lists) and `bom_type`, which take text, or a reverse-DNS key such as `com.example.tool`, which takes an object. Each key reads its value as the parameter of the same name does (`part_number`, `bom_type`, …): for a text key, empty text or null removes it; for `bom_type` it means `normal`.",
      "maxProperties": 256,
      "type": "object"
    },
    "virtual": {
      "description": "A component with no geometry (grease, a label): it can't be the active component or hold\nbodies, sketches or components.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "required": [
    "component"
  ],
  "title": "ComponentMetadataSetParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`component.metadata.set\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` changed ` | ` array ` of (` string `) | Yes | What changed: the keys whose value changed, and \`properties.\<name\>\` for each free property. Empty when nothing did (and then nothing was added to undo). |  |
| ` component ` | ` integer ` | Yes | The component, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` metadata ` | ` object ` | Yes | Its metadata object after the change. |  |
| ` properties ` | ` object ` | Yes | Its authored free properties after the change. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` name_split ` | ` object \| null ` | No | The optional component name split after the change. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` changed `

- ` Array item ` — ` string `

### Structure: ` name_split `

- ` left_property ` — ` string ` (required in this object): minLength: ` 1 `; maxLength: ` 128 `
- ` right_property ` — ` string ` (required in this object): minLength: ` 1 `; maxLength: ` 128 `
- ` separator ` — ` string ` (required in this object): minLength: ` 1 `; maxLength: ` 128 `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `component.metadata.set` returns.",
  "properties": {
    "changed": {
      "description": "What changed: the keys whose value changed, and `properties.<name>` for each free\nproperty. Empty when nothing did (and then nothing was added to undo).",
      "items": {
        "type": "string"
      },
      "type": "array"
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
    "metadata": {
      "additionalProperties": true,
      "description": "Its metadata object after the change.",
      "type": "object"
    },
    "name_split": {
      "additionalProperties": false,
      "description": "The optional component name split after the change.",
      "properties": {
        "left_property": {
          "maxLength": 128,
          "minLength": 1,
          "type": "string"
        },
        "right_property": {
          "maxLength": 128,
          "minLength": 1,
          "type": "string"
        },
        "separator": {
          "maxLength": 128,
          "minLength": 1,
          "type": "string"
        }
      },
      "required": [
        "separator",
        "left_property",
        "right_property"
      ],
      "type": [
        "object",
        "null"
      ]
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "properties": {
      "additionalProperties": {
        "type": "string"
      },
      "description": "Its authored free properties after the change.",
      "type": "object"
    }
  },
  "required": [
    "component",
    "metadata",
    "properties",
    "changed"
  ],
  "title": "ComponentMetadataSetResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
component: id or name (not the root: use document.metadata.set, which takes material and finish too); part_number?, description?, revision?: text (empty or null removes); part_number_expression?: a text expression the part number follows as parameters change, as a sketch text's words ("'STRIP-' + number(k, 0)", or a text parameter's name; empty or null removes it and keeps the part number; a part_number given as text ends it); finish?: text, the part's finish, free ("powder coat, RAL 9005, matt", "zinc plate, clear", "#4 brushed"; empty or null removes it); bom_type?: normal|phantom|reference|purchased|inseparable (empty or null: normal); material?: text, a static material: what its bill of materials rows say it is made of, in place of its bodies' materials (it doesn't change the mass; empty or null clears it); bom_quantity?: an expression, what one placement means in a bill of materials: a number of pieces ("4") or a length ("2.5 m", "2 * span + 50 mm"), evaluated with the design's parameters, above 0 (empty or null removes it: one piece); virtual?: true|false (a component with no geometry, such as grease or a label: it can't be the active component or hold bodies, sketches or components); values?: {key: value} (SolidCraft's keys, as document.metadata's properties lists them (material and finish too), bom_type, bom_quantity, virtual, or a reverse-DNS key holding an object); properties?: {name: text, …} (free properties; empty or null removes); name_split?: {separator, left_property, right_property} derives missing drawing properties from the current name, split at the first literal separator (null removes the rule). All or nothing, one undo step → component, metadata, properties, name_split?, changed: [keys]
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "settings",
  "id": "component.metadata.set",
  "label": "Change Part Properties",
  "panel": "",
  "params": "component: id or name (not the root: use document.metadata.set, which takes material and finish too); part_number?, description?, revision?: text (empty or null removes); part_number_expression?: a text expression the part number follows as parameters change, as a sketch text's words (\"'STRIP-' + number(k, 0)\", or a text parameter's name; empty or null removes it and keeps the part number; a part_number given as text ends it); finish?: text, the part's finish, free (\"powder coat, RAL 9005, matt\", \"zinc plate, clear\", \"#4 brushed\"; empty or null removes it); bom_type?: normal|phantom|reference|purchased|inseparable (empty or null: normal); material?: text, a static material: what its bill of materials rows say it is made of, in place of its bodies' materials (it doesn't change the mass; empty or null clears it); bom_quantity?: an expression, what one placement means in a bill of materials: a number of pieces (\"4\") or a length (\"2.5 m\", \"2 * span + 50 mm\"), evaluated with the design's parameters, above 0 (empty or null removes it: one piece); virtual?: true|false (a component with no geometry, such as grease or a label: it can't be the active component or hold bodies, sketches or components); values?: {key: value} (SolidCraft's keys, as document.metadata's properties lists them (material and finish too), bom_type, bom_quantity, virtual, or a reverse-DNS key holding an object); properties?: {name: text, …} (free properties; empty or null removes); name_split?: {separator, left_property, right_property} derives missing drawing properties from the current name, split at the first literal separator (null removes the rule). All or nothing, one undo step → component, metadata, properties, name_split?, changed: [keys]",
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
| [0.61.0](../../0.61.0/commands/component.metadata.set.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/component.metadata.set.md) | metadata changed | input: modified |
| [0.54.1](../../0.54.1/commands/component.metadata.set.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/component.metadata.set.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/component.metadata.set.md) | metadata changed | input: modified, output: modified |
| [0.50.0](../../0.50.0/commands/component.metadata.set.md) | metadata changed | input: modified |
| [0.49.0](../../0.49.0/commands/component.metadata.set.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/component.metadata.set.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/component.metadata.set.md) | metadata changed | input: modified |
| [0.43.0](../../0.43.0/commands/component.metadata.set.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/component.metadata.set.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
