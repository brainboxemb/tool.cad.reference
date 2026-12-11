{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "sketch.options",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/sketch.options.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/sketch.options.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/sketch.options.json)

## Input JSON Schema

Show or hide what a sketch's palette shows, and read the options. Without any option, only reads them. Changing an option is one undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` grid ` | ` boolean \| null ` | No | Show the grid. |  |
| ` show_constraints ` | ` boolean \| null ` | No | Show the constraint marks. |  |
| ` show_construction ` | ` boolean \| null ` | No | Show construction geometry. |  |
| ` show_control_polygons ` | ` boolean \| null ` | No | Show the sides of spline control polygons. |  |
| ` show_dimensions ` | ` boolean \| null ` | No | Show the dimensions. |  |
| ` show_points ` | ` boolean \| null ` | No | Show the points. |  |
| ` show_profile ` | ` boolean \| null ` | No | Show the profiles (the filled regions). |  |
| ` show_projected ` | ` boolean \| null ` | No | Show projected geometry. |  |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) \| ` null ` | No | The sketch. Default: the one being edited. |  |
| ` sketch_3d ` | ` boolean \| null ` | No | Make it a 3D sketch: drawing may leave the sketch plane. |  |
| ` slice ` | ` boolean \| null ` | No | Cut away the model in front of the sketch plane while editing. |  |
| ` snap ` | ` boolean \| null ` | No | Clicks snap to the grid. |  |


### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchTarget `](#input-json-schema-type-sketchtarget)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type SketchTarget

` integer ` \| ` string `

The sketch: its feature id or its name (default: the one being edited).

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `
- ` anyOf 2 ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "SketchTarget": {
      "anyOf": [
        {
          "minimum": 0,
          "type": "integer"
        },
        {
          "type": "string"
        }
      ],
      "description": "The sketch: its feature id or its name (default: the one being edited)."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Show or hide what a sketch's palette shows, and read the options. Without any option, only\nreads them. Changing an option is one undo step.",
  "properties": {
    "grid": {
      "description": "Show the grid.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "show_constraints": {
      "description": "Show the constraint marks.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "show_construction": {
      "description": "Show construction geometry.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "show_control_polygons": {
      "description": "Show the sides of spline control polygons.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "show_dimensions": {
      "description": "Show the dimensions.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "show_points": {
      "description": "Show the points.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "show_profile": {
      "description": "Show the profiles (the filled regions).",
      "type": [
        "boolean",
        "null"
      ]
    },
    "show_projected": {
      "description": "Show projected geometry.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "sketch": {
      "anyOf": [
        {
          "$ref": "#/$defs/SketchTarget"
        },
        {
          "type": "null"
        }
      ],
      "description": "The sketch. Default: the one being edited."
    },
    "sketch_3d": {
      "description": "Make it a 3D sketch: drawing may leave the sketch plane.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "slice": {
      "description": "Cut away the model in front of the sketch plane while editing.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "snap": {
      "description": "Clicks snap to the grid.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "title": "OptionsParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.options\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` created ` | ` object ` | No | What the command added to its sketch: the ids the sketch has now and did not before. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` created `

- ` constraints ` — ` array ` of (` string `) (required in this object): Constraint ids, dimensions not among them.
    - ` Array item ` — ` string `
- ` curves ` — ` array ` of (` string `) (required in this object): Curve ids.
    - ` Array item ` — ` string `
- ` dimensions ` — ` array ` of (` string `) (required in this object): Dimension ids.
    - ` Array item ` — ` string `
- ` points ` — ` array ` of (` string `) (required in this object): Point ids.
    - ` Array item ` — ` string `
- ` wires ` — ` array ` of (` string `): The ids of 3D curves, when the command made any.
    - ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type SketchOptions

` object `

A sketch's palette options: true is shown (or on).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` grid ` | ` boolean ` | Yes | The grid is shown. |  |
| ` show_constraints ` | ` boolean ` | Yes | The constraint marks are shown. |  |
| ` show_construction ` | ` boolean ` | Yes | Construction geometry is shown. |  |
| ` show_control_polygons ` | ` boolean ` | Yes | Spline control polygons are shown. |  |
| ` show_dimensions ` | ` boolean ` | Yes | The dimensions are shown. |  |
| ` show_points ` | ` boolean ` | Yes | The points are shown. |  |
| ` show_profile ` | ` boolean ` | Yes | The profiles are shown. |  |
| ` show_projected ` | ` boolean ` | Yes | Projected geometry is shown. |  |
| ` sketch_3d ` | ` boolean ` | Yes | It is a 3D sketch: drawing may leave the sketch plane. |  |
| ` slice ` | ` boolean ` | Yes | The model in front of the sketch plane is cut away while editing. |  |
| ` snap ` | ` boolean ` | Yes | Clicks snap to the grid. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SketchSolve

` object `

The sketch's solve after an edit.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dof ` | ` integer ` | Yes | The degrees of freedom left, a sketch's drawn 3D curves' included (#10608). | minimum: ` 0 `; format: ` "uint" ` |
| ` solved ` | ` boolean ` | Yes | Whether the constraints solved, keeping the sketch's orientation. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` planar_dof ` | ` integer \| null ` | No | For a sketch with drawn 3D curves, or with infinite lines whose points slide along them: the planar sketch's own degrees of freedom, each such point's slide counted (#28843). | minimum: ` 0 `; format: ` "uint" ` |
| ` wires_solved ` | ` boolean \| null ` | No | For a sketch with drawn 3D curves: whether its 3D constraints hold. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "SketchOptions": {
      "description": "A sketch's palette options: true is shown (or on).",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "grid": {
          "description": "The grid is shown.",
          "type": "boolean"
        },
        "show_constraints": {
          "description": "The constraint marks are shown.",
          "type": "boolean"
        },
        "show_construction": {
          "description": "Construction geometry is shown.",
          "type": "boolean"
        },
        "show_control_polygons": {
          "description": "Spline control polygons are shown.",
          "type": "boolean"
        },
        "show_dimensions": {
          "description": "The dimensions are shown.",
          "type": "boolean"
        },
        "show_points": {
          "description": "The points are shown.",
          "type": "boolean"
        },
        "show_profile": {
          "description": "The profiles are shown.",
          "type": "boolean"
        },
        "show_projected": {
          "description": "Projected geometry is shown.",
          "type": "boolean"
        },
        "sketch_3d": {
          "description": "It is a 3D sketch: drawing may leave the sketch plane.",
          "type": "boolean"
        },
        "slice": {
          "description": "The model in front of the sketch plane is cut away while editing.",
          "type": "boolean"
        },
        "snap": {
          "description": "Clicks snap to the grid.",
          "type": "boolean"
        }
      },
      "required": [
        "show_profile",
        "show_points",
        "show_dimensions",
        "show_constraints",
        "show_projected",
        "show_construction",
        "show_control_polygons",
        "grid",
        "snap",
        "slice",
        "sketch_3d"
      ],
      "type": "object"
    },
    "SketchSolve": {
      "description": "The sketch's solve after an edit.",
      "properties": {
        "dof": {
          "description": "The degrees of freedom left, a sketch's drawn 3D curves' included (#10608).",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "planar_dof": {
          "description": "For a sketch with drawn 3D curves, or with infinite lines whose points slide along\nthem: the planar sketch's own degrees of freedom, each such point's slide counted (#28843).",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "solved": {
          "description": "Whether the constraints solved, keeping the sketch's orientation.",
          "type": "boolean"
        },
        "wires_solved": {
          "description": "For a sketch with drawn 3D curves: whether its 3D constraints hold.",
          "type": [
            "boolean",
            "null"
          ]
        }
      },
      "required": [
        "solved",
        "dof"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
    {
      "description": "No option was given: only read.",
      "properties": {
        "created": {
          "description": "What the command added to its sketch: the ids the sketch has now and did not before.",
          "properties": {
            "constraints": {
              "description": "Constraint ids, dimensions not among them.",
              "items": {
                "type": "string"
              },
              "type": "array"
            },
            "curves": {
              "description": "Curve ids.",
              "items": {
                "type": "string"
              },
              "type": "array"
            },
            "dimensions": {
              "description": "Dimension ids.",
              "items": {
                "type": "string"
              },
              "type": "array"
            },
            "points": {
              "description": "Point ids.",
              "items": {
                "type": "string"
              },
              "type": "array"
            },
            "wires": {
              "description": "The ids of 3D curves, when the command made any.",
              "items": {
                "type": "string"
              },
              "type": "array"
            }
          },
          "required": [
            "points",
            "curves",
            "constraints",
            "dimensions"
          ],
          "type": "object"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "options": {
          "$ref": "#/$defs/SketchOptions",
          "description": "All the options."
        }
      },
      "required": [
        "options"
      ],
      "type": "object"
    },
    {
      "description": "Options were given: set.",
      "properties": {
        "created": {
          "description": "What the command added to its sketch: the ids the sketch has now and did not before.",
          "properties": {
            "constraints": {
              "description": "Constraint ids, dimensions not among them.",
              "items": {
                "type": "string"
              },
              "type": "array"
            },
            "curves": {
              "description": "Curve ids.",
              "items": {
                "type": "string"
              },
              "type": "array"
            },
            "dimensions": {
              "description": "Dimension ids.",
              "items": {
                "type": "string"
              },
              "type": "array"
            },
            "points": {
              "description": "Point ids.",
              "items": {
                "type": "string"
              },
              "type": "array"
            },
            "wires": {
              "description": "The ids of 3D curves, when the command made any.",
              "items": {
                "type": "string"
              },
              "type": "array"
            }
          },
          "required": [
            "points",
            "curves",
            "constraints",
            "dimensions"
          ],
          "type": "object"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "options": {
          "$ref": "#/$defs/SketchOptions",
          "description": "All the options, after the change."
        },
        "sketch": {
          "anyOf": [
            {
              "$ref": "#/$defs/SketchSolve"
            },
            {
              "type": "null"
            }
          ],
          "description": "The sketch's solve; null when it was not solved again."
        }
      },
      "required": [
        "options",
        "sketch"
      ],
      "type": "object"
    }
  ],
  "description": "What `sketch.options` returns.",
  "properties": {
    "created": {
      "description": "What the command added to its sketch: the ids the sketch has now and did not before.",
      "properties": {
        "constraints": {
          "description": "Constraint ids, dimensions not among them.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "curves": {
          "description": "Curve ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "dimensions": {
          "description": "Dimension ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "points": {
          "description": "Point ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "wires": {
          "description": "The ids of 3D curves, when the command made any.",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "points",
        "curves",
        "constraints",
        "dimensions"
      ],
      "type": "object"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "title": "OptionsResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
sketch?: id|name (default active); any of show_profile, show_points, show_dimensions, show_constraints, show_projected, show_construction, show_control_polygons, grid, snap, slice, sketch_3d: bool. Returns them all
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "sketch",
  "id": "sketch.options",
  "label": "Sketch Palette Options",
  "panel": "",
  "params": "sketch?: id|name (default active); any of show_profile, show_points, show_dimensions, show_constraints, show_projected, show_construction, show_control_polygons, grid, snap, slice, sketch_3d: bool. Returns them all",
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
| 0.61.0 (current) | unchanged | output: modified |
| [0.57.0](../../0.57.0/commands/sketch.options.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/sketch.options.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/sketch.options.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/sketch.options.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/sketch.options.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/sketch.options.md) | metadata changed | input: modified, output: modified |
| [0.49.0](../../0.49.0/commands/sketch.options.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/sketch.options.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/sketch.options.md) | unchanged | output: modified |
| [0.43.0](../../0.43.0/commands/sketch.options.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/sketch.options.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
