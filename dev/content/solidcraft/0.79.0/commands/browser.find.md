{
  "referenceBackend": "solidcraft",
  "referenceCategory": "browser",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "browser.find",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/browser.find.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/browser.find.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/browser.find.json)

## Input JSON Schema

Search the Browser by name, as its search field does. Give \`text\`, \`kinds\` or both. Read-only.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` kinds ` | [` FindKinds `](#input-json-schema-type-findkinds) \| ` null ` | No | The kinds of thing to list. Default: every kind. |  |
| ` text ` | [` FindText `](#input-json-schema-type-findtext) \| ` null ` | No | What the names hold. Default: every name of the \`kinds\` given. |  |


### Structure: ` kinds `

- ` anyOf 1 ` — [` FindKinds `](#input-json-schema-type-findkinds)
- ` anyOf 2 ` — ` null `

### Structure: ` text `

- ` anyOf 1 ` — [` FindText `](#input-json-schema-type-findtext)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type FindKinds

` array ` of (` enum `)

A list of kinds: a placement of a component, a body, a sketch, a construction plane, axis or point, a joint, a canvas, a feature, or a group. An empty list means every kind. maxItems: ` 8 `

- ` Array item ` — ` enum `: enum: ` ["component", "body", "sketch", "construction", "joint", "canvas", "feature", "group"] `

#### Input JSON Schema type FindText

` string `

Text anywhere in the name, ignoring case. With \`\*\` (any text) or \`?\` (any one character) it must match the whole name instead: \`\*:1\` is every name that ends in \`:1\`. Spaces around it don't count, and blank text counts as none. maxLength: ` 256 `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "FindKinds": {
      "description": "A list of kinds: a placement of a component, a body, a sketch, a construction plane, axis or point, a joint, a canvas, a feature, or a group. An empty list means every kind.",
      "items": {
        "enum": [
          "component",
          "body",
          "sketch",
          "construction",
          "joint",
          "canvas",
          "feature",
          "group"
        ]
      },
      "maxItems": 8,
      "type": "array"
    },
    "FindText": {
      "description": "Text anywhere in the name, ignoring case. With `*` (any text) or `?` (any one character) it must match the whole name instead: `*:1` is every name that ends in `:1`. Spaces around it don't count, and blank text counts as none.",
      "maxLength": 256,
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Search the Browser by name, as its search field does. Give `text`, `kinds` or both. Read-only.",
  "properties": {
    "kinds": {
      "anyOf": [
        {
          "$ref": "#/$defs/FindKinds"
        },
        {
          "type": "null"
        }
      ],
      "description": "The kinds of thing to list. Default: every kind."
    },
    "text": {
      "anyOf": [
        {
          "$ref": "#/$defs/FindText"
        },
        {
          "type": "null"
        }
      ],
      "description": "What the names hold. Default: every name of the `kinds` given."
    }
  },
  "title": "FindParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`browser.find\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` found ` | ` array ` of ([` Found `](#output-json-schema-type-found)) | Yes | The matches in browser order (canvases, folders, then joints, then placements, each placement's contents after it), at most 10000 (\`MAX\_LISTED\`). |  |
| ` incomplete ` | ` boolean ` | Yes | The search stopped at 100000 placements (\`MAX\_PLACEMENTS\`): there may be more. |  |
| ` total ` | ` integer ` | Yes | Every match, listed or not. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` found `

- ` Array item ` — [` Found `](#output-json-schema-type-found)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type Found

` object `

One thing a search found, as the browser lists it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` key ` | ` string ` | Yes | The browser's key for it: a body's name in its component, a sketch's or construction feature's id, a placement's occurrence id, a joint's id, \`joint-origin:\<name\>\` for a named joint origin, or a canvas's id. |  |
| ` kind ` | [` Kind `](#output-json-schema-type-kind) | Yes |  |  |
| ` name ` | ` string ` | Yes | The name it is listed under. |  |
| ` path ` | ` array ` of (` integer `) | Yes | The placement it is listed in, or a component's own placement (empty: the design itself). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` groups ` | ` array ` of (` integer `) | No | The browser groups it is listed inside, outermost first (omitted when in none). |  |
| ` item ` | ` object \| null ` | No | What \`select.set\` takes for it (named joint origins have an item, joints and canvases do not). |  |


#### Output JSON Schema type Kind

` string ` \| ` "component" `

What a match is; ordered as the kind filter lists them (\[\`Kind::ALL\`\]).

- ` oneOf 1 ` — ` string `: enum: ` ["body", "sketch", "construction", "joint", "canvas", "feature", "group"] `
- ` oneOf 2 ` — ` "component" `: A placement of a component.

### Exact Output JSON Schema

```json
{
  "$defs": {
    "Found": {
      "description": "One thing a search found, as the browser lists it.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "groups": {
          "description": "The browser groups it is listed inside, outermost first (omitted when in none).",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "item": {
          "additionalProperties": true,
          "description": "What `select.set` takes for it (named joint origins have an item, joints and canvases do not).",
          "type": [
            "object",
            "null"
          ]
        },
        "key": {
          "description": "The browser's key for it: a body's name in its component, a sketch's or construction\nfeature's id, a placement's occurrence id, a joint's id, `joint-origin:<name>` for a named\njoint origin, or a canvas's id.",
          "type": "string"
        },
        "kind": {
          "$ref": "#/$defs/Kind"
        },
        "name": {
          "description": "The name it is listed under.",
          "type": "string"
        },
        "path": {
          "description": "The placement it is listed in, or a component's own placement (empty: the design itself).",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        }
      },
      "required": [
        "kind",
        "name",
        "key",
        "path"
      ],
      "type": "object"
    },
    "Kind": {
      "description": "What a match is; ordered as the kind filter lists them ([`Kind::ALL`]).",
      "oneOf": [
        {
          "enum": [
            "body",
            "sketch",
            "construction",
            "joint",
            "canvas",
            "feature",
            "group"
          ],
          "type": "string"
        },
        {
          "const": "component",
          "description": "A placement of a component.",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `browser.find` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "found": {
      "description": "The matches in browser order (canvases, folders, then joints, then placements, each\nplacement's contents after it), at most 10000 (`MAX_LISTED`).",
      "items": {
        "$ref": "#/$defs/Found"
      },
      "type": "array"
    },
    "incomplete": {
      "description": "The search stopped at 100000 placements (`MAX_PLACEMENTS`): there may be more.",
      "type": "boolean"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "total": {
      "description": "Every match, listed or not.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "found",
    "total",
    "incomplete"
  ],
  "title": "FindResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
text?: what the names hold, ignoring case (with * for any text or ? for any one character it must match the whole name: *:1 ends in :1; at most 256 characters); kinds?: [component|body|sketch|construction|joint|canvas|feature|group] (default every kind; give text, kinds or both) → {found: [{kind, name, key, path, item?}], total, incomplete}: every placement of a component is its own match, path is the placement it is in, item is what select.set takes (a joint, canvas or group has none; its key is its id; a named joint origin is of kind joint, with the key joint-origin:<name> and an item); at most 10000 listed, total counts them all
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "filter",
  "id": "browser.find",
  "label": "Search the Browser",
  "panel": "",
  "params": "text?: what the names hold, ignoring case (with * for any text or ? for any one character it must match the whole name: *:1 ends in :1; at most 256 characters); kinds?: [component|body|sketch|construction|joint|canvas|feature|group] (default every kind; give text, kinds or both) → {found: [{kind, name, key, path, item?}], total, incomplete}: every placement of a component is its own match, path is the placement it is in, item is what select.set takes (a joint, canvas or group has none; its key is its id; a named joint origin is of kind joint, with the key joint-origin:<name> and an item); at most 10000 listed, total counts them all",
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
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | unchanged | output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | metadata changed | input: modified, output: modified |
| 0.54.1 | metadata changed | input: modified, output: modified |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
