{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "view.navigator",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/view.navigator.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/view.navigator.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/view.navigator.json)

## Input JSON Schema

Set the view navigator at the view's corner: its type, and for the custom one the body it draws, its texture and the controls around it. The navigator is the app's, kept with the preferences and settings profiles, never in the design; without an app the call only checks its parameters. Never opens a dialog.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` arrows ` | ` boolean \| null ` | No | The orbit and roll arrows around the custom navigator. Default: unchanged. |  |
| ` body ` | ` string \| null ` | No | A body of the open design for the custom navigator to draw; the app keeps a snapshot of it, so it stays when the design closes. \`null\`: no body (the signed axes again). A body of up to 10,000 triangles is kept exactly. A body with more is thinned to fit when it can be (outlines lose their collinear points and flat faces are triangulated again, then outlines move by at most 0.025%, 0.05% and 0.1% of its longest side, the least that fits; every face and its colour stays), and is refused when it cannot be. A body whose thinnest width is under a fifth of its widest is refused. Default: unchanged. |  |
| ` home ` | ` boolean \| null ` | No | The Home button beside the custom navigator. Default: unchanged. |  |
| ` style ` | [` NavigatorStyle `](#input-json-schema-type-navigatorstyle) \| ` null ` | No | The navigator: signed axes, or a custom body (the signed axes until a body is chosen). Default: unchanged. |  |
| ` texture ` | [` NavigatorTexture `](#input-json-schema-type-navigatortexture) \| ` null ` | No | The custom navigator's colours: the theme's (\`themed\`) or the body's own appearance and edge colour (\`modeled\`). Default: unchanged. |  |


### Structure: ` style `

- ` anyOf 1 ` — [` NavigatorStyle `](#input-json-schema-type-navigatorstyle)
- ` anyOf 2 ` — ` null `

### Structure: ` texture `

- ` anyOf 1 ` — [` NavigatorTexture `](#input-json-schema-type-navigatortexture)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type NavigatorStyle

` string `

A view navigator type. enum: ` ["axes", "custom"] `


#### Input JSON Schema type NavigatorTexture

` string `

How the custom view navigator colours its body. enum: ` ["themed", "modeled"] `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "NavigatorStyle": {
      "description": "A view navigator type.",
      "enum": [
        "axes",
        "custom"
      ],
      "type": "string"
    },
    "NavigatorTexture": {
      "description": "How the custom view navigator colours its body.",
      "enum": [
        "themed",
        "modeled"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Set the view navigator at the view's corner: its type, and for the custom one the body it\ndraws, its texture and the controls around it. The navigator is the app's, kept with the\npreferences and settings profiles, never in the design; without an app the call only checks\nits parameters. Never opens a dialog.",
  "properties": {
    "arrows": {
      "description": "The orbit and roll arrows around the custom navigator. Default: unchanged.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "body": {
      "description": "A body of the open design for the custom navigator to draw; the app keeps a snapshot of\nit, so it stays when the design closes. `null`: no body (the signed axes again). A body of\nup to 10,000 triangles is kept exactly. A body with more is thinned to fit when it can be\n(outlines lose their collinear points and flat faces are triangulated again, then outlines\nmove by at most 0.025%, 0.05% and 0.1% of its longest side, the least that fits; every face\nand its colour stays), and is refused when it cannot be. A body whose thinnest width is\nunder a fifth of its widest is refused. Default: unchanged.",
      "type": [
        "string",
        "null"
      ]
    },
    "home": {
      "description": "The Home button beside the custom navigator. Default: unchanged.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "style": {
      "anyOf": [
        {
          "$ref": "#/$defs/NavigatorStyle"
        },
        {
          "type": "null"
        }
      ],
      "description": "The navigator: signed axes, or a custom body (the signed axes until a body is\nchosen). Default: unchanged."
    },
    "texture": {
      "anyOf": [
        {
          "$ref": "#/$defs/NavigatorTexture"
        },
        {
          "type": "null"
        }
      ],
      "description": "The custom navigator's colours: the theme's (`themed`) or the body's own appearance and\nedge colour (`modeled`). Default: unchanged."
    }
  },
  "title": "NavigatorParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Set the view navigator at the view's corner: its type, and for the custom one the body it draws, its texture and the controls around it. The navigator is the app's, kept with the preferences and settings profiles, never in the design; without an app the call only checks its parameters. Never opens a dialog.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` arrows ` | ` boolean \| null ` | No | The orbit and roll arrows around the custom navigator. Default: unchanged. |  |
| ` body ` | ` string \| null ` | No | A body of the open design for the custom navigator to draw; the app keeps a snapshot of it, so it stays when the design closes. \`null\`: no body (the signed axes again). A body of up to 10,000 triangles is kept exactly. A body with more is thinned to fit when it can be (outlines lose their collinear points and flat faces are triangulated again, then outlines move by at most 0.025%, 0.05% and 0.1% of its longest side, the least that fits; every face and its colour stays), and is refused when it cannot be. A body whose thinnest width is under a fifth of its widest is refused. Default: unchanged. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` home ` | ` boolean \| null ` | No | The Home button beside the custom navigator. Default: unchanged. |  |
| ` style ` | [` NavigatorStyle `](#output-json-schema-type-navigatorstyle) \| ` null ` | No | The navigator: signed axes, or a custom body (the signed axes until a body is chosen). Default: unchanged. |  |
| ` texture ` | [` NavigatorTexture `](#output-json-schema-type-navigatortexture) \| ` null ` | No | The custom navigator's colours: the theme's (\`themed\`) or the body's own appearance and edge colour (\`modeled\`). Default: unchanged. |  |


### Structure: ` style `

- ` anyOf 1 ` — [` NavigatorStyle `](#output-json-schema-type-navigatorstyle)
- ` anyOf 2 ` — ` null `

### Structure: ` texture `

- ` anyOf 1 ` — [` NavigatorTexture `](#output-json-schema-type-navigatortexture)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Output JSON Schema type NavigatorStyle

` string `

A view navigator type. enum: ` ["axes", "custom"] `


#### Output JSON Schema type NavigatorTexture

` string `

How the custom view navigator colours its body. enum: ` ["themed", "modeled"] `


### Exact Output JSON Schema

```json
{
  "$defs": {
    "NavigatorStyle": {
      "description": "A view navigator type.",
      "enum": [
        "axes",
        "custom"
      ],
      "type": "string"
    },
    "NavigatorTexture": {
      "description": "How the custom view navigator colours its body.",
      "enum": [
        "themed",
        "modeled"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Set the view navigator at the view's corner: its type, and for the custom one the body it\ndraws, its texture and the controls around it. The navigator is the app's, kept with the\npreferences and settings profiles, never in the design; without an app the call only checks\nits parameters. Never opens a dialog.",
  "properties": {
    "arrows": {
      "description": "The orbit and roll arrows around the custom navigator. Default: unchanged.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "body": {
      "description": "A body of the open design for the custom navigator to draw; the app keeps a snapshot of\nit, so it stays when the design closes. `null`: no body (the signed axes again). A body of\nup to 10,000 triangles is kept exactly. A body with more is thinned to fit when it can be\n(outlines lose their collinear points and flat faces are triangulated again, then outlines\nmove by at most 0.025%, 0.05% and 0.1% of its longest side, the least that fits; every face\nand its colour stays), and is refused when it cannot be. A body whose thinnest width is\nunder a fifth of its widest is refused. Default: unchanged.",
      "type": [
        "string",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "home": {
      "description": "The Home button beside the custom navigator. Default: unchanged.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "style": {
      "anyOf": [
        {
          "$ref": "#/$defs/NavigatorStyle"
        },
        {
          "type": "null"
        }
      ],
      "description": "The navigator: signed axes, or a custom body (the signed axes until a body is\nchosen). Default: unchanged."
    },
    "texture": {
      "anyOf": [
        {
          "$ref": "#/$defs/NavigatorTexture"
        },
        {
          "type": "null"
        }
      ],
      "description": "The custom navigator's colours: the theme's (`themed`) or the body's own appearance and\nedge colour (`modeled`). Default: unchanged."
    }
  },
  "title": "NavigatorParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
style?: axes|custom; body?: body name|null; texture?: themed|modeled; arrows?, home?: bool → the navigator as set; the app's view navigator, never saved in the design; never opens a dialog (a toolbar start opens the Custom View Navigator panel)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "nav_settings",
  "id": "view.navigator",
  "label": "Custom View Navigator",
  "panel": "",
  "params": "style?: axes|custom; body?: body name|null; texture?: themed|modeled; arrows?, home?: bool → the navigator as set; the app's view navigator, never saved in the design; never opens a dialog (a toolbar start opens the Custom View Navigator panel)",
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
| 0.75.0 | unchanged | input: modified, output: modified |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | metadata changed | input: modified, output: modified |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
