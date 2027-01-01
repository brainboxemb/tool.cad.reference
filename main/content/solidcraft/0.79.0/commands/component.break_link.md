{
  "referenceBackend": "solidcraft",
  "referenceCategory": "component",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "component.break_link",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/component.break_link.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/component.break_link.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/component.break_link.json)

## Input JSON Schema

Break a component's link to its design file: the design's history comes in and becomes the component's own (a STEP or importer link, or a design that can't be read, keeps its bodies as they are, without history, and says why). One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | [` ComponentRef `](#input-json-schema-type-componentref) | Yes | The linked component, by id or name. |  |


### Referenced types

#### Input JSON Schema type ComponentRef

` number \| string `

A component's id (a number) or its name.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "ComponentRef": {
      "description": "A component's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Break a component's link to its design file: the design's history comes in and becomes the\ncomponent's own (a STEP or importer link, or a design that can't be read, keeps its bodies as\nthey are, without history, and says why). One undo step.",
  "properties": {
    "component": {
      "$ref": "#/$defs/ComponentRef",
      "description": "The linked component, by id or name."
    }
  },
  "required": [
    "component"
  ],
  "title": "BreakLinkParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`component.break\_link\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes | The component, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` components ` | ` integer ` | Yes | How many subcomponents of the linked design came in with them. | minimum: ` 0 `; format: ` "uint" ` |
| ` features ` | ` array ` of (` string `) | Yes | The features that came in, by name, in timeline order. |  |
| ` history ` | ` boolean ` | Yes | Whether the linked design's history came in. False: the component keeps the bodies it had, without history, and \`warnings\` or \`notices\` say why. |  |
| ` nested_links ` | ` array ` of (` string `) | Yes | The links inside the linked design that were broken the same way, by file. |  |
| ` notices ` | ` array ` of (` string `) | Yes | What stayed behind or came in as it was: joints to the linked design's own bodies, STEP links that have no history. |  |
| ` parameters ` | ` array ` of (` string `) | Yes | The user parameters that came in, by the name they have here. |  |
| ` path ` | ` string ` | Yes | The file it was linked to, as the link stored it. |  |
| ` renamed_parameters ` | ` array ` of ([` RenamedParameter `](#output-json-schema-type-renamedparameter)) | Yes | Those of them renamed because this design already had their name. |  |
| ` warnings ` | ` array ` of (` string `) | Yes | What went wrong or was lost: a linked file that could not be read, so its history did not come in; the joints a flexible occurrence had from its design, which Break Link removes; components the link held that can now move on their own. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` features `

- ` Array item ` — ` string `

### Structure: ` nested_links `

- ` Array item ` — ` string `

### Structure: ` notices `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` parameters `

- ` Array item ` — ` string `

### Structure: ` renamed_parameters `

- ` Array item ` — [` RenamedParameter `](#output-json-schema-type-renamedparameter)

### Structure: ` warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type RenamedParameter

` object `

A user parameter Break Link brought in under another name.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` from ` | ` string ` | Yes | Its name in the linked design. |  |
| ` to ` | ` string ` | Yes | Its name here. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "RenamedParameter": {
      "description": "A user parameter Break Link brought in under another name.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "from": {
          "description": "Its name in the linked design.",
          "type": "string"
        },
        "to": {
          "description": "Its name here.",
          "type": "string"
        }
      },
      "required": [
        "from",
        "to"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `component.break_link` returns.",
  "properties": {
    "component": {
      "description": "The component, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "components": {
      "description": "How many subcomponents of the linked design came in with them.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "features": {
      "description": "The features that came in, by name, in timeline order.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "history": {
      "description": "Whether the linked design's history came in. False: the component keeps the bodies it had,\nwithout history, and `warnings` or `notices` say why.",
      "type": "boolean"
    },
    "nested_links": {
      "description": "The links inside the linked design that were broken the same way, by file.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "notices": {
      "description": "What stayed behind or came in as it was: joints to the linked design's own bodies, STEP\nlinks that have no history.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "parameters": {
      "description": "The user parameters that came in, by the name they have here.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "path": {
      "description": "The file it was linked to, as the link stored it.",
      "type": "string"
    },
    "renamed_parameters": {
      "description": "Those of them renamed because this design already had their name.",
      "items": {
        "$ref": "#/$defs/RenamedParameter"
      },
      "type": "array"
    },
    "warnings": {
      "description": "What went wrong or was lost: a linked file that could not be read, so its history did not\ncome in; the joints a flexible occurrence had from its design, which Break Link removes;\ncomponents the link held that can now move on their own.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "component",
    "path",
    "history",
    "features",
    "components",
    "parameters",
    "renamed_parameters",
    "nested_links",
    "notices",
    "warnings"
  ],
  "title": "BreakLinkResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
component: id or name of a linked component — its design's history comes in and becomes the component's own, as one undo step: features, sketches, subcomponents and their joints and motion, looks, and the user parameters they use (renamed `w_2` when this design has a `w`); the component keeps its id, name, placements (all of them stay placements of this one component), joints and the looks given here; links inside that design are broken the same way, so nothing stays linked; the design's drawings keep their dimensions, balloons and annotations on the part's edges and faces, and warnings name a drawing with references the history doesn't build or on a body in a subcomponent the part places more than once. A design that can't be read (missing, unreadable, not allowed) or whose history can't come in keeps its bodies as they are, without history, and warnings say which file and why; a STEP file or a file an importer read has no history and keeps its bodies. A link that keeps the design's components is the exception: its components are already components of this design, so they stay as ordinary components with the bodies the link read and its history is not brought in (its components would come a second time; a notice says so), after every flexible occurrence is made rigid: warnings name the joints that removes, and say that the components, held by the link before, can now move on their own. Returns path, history (whether it came in), features, components, parameters, renamed_parameters [{from, to}], nested_links, notices and warnings
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "break",
  "id": "component.break_link",
  "label": "Break Link",
  "panel": "",
  "params": "component: id or name of a linked component — its design's history comes in and becomes the component's own, as one undo step: features, sketches, subcomponents and their joints and motion, looks, and the user parameters they use (renamed `w_2` when this design has a `w`); the component keeps its id, name, placements (all of them stay placements of this one component), joints and the looks given here; links inside that design are broken the same way, so nothing stays linked; the design's drawings keep their dimensions, balloons and annotations on the part's edges and faces, and warnings name a drawing with references the history doesn't build or on a body in a subcomponent the part places more than once. A design that can't be read (missing, unreadable, not allowed) or whose history can't come in keeps its bodies as they are, without history, and warnings say which file and why; a STEP file or a file an importer read has no history and keeps its bodies. A link that keeps the design's components is the exception: its components are already components of this design, so they stay as ordinary components with the bodies the link read and its history is not brought in (its components would come a second time; a notice says so), after every flexible occurrence is made rigid: warnings name the joints that removes, and say that the components, held by the link before, can now move on their own. Returns path, history (whether it came in), features, components, parameters, renamed_parameters [{from, to}], nested_links, notices and warnings",
  "ribbon": [
    {
      "group": "Links",
      "in_menu": false,
      "label": "Break Link",
      "tab": "Insert"
    }
  ],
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
| 0.79.0 (current) | metadata changed | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | metadata changed | input: modified, output: modified |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | metadata changed | unchanged |
| 0.49.0 | metadata changed | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
