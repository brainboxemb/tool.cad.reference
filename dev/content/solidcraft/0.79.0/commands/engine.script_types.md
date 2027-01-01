{
  "referenceBackend": "solidcraft",
  "referenceCategory": "engine",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "engine.script_types",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/engine.script_types.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/engine.script_types.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/engine.script_types.json)

## Input JSON Schema

Which commands' TypeScript declarations to write.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` commands ` | ` array \| null ` | No | Command ids or families (\`solid.box\`, \`sketch\`); the declarations of these only, with the runtime's own. Left out: every command a script can call (large: over a megabyte). | default: ` null ` |


### Structure: ` commands `

- ` Array item ` — ` string `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Which commands' TypeScript declarations to write.",
  "properties": {
    "commands": {
      "default": null,
      "description": "Command ids or families (`solid.box`, `sketch`); the declarations of these only, with the\nruntime's own. Left out: every command a script can call (large: over a megabyte).",
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    }
  },
  "title": "ScriptTypesParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`engine.script\_types\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` commands ` | ` integer ` | Yes | How many commands it declares. | minimum: ` 0 `; format: ` "uint" ` |
| ` declarations ` | ` string ` | Yes | The \`.d.ts\` text: the globals of a TypeScript code-mode script. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `engine.script_types` returns.",
  "properties": {
    "commands": {
      "description": "How many commands it declares.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "declarations": {
      "description": "The `.d.ts` text: the globals of a TypeScript code-mode script.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    }
  },
  "required": [
    "declarations",
    "commands"
  ],
  "title": "ScriptTypesResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
commands?: [ids or families, e.g. "solid.box", "sketch"]. Returns {declarations, commands}: the TypeScript declarations (.d.ts) of what a run_script script can call, generated from the command registry: each command as a function taking its parameters as one object (its input schema as the type) and returning its result (its output schema), plus check, expect and cmd. Left out, every command (over a megabyte); give the families you use. Read-only.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "engine.script_types",
  "label": "Script Types",
  "panel": "",
  "params": "commands?: [ids or families, e.g. \"solid.box\", \"sketch\"]. Returns {declarations, commands}: the TypeScript declarations (.d.ts) of what a run_script script can call, generated from the command registry: each command as a function taking its parameters as one object (its input schema as the type) and returning its result (its output schema), plus check, expect and cmd. Left out, every command (over a megabyte); give the families you use. Read-only.",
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
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
