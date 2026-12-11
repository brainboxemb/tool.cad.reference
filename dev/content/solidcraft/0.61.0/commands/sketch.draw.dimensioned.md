{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "sketch.draw.dimensioned",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/sketch.draw.dimensioned.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/sketch.draw.dimensioned.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/sketch.draw.dimensioned.json)

## Input JSON Schema

Draw a shape and dimension it in one undo step. \`command\` names the sketch creator and \`params\` its parameters; \`dimensions\` gives the sizes to place, by role, as driving dimensions. With \`as\_drawn\` every other size of the shape is placed at its size as drawn (a size the sketch already determines is left out); with \`locate\` the shape is then placed from the sketch origin with horizontal and vertical distances, only where each takes freedom away. Either one makes \`dimensions\` optional. A size the sketch already has is placed as a driven (reference) dimension rather than refused.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` command ` | [` Creator `](#input-json-schema-type-creator) | Yes | The sketch creation command to run: one of the listed creators. |  |
| ` params ` | [` CreatorParams `](#input-json-schema-type-creatorparams) | Yes | The creator's own parameters, as it takes them (\`sketch\` among them, to draw in a sketch other than the active one). A \`sweep\` dimension replaces the creator's \`sweep\` and removes its \`end\`. |  |
| ` as_drawn ` | ` boolean \| null ` | No | Also dimension every other size of the shape at its size as drawn. A radius or diameter given takes the place of the other (as an edge polygon's side length does its radius); a circle otherwise takes its diameter. Default: false. | default: ` null ` |
| ` dimensions ` | [` DimensionValues `](#input-json-schema-type-dimensionvalues) | No | The sizes to place, by role. Required unless \`as\_drawn\` or \`locate\` is true. |  |
| ` locate ` | ` boolean \| null ` | No | Then place the shape from the sketch origin until nothing of it is left free: horizontal and vertical distances from the origin to its points, centres first, each kept only where it removes freedom, so a shape anchored to the origin or to placed geometry gets none. A point on an axis goes onto that axis instead of getting a distance of 0. Default: false. | default: ` null ` |


### Referenced types

#### Input JSON Schema type AngleExpr

` number ` \| ` string `

An angle: a number of degrees, or an expression such as "30 deg" or "a / 2".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type Creator

` string `

A sketch creation command whose shape can be dimensioned. enum: ` ["sketch.line", "sketch.line.midpoint", "sketch.rectangle.two_point", "sketch.rectangle.center", "sketch.rectangle.three_point", "sketch.rectangle.rounded", "sketch.rectangle.edge_center", "sketch.circle.center", "sketch.circle.two_point", "sketch.circle.three_point", "sketch.arc.center_point", "sketch.ellipse", "sketch.slot.center_to_center", "sketch.slot.overall", "sketch.slot.center_point", "sketch.slot.arc_center", "sketch.slot.arc_three_point", "sketch.polygon.inscribed", "sketch.polygon.circumscribed", "sketch.polygon.edge"] `


#### Input JSON Schema type CreatorParams

` object `

The parameters of the creator \`command\` names, as that command takes them. The creator checks them.


#### Input JSON Schema type DimensionValues

` object `

The sizes to place, each by its role: a number (in the design's unit) or an expression, or \`name = expression\`, which also defines the user parameter \`name\`. The roles a creator takes are its own: a line or midpoint line takes \`length\` and \`angle\`; a rectangle \`width\` and \`height\`, an edge-centre rectangle \`length\` (its first edge) and \`width\`; a circle \`diameter\` or \`radius\` (not both); an arc by centre \`radius\` or \`diameter\` (not both) and \`sweep\`; an ellipse \`major\_radius\` and \`minor\_radius\`; a centre-to-centre, overall or centre-point slot \`length\` and \`width\`; a centre arc slot \`radius\`, \`sweep\` and \`width\`; a three-point arc slot \`width\`; an inscribed or circumscribed polygon \`radius\`; an edge polygon \`radius\` or \`length\` (not both). A role the creator does not take is refused.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` angle ` | [` AngleExpr `](#input-json-schema-type-angleexpr) | No |  |  |
| ` diameter ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) | No |  |  |
| ` height ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) | No |  |  |
| ` length ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) | No |  |  |
| ` major_radius ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) | No |  |  |
| ` minor_radius ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) | No |  |  |
| ` radius ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) | No |  |  |
| ` sweep ` | [` AngleExpr `](#input-json-schema-type-angleexpr) | No |  |  |
| ` width ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) | No |  |  |


#### Input JSON Schema type LengthExpr

` number ` \| ` string `

A length: a number in the design's length unit, or an expression such as "w / 2" or "30 mm".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "AngleExpr": {
      "anyOf": [
        {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        {
          "maxLength": 4096,
          "minLength": 1,
          "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
          "type": "string"
        }
      ],
      "description": "An angle: a number of degrees, or an expression such as \"30 deg\" or \"a / 2\"."
    },
    "Creator": {
      "description": "A sketch creation command whose shape can be dimensioned.",
      "enum": [
        "sketch.line",
        "sketch.line.midpoint",
        "sketch.rectangle.two_point",
        "sketch.rectangle.center",
        "sketch.rectangle.three_point",
        "sketch.rectangle.rounded",
        "sketch.rectangle.edge_center",
        "sketch.circle.center",
        "sketch.circle.two_point",
        "sketch.circle.three_point",
        "sketch.arc.center_point",
        "sketch.ellipse",
        "sketch.slot.center_to_center",
        "sketch.slot.overall",
        "sketch.slot.center_point",
        "sketch.slot.arc_center",
        "sketch.slot.arc_three_point",
        "sketch.polygon.inscribed",
        "sketch.polygon.circumscribed",
        "sketch.polygon.edge"
      ],
      "type": "string"
    },
    "CreatorParams": {
      "description": "The parameters of the creator `command` names, as that command takes them. The creator checks them.",
      "type": "object"
    },
    "DimensionValues": {
      "additionalProperties": {
        "$ref": "#/$defs/LengthExpr"
      },
      "description": "The sizes to place, each by its role: a number (in the design's unit) or an expression, or `name = expression`, which also defines the user parameter `name`. The roles a creator takes are its own: a line or midpoint line takes `length` and `angle`; a rectangle `width` and `height`, an edge-centre rectangle `length` (its first edge) and `width`; a circle `diameter` or `radius` (not both); an arc by centre `radius` or `diameter` (not both) and `sweep`; an ellipse `major_radius` and `minor_radius`; a centre-to-centre, overall or centre-point slot `length` and `width`; a centre arc slot `radius`, `sweep` and `width`; a three-point arc slot `width`; an inscribed or circumscribed polygon `radius`; an edge polygon `radius` or `length` (not both). A role the creator does not take is refused.",
      "properties": {
        "angle": {
          "$ref": "#/$defs/AngleExpr"
        },
        "diameter": {
          "$ref": "#/$defs/LengthExpr"
        },
        "height": {
          "$ref": "#/$defs/LengthExpr"
        },
        "length": {
          "$ref": "#/$defs/LengthExpr"
        },
        "major_radius": {
          "$ref": "#/$defs/LengthExpr"
        },
        "minor_radius": {
          "$ref": "#/$defs/LengthExpr"
        },
        "radius": {
          "$ref": "#/$defs/LengthExpr"
        },
        "sweep": {
          "$ref": "#/$defs/AngleExpr"
        },
        "width": {
          "$ref": "#/$defs/LengthExpr"
        }
      },
      "type": "object"
    },
    "LengthExpr": {
      "anyOf": [
        {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        {
          "maxLength": 4096,
          "minLength": 1,
          "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
          "type": "string"
        }
      ],
      "description": "A length: a number in the design's length unit, or an expression such as \"w / 2\" or \"30 mm\"."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "anyOf": [
    {
      "required": [
        "dimensions"
      ]
    },
    {
      "properties": {
        "as_drawn": {
          "enum": [
            true
          ]
        }
      },
      "required": [
        "as_drawn"
      ]
    },
    {
      "properties": {
        "locate": {
          "enum": [
            true
          ]
        }
      },
      "required": [
        "locate"
      ]
    }
  ],
  "description": "Draw a shape and dimension it in one undo step. `command` names the sketch creator and\n`params` its parameters; `dimensions` gives the sizes to place, by role, as driving\ndimensions. With `as_drawn` every other size of the shape is placed at its size as drawn\n(a size the sketch already determines is left out); with `locate` the shape is then placed\nfrom the sketch origin with horizontal and vertical distances, only where each takes freedom\naway. Either one makes `dimensions` optional. A size the sketch already has is placed as a\ndriven (reference) dimension rather than refused.",
  "properties": {
    "as_drawn": {
      "default": null,
      "description": "Also dimension every other size of the shape at its size as drawn. A radius or diameter\ngiven takes the place of the other (as an edge polygon's side length does its radius); a\ncircle otherwise takes its diameter. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "command": {
      "$ref": "#/$defs/Creator",
      "description": "The sketch creation command to run: one of the listed creators."
    },
    "dimensions": {
      "$ref": "#/$defs/DimensionValues",
      "description": "The sizes to place, by role. Required unless `as_drawn` or `locate` is true."
    },
    "locate": {
      "default": null,
      "description": "Then place the shape from the sketch origin until nothing of it is left free: horizontal\nand vertical distances from the origin to its points, centres first, each kept only where\nit removes freedom, so a shape anchored to the origin or to placed geometry gets none. A\npoint on an axis goes onto that axis instead of getting a distance of 0. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "params": {
      "$ref": "#/$defs/CreatorParams",
      "description": "The creator's own parameters, as it takes them (`sketch` among them, to draw in a sketch\nother than the active one). A `sweep` dimension replaces the creator's `sweep` and removes\nits `end`."
    }
  },
  "required": [
    "command",
    "params"
  ],
  "title": "DrawDimensionedParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.draw.dimensioned\` returns: what the creator returned, then the dimensions placed.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dimensions ` | ` object ` | Yes | The \`sketch.dimension\` reply of each dimension placed, by role. |  |
| ` centre_arc ` | ` string ` | No | A centre arc slot's middle arc. |  |
| ` constraints ` | ` array ` of (` string `) | No |  |  |
| ` corners ` | ` object ` | No | A rectangle's corners \{bottom\_left, bottom\_right, top\_right, top\_left\}, point ids. |  |
| ` created ` | ` object ` | No | What the creator added: \`\{points, curves, constraints, dimensions\}\`. |  |
| ` curves ` | ` array ` of (` string `) | No |  |  |
| ` defined ` | ` array ` of (` string `) | No | The names of the user parameters a typed \`name = expression\` defined. Only when there are any. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` located ` | ` array \| null ` | No | With \`locate\`: the \`sketch.dimension\` or \`sketch.constraint.coincident\` replies of what placed the shape, in order (empty when nothing was left to place). |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. When the call itself is fine, the creator's own warnings about \`params\` are kept here. |  |
| ` sides ` | ` object ` | No | A rectangle's sides \{bottom, right, top, left\}, line ids. |  |
| ` sketch ` | ` object ` | No | The sketch's solve after the dimensions and any \`locate\` placement: \`\{solved, dof\}\`. |  |
| ` support_circle ` | ` string ` | No | A polygon's construction circle. |  |


### Structure: ` constraints `

- ` Array item ` — ` string `

### Structure: ` curves `

- ` Array item ` — ` string `

### Structure: ` defined `

- ` Array item ` — ` string `

### Structure: ` located `

- ` Array item ` — ` any `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": true,
  "description": "What `sketch.draw.dimensioned` returns: what the creator returned, then the dimensions placed.",
  "properties": {
    "centre_arc": {
      "description": "A centre arc slot's middle arc.",
      "type": "string"
    },
    "constraints": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "corners": {
      "description": "A rectangle's corners {bottom_left, bottom_right, top_right, top_left}, point ids.",
      "type": "object"
    },
    "created": {
      "description": "What the creator added: `{points, curves, constraints, dimensions}`.",
      "type": "object"
    },
    "curves": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "defined": {
      "description": "The names of the user parameters a typed `name = expression` defined. Only when there\nare any.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "dimensions": {
      "additionalProperties": true,
      "description": "The `sketch.dimension` reply of each dimension placed, by role.",
      "type": "object"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "located": {
      "description": "With `locate`: the `sketch.dimension` or `sketch.constraint.coincident` replies of what\nplaced the shape, in order (empty when nothing was left to place).",
      "items": true,
      "type": [
        "array",
        "null"
      ]
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong. When the call\nitself is fine, the creator's own warnings about `params` are kept here.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "sides": {
      "description": "A rectangle's sides {bottom, right, top, left}, line ids.",
      "type": "object"
    },
    "sketch": {
      "description": "The sketch's solve after the dimensions and any `locate` placement: `{solved, dof}`.",
      "type": "object"
    },
    "support_circle": {
      "description": "A polygon's construction circle.",
      "type": "string"
    }
  },
  "required": [
    "dimensions"
  ],
  "title": "DrawDimensionedResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
command: sketch creation command, params: object, dimensions: object of role to numeric or expression value, or `name = expression` (also `#name = expression`), which defines the user parameter `name` as sketch.dimension does (the reply's `defined` lists the names) (optional with as_drawn or locate), as_drawn?: bool (also dimension every other role of the shape at its size as drawn; a radius or diameter given takes the place of the other, as an edge polygon's side length does its radius, a circle otherwise takes its diameter, and a size the sketch already determines, such as the angle of a line inferred horizontal, is left out), locate?: bool (then place the shape from the sketch origin until nothing of it is left free: horizontal and vertical distances from the origin to its points, centres first, each kept only where it removes freedom, so a shape anchored to the origin or to placed geometry gets none; a point on an axis goes onto that axis instead of a 0 distance; the reply's located lists them); creates geometry and all driving dimensions atomically in one undo step. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "dimension",
  "id": "sketch.draw.dimensioned",
  "label": "Draw Dimensioned Sketch Geometry",
  "panel": "",
  "params": "command: sketch creation command, params: object, dimensions: object of role to numeric or expression value, or `name = expression` (also `#name = expression`), which defines the user parameter `name` as sketch.dimension does (the reply's `defined` lists the names) (optional with as_drawn or locate), as_drawn?: bool (also dimension every other role of the shape at its size as drawn; a radius or diameter given takes the place of the other, as an edge polygon's side length does its radius, a circle otherwise takes its diameter, and a size the sketch already determines, such as the angle of a line inferred horizontal, is left out), locate?: bool (then place the shape from the sketch origin until nothing of it is left free: horizontal and vertical distances from the origin to its points, centres first, each kept only where it removes freedom, so a shape anchored to the origin or to placed geometry gets none; a point on an axis goes onto that axis instead of a 0 distance; the reply's located lists them); creates geometry and all driving dimensions atomically in one undo step. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)",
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
| 0.61.0 (current) | unchanged | input: modified |
| [0.57.0](../../0.57.0/commands/sketch.draw.dimensioned.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/sketch.draw.dimensioned.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/sketch.draw.dimensioned.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/sketch.draw.dimensioned.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/sketch.draw.dimensioned.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/sketch.draw.dimensioned.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/sketch.draw.dimensioned.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/sketch.draw.dimensioned.md) | unchanged | input: modified, output: modified |
| [0.45.0](../../0.45.0/commands/sketch.draw.dimensioned.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/sketch.draw.dimensioned.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/sketch.draw.dimensioned.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
