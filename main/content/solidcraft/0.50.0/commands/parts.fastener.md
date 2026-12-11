{
  "referenceBackend": "solidcraft",
  "referenceCategory": "parts",
  "referenceKind": "command",
  "referenceVersion": "0.50.0",
  "title": "parts.fastener",
  "type": "reference",
  "url": "/solidcraft/0.50.0/commands/parts.fastener.html"
}

[Registry JSON](../../../../solidcraft/0.50.0/commands/parts.fastener.json) · [Exact engine.describe JSON](../../../../solidcraft/0.50.0/describe/parts.fastener.json)

## Input JSON Schema

Insert a standard part as a new component: seated in holes with a rigid joint each (\`at\`), placed at a point (\`point\`), or at the origin. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` family ` | ` string ` | Yes | The family, as \`parts.library\` lists it: socket\_head\_cap\_screw, button\_head\_cap\_screw, countersunk\_socket\_screw, hex\_bolt, hex\_nut, washer, set\_screw, dowel\_pin, bearing, hex\_bolt\_gost, socket\_head\_cap\_screw\_gost, set\_screw\_gost, hex\_nut\_gost, hex\_nut\_thin\_gost, washer\_gost, washer\_large\_gost, dowel\_pin\_gost, hex\_cap\_screw\_inch, hex\_nut\_inch, washer\_sae or washer\_uss. |  |
| ` size ` | ` string ` | Yes | The size, as \`parts.library\` lists it: \`M6\`, \`608\` for a bearing, \`1/2-13 UNC\` for an inch screw or nut, \`1/2\` for an inch washer. |  |
| ` at ` | [` Point3 `](#input-json-schema-type-point3) \| ` array ` of ([` Point3 `](#input-json-schema-type-point3)) \| ` null ` | No |  |  |
| ` direction ` | [` Point3 `](#input-json-schema-type-point3) \| ` null ` | No | With \`point\`: the direction the part's +Z turns to (default +Z), a non-zero \`\[x, y, z\]\`. |  |
| ` flip ` | ` boolean \| null ` | No | Turn the part over from the way it is placed: with \`at\`, head into the material and shank out of the face; with \`point\`, its +Z against \`direction\` (default false). | default: ` null ` |
| ` length ` | ` number \| null ` | No | For screws, bolts, set screws and pins: the length in mm, inch parts too (default: a standard length near 2.5 diameters). | default: ` null `; maximum: ` 2000 `; exclusiveMinimum: ` 0 ` |
| ` material ` | ` string \| null ` | No | Physical material for the generated solid (default: "Steel"). | default: ` null ` |
| ` name ` | ` string \| null ` | No | The component's name (default: the part's, such as \`Socket Head Cap Screw M6x20\`). | default: ` null ` |
| ` point ` | [` Point3 `](#input-json-schema-type-point3) \| ` null ` | No | Without \`at\`: where the part's origin goes, with no joint. |  |
| ` thread ` | ` string \| null ` | No | For a part with a metric thread: \`cosmetic\` (default: recorded on the face, the body unchanged) or \`modeled\` (cut into the body over the standard's thread length from the tip, the start chamfered; slower, and refused past 80 turns). | default: ` null ` |


### Structure: ` at `

- ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3) \| ` array ` of ([` Point3 `](#input-json-schema-type-point3)): A point on a hole's rim or wall, or a list of them (one per hole, at most 1000): the part seats on each hole's face with a rigid joint.
    - ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
    - ` anyOf 2 ` — ` array ` of ([` Point3 `](#input-json-schema-type-point3)): maxItems: ` 1000 `
        - ` Array item ` — [` Point3 `](#input-json-schema-type-point3)
        - ` Item 1 ` — ` array<not specified> ` & [` Point3 `](#input-json-schema-type-point3)
            - ` allOf 1 ` — ` array<not specified> `
            - ` allOf 2 ` — [` Point3 `](#input-json-schema-type-point3)
- ` anyOf 2 ` — ` null `

### Structure: ` direction `

- ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
- ` anyOf 2 ` — ` null `

### Structure: ` point `

- ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "Point3": {
      "anyOf": [
        {
          "items": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "y": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "z": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            }
          },
          "required": [
            "x",
            "y",
            "z"
          ],
          "type": "object"
        }
      ],
      "description": "A point in mm: [x, y, z] or {\"x\", \"y\", \"z\"}."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Insert a standard part as a new component: seated in holes with a rigid joint each (`at`),\nplaced at a point (`point`), or at the origin. One undo step.",
  "properties": {
    "at": {
      "anyOf": [
        {
          "anyOf": [
            {
              "$ref": "#/$defs/Point3"
            },
            {
              "items": {
                "$ref": "#/$defs/Point3"
              },
              "maxItems": 1000,
              "prefixItems": [
                {
                  "allOf": [
                    {
                      "type": "array"
                    },
                    {
                      "$ref": "#/$defs/Point3"
                    }
                  ]
                }
              ],
              "type": "array"
            }
          ],
          "description": "A point on a hole's rim or wall, or a list of them (one per hole, at most 1000): the part seats on each hole's face with a rigid joint."
        },
        {
          "type": "null"
        }
      ]
    },
    "direction": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point3"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `point`: the direction the part's +Z turns to (default +Z), a non-zero `[x, y, z]`."
    },
    "family": {
      "description": "The family, as `parts.library` lists it: socket_head_cap_screw, button_head_cap_screw,\ncountersunk_socket_screw, hex_bolt, hex_nut, washer, set_screw, dowel_pin, bearing, hex_bolt_gost,\nsocket_head_cap_screw_gost, set_screw_gost, hex_nut_gost, hex_nut_thin_gost, washer_gost,\nwasher_large_gost, dowel_pin_gost, hex_cap_screw_inch, hex_nut_inch, washer_sae or washer_uss.",
      "type": "string"
    },
    "flip": {
      "default": null,
      "description": "Turn the part over from the way it is placed: with `at`, head into the material and shank\nout of the face; with `point`, its +Z against `direction` (default false).",
      "type": [
        "boolean",
        "null"
      ]
    },
    "length": {
      "default": null,
      "description": "For screws, bolts, set screws and pins: the length in mm, inch parts too (default: a standard length near 2.5 diameters).",
      "exclusiveMinimum": 0,
      "maximum": 2000,
      "type": [
        "number",
        "null"
      ]
    },
    "material": {
      "default": null,
      "description": "Physical material for the generated solid (default: \"Steel\").",
      "type": [
        "string",
        "null"
      ]
    },
    "name": {
      "default": null,
      "description": "The component's name (default: the part's, such as `Socket Head Cap Screw M6x20`).",
      "type": [
        "string",
        "null"
      ]
    },
    "point": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point3"
        },
        {
          "type": "null"
        }
      ],
      "description": "Without `at`: where the part's origin goes, with no joint."
    },
    "size": {
      "description": "The size, as `parts.library` lists it: `M6`, `608` for a bearing, `1/2-13 UNC` for an\ninch screw or nut, `1/2` for an inch washer.",
      "type": "string"
    },
    "thread": {
      "default": null,
      "description": "For a part with a metric thread: `cosmetic` (default: recorded on the face, the body\nunchanged) or `modeled` (cut into the body over the standard's thread length from the tip,\nthe start chamfered; slower, and refused past 80 turns).",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "family",
    "size"
  ],
  "title": "PartsInsertParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`parts.insert\` and \`parts.fastener\` return.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes | The new component's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes | The component's name. |  |
| ` occurrence ` | ` integer ` | Yes | Its first occurrence's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` directions ` | ` array ` of (` array ` of (` number `)) | No | The way each placement's head points (its +Z, from the shank's tip toward the head), in world coordinates and in pick order: the direction that was chosen. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` joint ` | ` integer \| null ` | No | With \`at\`: the first hole's joint. | minimum: ` 0 `; format: ` "uint64" ` |
| ` joints ` | ` array \| null ` | No | With \`at\`: a joint per hole, in pick order. |  |
| ` occurrences ` | ` array \| null ` | No | With \`at\`: an occurrence per hole, in pick order. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` thread ` | ` string \| null ` | No | How its thread was made (\`cosmetic\` or \`modeled\`), for a part with a metric thread. |  |


### Structure: ` directions `

- ` Array item ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: format: ` "double" `

### Structure: ` joints `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` occurrences `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `parts.insert` and `parts.fastener` return.",
  "properties": {
    "component": {
      "description": "The new component's id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "directions": {
      "description": "The way each placement's head points (its +Z, from the shank's tip toward the head), in\nworld coordinates and in pick order: the direction that was chosen.",
      "items": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "joint": {
      "description": "With `at`: the first hole's joint.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "joints": {
      "description": "With `at`: a joint per hole, in pick order.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "name": {
      "description": "The component's name.",
      "type": "string"
    },
    "occurrence": {
      "description": "Its first occurrence's id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "occurrences": {
      "description": "With `at`: an occurrence per hole, in pick order.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": [
        "array",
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
    "thread": {
      "description": "How its thread was made (`cosmetic` or `modeled`), for a part with a metric thread.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "component",
    "occurrence",
    "name"
  ],
  "title": "InsertedPart",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
the Insert Part dialog's command (same as parts.insert): family, size, length?, at?|point?+direction? (from the shank's tip toward the head), flip?, name?, material?
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "fastener",
  "id": "parts.fastener",
  "label": "Insert Fastener",
  "panel": "INSERT",
  "params": "the Insert Part dialog's command (same as parts.insert): family, size, length?, at?|point?+direction? (from the shank's tip toward the head), flip?, name?, material?",
  "shortcut": null,
  "tab": "SOLID"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/parts.fastener.md) | metadata changed | input: modified |
| [0.57.0](../../0.57.0/commands/parts.fastener.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/parts.fastener.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/parts.fastener.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/parts.fastener.md) | metadata changed | input: modified, output: modified |
| [0.52.0](../../0.52.0/commands/parts.fastener.md) | unchanged | unchanged |
| 0.50.0 (current) | unchanged | input: modified, output: modified |
| [0.49.0](../../0.49.0/commands/parts.fastener.md) | metadata changed | input: modified |
| [0.48.1](../../0.48.1/commands/parts.fastener.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/parts.fastener.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/parts.fastener.md) | unchanged | input: modified |
| [0.42.0](../../0.42.0/commands/parts.fastener.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
