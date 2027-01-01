{
  "referenceBackend": "solidcraft",
  "referenceCategory": "component",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "component.properties",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/component.properties.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/component.properties.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/component.properties.json)

## Input JSON Schema

Measure a component where its first placement puts it (every placement for the design): material-aware mass and centre of mass in world coordinates, volume, density, and inertia for closed, consistently oriented bodies, with totals and principal moments. Pending moves are included. The design is not changed.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` about ` | [` InertiaAboutParam `](#input-json-schema-type-inertiaaboutparam) \| ` null ` | No | A point or an axis to give the total moment of inertia about too (\`total.inertia\_about\`). |  |
| ` component ` | [` ComponentRef `](#input-json-schema-type-componentref) | No | The component, by id or name. Default: the active component. |  |
| ` descendants ` | ` boolean ` | No | Include the components and placements inside it. Default: \`true\`. |  |


### Structure: ` about `

- ` anyOf 1 ` — [` InertiaAboutParam `](#input-json-schema-type-inertiaaboutparam)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type AxisLine

` string ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object `

An axis: X, Y or Z (any case), a construction axis's name (the plane follows it as it moves), \{"origin"?: \[x, y, z\] of numbers in mm or length expressions such as "r - 2 mm" (default: the origin; the plane follows the expressions as the parameters change), "dir": \[x, y, z\] that isn't zero\}, a construction or origin axis as saved (\{"type": "axis", "feature"\} or \{"type": "datum", …\}), or a straight or circular edge, or a cylinder, cone or torus face, of a body (\{"edge": \[x, y, z\]\} or \{"face": \[x, y, z\]\}, a point on it, or as saved: \{"type": "edge" or "face", "at", "name"?\}), whose axis the plane follows as the model changes.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` object `
    - ` dir ` — [` Direction3 `](#input-json-schema-type-direction3) (required in this object)
    - ` origin ` — [` PointExpr3 `](#input-json-schema-type-pointexpr3)
- ` anyOf 3 ` — ` object `
    - ` face ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
- ` anyOf 4 ` — ` object `
    - ` edge ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
- ` anyOf 5 ` — ` object `
    - ` type ` — ` enum ` (required in this object): enum: ` ["edge", "face"] `
- ` anyOf 6 ` — ` object `
    - ` type ` — ` enum ` (required in this object): enum: ` ["axis", "datum"] `

#### Input JSON Schema type ComponentRef

` number \| string `

A component's id (a number) or its name.


#### Input JSON Schema type Direction3

` array ` of (` number `) \| ` object `

A direction: \[x, y, z\] or \{"x", "y", "z"\}. Only which way it points counts, so it has no unit.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type InertiaAboutParam

[` Point3 `](#input-json-schema-type-point3) \| ` object ` \| ` object `

A point in mm, \{"point": …\} or \{"axis": …\}. A picked vertex, edge or face is a point on it in world mm; \`body\` beside it, the body's name as the view shows it ("Block (Block:2)"), says which placement of a part is meant.

- ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
- ` anyOf 2 ` — ` object `
    - ` axis ` — [` PatternAxis `](#input-json-schema-type-patternaxis) (required in this object)
- ` anyOf 3 ` — ` object `
    - ` point ` — [` Point3 `](#input-json-schema-type-point3) \| ` string ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` (required in this object): A vertex (\{"vertex": \[x, y, z\]\}, or as saved), a construction point (\{"construct\_point": name\}, its name, or as saved), a component origin's point, or a point in mm.
        - ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
        - ` anyOf 2 ` — ` string `
        - ` anyOf 3 ` — ` object `
            - ` vertex ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
        - ` anyOf 4 ` — ` object `
            - ` point ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
        - ` anyOf 5 ` — ` object `
            - ` construct_point ` — ` string ` (required in this object)
        - ` anyOf 6 ` — ` object `
            - ` type ` — ` enum ` (required in this object): enum: ` ["point", "origin", "vertex", "construct_point", "datum"] `

#### Input JSON Schema type LengthExpr

` number ` \| ` string `

A length: a number in the design's length unit, or an expression such as "w / 2" or "30 mm".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type PatternAxis

[` AxisLine `](#input-json-schema-type-axisline) \| ` object ` \| ` object `

An axis as AxisLine reads it, or a line of a sketch (\{"sketch": id or name, "curve": its id\}, or as saved: \{"type": "sketch\_curve", "sketch", "curve"\}), which the pattern follows as the sketch changes.

- ` anyOf 1 ` — [` AxisLine `](#input-json-schema-type-axisline)
- ` anyOf 2 ` — ` object `
    - ` curve ` — ` string ` (required in this object)
    - ` sketch ` — [` SketchRef `](#input-json-schema-type-sketchref) (required in this object)
- ` anyOf 3 ` — ` object `
    - ` type ` — ` enum ` (required in this object): enum: ` ["sketch_curve"] `

#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type PointExpr3

` array ` of ([` LengthExpr `](#input-json-schema-type-lengthexpr)) \| ` object `

A point: \[x, y, z\] or \{"x", "y", "z"\}, each a number in mm or a length expression.

- ` anyOf 1 ` — ` array ` of ([` LengthExpr `](#input-json-schema-type-lengthexpr)): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` object `
    - ` x ` — [` LengthExpr `](#input-json-schema-type-lengthexpr) (required in this object)
    - ` y ` — [` LengthExpr `](#input-json-schema-type-lengthexpr) (required in this object)
    - ` z ` — [` LengthExpr `](#input-json-schema-type-lengthexpr) (required in this object)

#### Input JSON Schema type SketchRef

` number \| string `

A sketch's feature id (a number) or its name.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "AxisLine": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "not": {
            "anyOf": [
              {
                "required": [
                  "edge"
                ]
              },
              {
                "required": [
                  "face"
                ]
              },
              {
                "properties": {
                  "type": {
                    "enum": [
                      "edge",
                      "face"
                    ]
                  }
                },
                "required": [
                  "type"
                ]
              }
            ]
          },
          "properties": {
            "dir": {
              "$ref": "#/$defs/Direction3"
            },
            "origin": {
              "$ref": "#/$defs/PointExpr3"
            }
          },
          "required": [
            "dir"
          ],
          "type": "object"
        },
        {
          "not": {
            "required": [
              "type"
            ]
          },
          "properties": {
            "face": {
              "$ref": "#/$defs/Point3"
            }
          },
          "required": [
            "face"
          ],
          "type": "object"
        },
        {
          "not": {
            "required": [
              "type"
            ]
          },
          "properties": {
            "edge": {
              "$ref": "#/$defs/Point3"
            }
          },
          "required": [
            "edge"
          ],
          "type": "object"
        },
        {
          "properties": {
            "type": {
              "enum": [
                "edge",
                "face"
              ]
            }
          },
          "required": [
            "type"
          ],
          "type": "object"
        },
        {
          "properties": {
            "type": {
              "enum": [
                "axis",
                "datum"
              ]
            }
          },
          "required": [
            "type"
          ],
          "type": "object"
        }
      ],
      "description": "An axis: X, Y or Z (any case), a construction axis's name (the plane follows it as it moves), {\"origin\"?: [x, y, z] of numbers in mm or length expressions such as \"r - 2 mm\" (default: the origin; the plane follows the expressions as the parameters change), \"dir\": [x, y, z] that isn't zero}, a construction or origin axis as saved ({\"type\": \"axis\", \"feature\"} or {\"type\": \"datum\", …}), or a straight or circular edge, or a cylinder, cone or torus face, of a body ({\"edge\": [x, y, z]} or {\"face\": [x, y, z]}, a point on it, or as saved: {\"type\": \"edge\" or \"face\", \"at\", \"name\"?}), whose axis the plane follows as the model changes."
    },
    "ComponentRef": {
      "description": "A component's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    },
    "Direction3": {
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
      "description": "A direction: [x, y, z] or {\"x\", \"y\", \"z\"}. Only which way it points counts, so it has no unit."
    },
    "InertiaAboutParam": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point3"
        },
        {
          "additionalProperties": false,
          "properties": {
            "axis": {
              "$ref": "#/$defs/PatternAxis"
            }
          },
          "required": [
            "axis"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "point": {
              "anyOf": [
                {
                  "$ref": "#/$defs/Point3"
                },
                {
                  "type": "string"
                },
                {
                  "not": {
                    "required": [
                      "type"
                    ]
                  },
                  "properties": {
                    "vertex": {
                      "$ref": "#/$defs/Point3"
                    }
                  },
                  "required": [
                    "vertex"
                  ],
                  "type": "object"
                },
                {
                  "not": {
                    "required": [
                      "type"
                    ]
                  },
                  "properties": {
                    "point": {
                      "$ref": "#/$defs/Point3"
                    }
                  },
                  "required": [
                    "point"
                  ],
                  "type": "object"
                },
                {
                  "not": {
                    "required": [
                      "type"
                    ]
                  },
                  "properties": {
                    "construct_point": {
                      "type": "string"
                    }
                  },
                  "required": [
                    "construct_point"
                  ],
                  "type": "object"
                },
                {
                  "properties": {
                    "type": {
                      "enum": [
                        "point",
                        "origin",
                        "vertex",
                        "construct_point",
                        "datum"
                      ]
                    }
                  },
                  "required": [
                    "type"
                  ],
                  "type": "object"
                }
              ],
              "description": "A vertex ({\"vertex\": [x, y, z]}, or as saved), a construction point ({\"construct_point\": name}, its name, or as saved), a component origin's point, or a point in mm."
            }
          },
          "required": [
            "point"
          ],
          "type": "object"
        }
      ],
      "description": "A point in mm, {\"point\": …} or {\"axis\": …}. A picked vertex, edge or face is a point on it in world mm; `body` beside it, the body's name as the view shows it (\"Block (Block:2)\"), says which placement of a part is meant."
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
    },
    "PatternAxis": {
      "anyOf": [
        {
          "$ref": "#/$defs/AxisLine"
        },
        {
          "not": {
            "anyOf": [
              {
                "required": [
                  "type"
                ]
              },
              {
                "required": [
                  "edge"
                ]
              },
              {
                "required": [
                  "face"
                ]
              },
              {
                "properties": {
                  "vertex": {
                    "$ref": "#/$defs/Point3"
                  }
                },
                "required": [
                  "vertex"
                ]
              },
              {
                "properties": {
                  "point": {
                    "type": "string"
                  }
                },
                "required": [
                  "point"
                ]
              }
            ]
          },
          "properties": {
            "curve": {
              "type": "string"
            },
            "sketch": {
              "$ref": "#/$defs/SketchRef"
            }
          },
          "required": [
            "sketch",
            "curve"
          ],
          "type": "object"
        },
        {
          "properties": {
            "type": {
              "enum": [
                "sketch_curve"
              ]
            }
          },
          "required": [
            "type"
          ],
          "type": "object"
        }
      ],
      "description": "An axis as AxisLine reads it, or a line of a sketch ({\"sketch\": id or name, \"curve\": its id}, or as saved: {\"type\": \"sketch_curve\", \"sketch\", \"curve\"}), which the pattern follows as the sketch changes."
    },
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
    },
    "PointExpr3": {
      "anyOf": [
        {
          "items": {
            "$ref": "#/$defs/LengthExpr"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "$ref": "#/$defs/LengthExpr"
            },
            "y": {
              "$ref": "#/$defs/LengthExpr"
            },
            "z": {
              "$ref": "#/$defs/LengthExpr"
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
      "description": "A point: [x, y, z] or {\"x\", \"y\", \"z\"}, each a number in mm or a length expression."
    },
    "SketchRef": {
      "description": "A sketch's feature id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Measure a component where its first placement puts it (every placement for the design):\nmaterial-aware mass and centre of mass in world coordinates, volume, density, and inertia\nfor closed, consistently oriented bodies, with totals and principal moments. Pending moves\nare included. The design is not changed.",
  "properties": {
    "about": {
      "anyOf": [
        {
          "$ref": "#/$defs/InertiaAboutParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "A point or an axis to give the total moment of inertia about too (`total.inertia_about`)."
    },
    "component": {
      "$ref": "#/$defs/ComponentRef",
      "description": "The component, by id or name. Default: the active component."
    },
    "descendants": {
      "description": "Include the components and placements inside it. Default: `true`.",
      "type": "boolean"
    }
  },
  "title": "PropertiesParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`component.properties\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of ([` BodyProperties `](#output-json-schema-type-bodyproperties)) | Yes | The bodies measured. A body that could not be measured (a degenerate or zero-volume body: "nonpositive mass or volume") is not listed: \`unmeasured\_bodies\` and \`warnings\` name it. |  |
| ` body_count ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` component ` | ` integer ` | Yes | The component, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` coordinate_frame ` | ` string ` | Yes | Always \`world\`. |  |
| ` descendants ` | ` boolean ` | Yes | Whether what is inside the placement is included. |  |
| ` name ` | ` string ` | Yes |  |  |
| ` path ` | ` array ` of (` integer `) | Yes | The placement measured, as occurrence ids from the top; empty for the design. |  |
| ` placement_count ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` total ` | [` TotalProperties `](#output-json-schema-type-totalproperties) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` physical_override ` | [` PhysicalOverrideSaved `](#output-json-schema-type-physicaloverridesaved) \| ` null ` | No | What robot exports use instead of the measured values (\`component.physical\_override\`), when one is saved. |  |
| ` unmeasured_bodies ` | ` array ` of (` string `) | No | The bodies left out of every figure because the kernel could not measure them (not counted in \`total.open\_bodies\_skipped\`). Omitted when there are none. |  |
| ` warnings ` | ` array ` of (` string `) | No | What was left out and why, one line per body that could not be measured. Omitted when every body measured. |  |


### Structure: ` bodies `

- ` Array item ` — [` BodyProperties `](#output-json-schema-type-bodyproperties)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` path `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` physical_override `

- ` anyOf 1 ` — [` PhysicalOverrideSaved `](#output-json-schema-type-physicaloverridesaved)
- ` anyOf 2 ` — ` null `

### Structure: ` unmeasured_bodies `

- ` Array item ` — ` string `

### Structure: ` warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type AboutAxis

` object `

The line \`about\` named, in world coordinates.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` direction ` | ` array ` of (` number `) | Yes | A unit vector along it. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` origin ` | ` array ` of (` number `) | Yes | A point on it, in mm. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type BodyProperties

` object `

One body's measurements at one placement. Volume, density, mass, centre of mass and inertia are null for a body that is not closed.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` area_mm2 ` | ` number ` | Yes |  | format: ` "double" ` |
| ` bbox ` | [` BoundingBox `](#output-json-schema-type-boundingbox) | Yes |  |  |
| ` center_of_mass ` | ` array \| null ` | Yes | Its centre of mass, in world coordinates (mm). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` closed ` | ` boolean ` | Yes | Whether it is closed and consistently oriented. |  |
| ` component ` | ` integer ` | Yes | The component it belongs to, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` density_g_cm3 ` | ` number \| null ` | Yes |  | format: ` "double" ` |
| ` inertia_g_mm2 ` | ` array \| null ` | Yes | The inertia tensor about its centre of mass, in world axes (g·mm²). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` mass_g ` | ` number \| null ` | Yes |  | format: ` "double" ` |
| ` material ` | ` string ` | Yes | Its material's name. |  |
| ` name ` | ` string ` | Yes |  |  |
| ` path ` | ` array ` of (` integer `) | Yes | The placement it is measured at, as occurrence ids from the top. |  |
| ` volume_mm3 ` | ` number \| null ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type BoundingBox

` object `

A body's box, in world coordinates (mm).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` max ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` min ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type InertiaAbout

` object ` \| ` object `

The inertia about the point or the axis \`about\` asked for.

- ` anyOf 1 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` inertia_g_mm2 ` — ` array \| null ` (required in this object): The total inertia tensor about it, in world axes (g·mm²); null when it is not known. minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
            - ` Array item ` — ` number `: format: ` "double" `
    - ` point ` — ` array ` of (` number `) (required in this object): The point, in mm. minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `: format: ` "double" `
- ` anyOf 2 ` — ` object `
    - ` axis ` — [` AboutAxis `](#output-json-schema-type-aboutaxis) (required in this object)
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` moment_g_mm2 ` — ` number \| null ` (required in this object): The total moment of inertia about it (g·mm²), the same whichever way it points; null when it is not known. format: ` "double" `
    - ` radius_of_gyration_mm ` — ` number \| null ` (required in this object): How far from it the whole mass would sit for the same moment: √(moment / mass), in mm. format: ` "double" `

#### Output JSON Schema type PhysicalOverrideSaved

` object `

A component's saved physical override (\`component.physical\_override\`).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` mass ` | ` number ` | Yes | The mass, in kg. | format: ` "double" ` |
| ` com ` | ` array \| null ` | No | The centre of mass in the component's frame, in mm; left out for the measured one. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` inertia ` | ` array \| null ` | No | The inertia \[xx, yy, zz, xy, xz, yz\] about the centre of mass along the component's axes, in kg m²; left out for the measured one scaled to the mass. | minItems: ` 6 `; maxItems: ` 6 ` |


#### Output JSON Schema type TotalProperties

` object `

The totals of a physical-properties measurement, over the closed bodies unless said.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` area_mm2 ` | ` number ` | Yes | The area of all bodies, closed or not. | format: ` "double" ` |
| ` bbox ` | [` BoundingBox `](#output-json-schema-type-boundingbox) \| ` null ` | Yes | The box around all bodies; null when there are none. |  |
| ` center_of_mass ` | ` array \| null ` | Yes | The centre of mass (mm); null when the mass is zero. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` edges ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` faces ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` first_moment_g_mm ` | ` array ` of (` number `) | Yes | Mass times centre of mass (g·mm). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` inertia_g_mm2 ` | ` array \| null ` | Yes | The inertia tensor about the centre of mass, in world axes (g·mm²); null when it is not known. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` mass_g ` | ` number ` | Yes |  | format: ` "double" ` |
| ` open_bodies_skipped ` | ` integer ` | Yes | How many open bodies are left out of the volume and mass totals. | minimum: ` 0 `; format: ` "uint" ` |
| ` principal_axes ` | ` array \| null ` | Yes | The principal axes: unit vectors, right-handed. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` principal_moments_g_mm2 ` | ` array \| null ` | Yes | The principal moments, smallest first (g·mm²). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` vertices ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` volume_mm3 ` | ` number ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` inertia_about ` | [` InertiaAbout `](#output-json-schema-type-inertiaabout) \| ` null ` | No | With \`about\`: the inertia about that point or axis. |  |
| ` inertia_omitted_bodies ` | ` array ` of (` string `) | No | The closed bodies whose inertia is unknown; omitted when there are none. |  |
| ` partial_inertia_g_mm2 ` | ` array \| null ` | No | Present only when \`inertia\_g\_mm2\` is null because some closed bodies' meshes do not close (\`inertia\_omitted\_bodies\` names them): the tensor of the closed bodies whose inertia is known, in world axes (g·mm²), about the same point as \`inertia\_g\_mm2\` would be (the centre of mass of ALL the closed bodies, the omitted ones included). The full tensor is this one plus the omitted bodies' own terms about that point. Never a substitute for the inertia. | minItems: ` 3 `; maxItems: ` 3 ` |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "AboutAxis": {
      "description": "The line `about` named, in world coordinates.",
      "properties": {
        "direction": {
          "description": "A unit vector along it.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "origin": {
          "description": "A point on it, in mm.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      },
      "required": [
        "origin",
        "direction"
      ],
      "type": "object"
    },
    "BodyProperties": {
      "description": "One body's measurements at one placement. Volume, density, mass, centre of mass and inertia\nare null for a body that is not closed.",
      "properties": {
        "area_mm2": {
          "format": "double",
          "type": "number"
        },
        "bbox": {
          "$ref": "#/$defs/BoundingBox"
        },
        "center_of_mass": {
          "description": "Its centre of mass, in world coordinates (mm).",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "closed": {
          "description": "Whether it is closed and consistently oriented.",
          "type": "boolean"
        },
        "component": {
          "description": "The component it belongs to, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "density_g_cm3": {
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "inertia_g_mm2": {
          "description": "The inertia tensor about its centre of mass, in world axes (g·mm²).",
          "items": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "mass_g": {
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "material": {
          "description": "Its material's name.",
          "type": "string"
        },
        "name": {
          "type": "string"
        },
        "path": {
          "description": "The placement it is measured at, as occurrence ids from the top.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "volume_mm3": {
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        }
      },
      "required": [
        "name",
        "component",
        "path",
        "material",
        "closed",
        "density_g_cm3",
        "mass_g",
        "volume_mm3",
        "area_mm2",
        "center_of_mass",
        "inertia_g_mm2",
        "bbox"
      ],
      "type": "object"
    },
    "BoundingBox": {
      "description": "A body's box, in world coordinates (mm).",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "max": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "min": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      },
      "required": [
        "min",
        "max"
      ],
      "type": "object"
    },
    "InertiaAbout": {
      "anyOf": [
        {
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "inertia_g_mm2": {
              "description": "The total inertia tensor about it, in world axes (g·mm²); null when it is not known.",
              "items": {
                "items": {
                  "format": "double",
                  "type": "number"
                },
                "maxItems": 3,
                "minItems": 3,
                "type": "array"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": [
                "array",
                "null"
              ]
            },
            "point": {
              "description": "The point, in mm.",
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            }
          },
          "required": [
            "point",
            "inertia_g_mm2"
          ],
          "type": "object"
        },
        {
          "properties": {
            "axis": {
              "$ref": "#/$defs/AboutAxis"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "moment_g_mm2": {
              "description": "The total moment of inertia about it (g·mm²), the same whichever way it points; null\nwhen it is not known.",
              "format": "double",
              "type": [
                "number",
                "null"
              ]
            },
            "radius_of_gyration_mm": {
              "description": "How far from it the whole mass would sit for the same moment: √(moment / mass), in mm.",
              "format": "double",
              "type": [
                "number",
                "null"
              ]
            }
          },
          "required": [
            "axis",
            "moment_g_mm2",
            "radius_of_gyration_mm"
          ],
          "type": "object"
        }
      ],
      "description": "The inertia about the point or the axis `about` asked for."
    },
    "PhysicalOverrideSaved": {
      "description": "A component's saved physical override (`component.physical_override`).",
      "properties": {
        "com": {
          "description": "The centre of mass in the component's frame, in mm; left out for the measured one.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "inertia": {
          "description": "The inertia [xx, yy, zz, xy, xz, yz] about the centre of mass along the component's axes,\nin kg m²; left out for the measured one scaled to the mass.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 6,
          "minItems": 6,
          "type": [
            "array",
            "null"
          ]
        },
        "mass": {
          "description": "The mass, in kg.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "mass"
      ],
      "type": "object"
    },
    "TotalProperties": {
      "description": "The totals of a physical-properties measurement, over the closed bodies unless said.",
      "properties": {
        "area_mm2": {
          "description": "The area of all bodies, closed or not.",
          "format": "double",
          "type": "number"
        },
        "bbox": {
          "anyOf": [
            {
              "$ref": "#/$defs/BoundingBox"
            },
            {
              "type": "null"
            }
          ],
          "description": "The box around all bodies; null when there are none."
        },
        "center_of_mass": {
          "description": "The centre of mass (mm); null when the mass is zero.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "edges": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "faces": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "first_moment_g_mm": {
          "description": "Mass times centre of mass (g·mm).",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "inertia_about": {
          "anyOf": [
            {
              "$ref": "#/$defs/InertiaAbout"
            },
            {
              "type": "null"
            }
          ],
          "description": "With `about`: the inertia about that point or axis."
        },
        "inertia_g_mm2": {
          "description": "The inertia tensor about the centre of mass, in world axes (g·mm²); null when it is not known.",
          "items": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "inertia_omitted_bodies": {
          "description": "The closed bodies whose inertia is unknown; omitted when there are none.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "mass_g": {
          "format": "double",
          "type": "number"
        },
        "open_bodies_skipped": {
          "description": "How many open bodies are left out of the volume and mass totals.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "partial_inertia_g_mm2": {
          "description": "Present only when `inertia_g_mm2` is null because some closed bodies' meshes do not close\n(`inertia_omitted_bodies` names them): the tensor of the closed bodies whose inertia is\nknown, in world axes (g·mm²), about the same point as `inertia_g_mm2` would be (the centre\nof mass of ALL the closed bodies, the omitted ones included). The full tensor is this one\nplus the omitted bodies' own terms about that point. Never a substitute for the inertia.",
          "items": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "principal_axes": {
          "description": "The principal axes: unit vectors, right-handed.",
          "items": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "principal_moments_g_mm2": {
          "description": "The principal moments, smallest first (g·mm²).",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "vertices": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "volume_mm3": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "open_bodies_skipped",
        "volume_mm3",
        "area_mm2",
        "mass_g",
        "center_of_mass",
        "first_moment_g_mm",
        "inertia_g_mm2",
        "principal_moments_g_mm2",
        "principal_axes",
        "bbox",
        "faces",
        "edges",
        "vertices"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `component.properties` returns.",
  "properties": {
    "bodies": {
      "description": "The bodies measured. A body that could not be measured (a degenerate or zero-volume\nbody: \"nonpositive mass or volume\") is not listed: `unmeasured_bodies` and `warnings`\nname it.",
      "items": {
        "$ref": "#/$defs/BodyProperties"
      },
      "type": "array"
    },
    "body_count": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "component": {
      "description": "The component, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "coordinate_frame": {
      "description": "Always `world`.",
      "type": "string"
    },
    "descendants": {
      "description": "Whether what is inside the placement is included.",
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "name": {
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "path": {
      "description": "The placement measured, as occurrence ids from the top; empty for the design.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "physical_override": {
      "anyOf": [
        {
          "$ref": "#/$defs/PhysicalOverrideSaved"
        },
        {
          "type": "null"
        }
      ],
      "description": "What robot exports use instead of the measured values (`component.physical_override`),\nwhen one is saved."
    },
    "placement_count": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "total": {
      "$ref": "#/$defs/TotalProperties"
    },
    "unmeasured_bodies": {
      "description": "The bodies left out of every figure because the kernel could not measure them (not\ncounted in `total.open_bodies_skipped`). Omitted when there are none.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "warnings": {
      "description": "What was left out and why, one line per body that could not be measured. Omitted when\nevery body measured.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "component",
    "name",
    "path",
    "coordinate_frame",
    "descendants",
    "placement_count",
    "body_count",
    "bodies",
    "total"
  ],
  "title": "PropertiesResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
component?: id or name (default active); descendants?: bool (default true); about?: [x, y, z] | {point} | {axis} (what to give the moment of inertia about too: a point in mm; point: {vertex: [x, y, z]} or a construction point's name; axis: {edge: [x, y, z]} (straight or circular), {face: [x, y, z]} (cylinder, cone or torus), X, Y, Z, a construction axis's name, {sketch, curve} (a sketch line) or {origin?, dir}. A pick is a point on it in world mm, and body beside it, the body's name as the view shows it such as `Block (Block:2)`, says which placement of a part is meant; one that finds nothing, or an edge with no axis, is refused with the reason); measures the first placement, or all placements for root, including pending moves; material-aware mass and center of mass in world coordinates; volume, density, mass, center of mass and inertia_g_mm2 (the inertia tensor about the body's center of mass, world axes, integrated on its exact surfaces; a mesh body's from its triangles) only for closed, consistently oriented bodies; total.open_bodies_skipped counts open bodies excluded from volume/mass totals; a body the kernel cannot measure (degenerate or zero volume) is left out and named in unmeasured_bodies and warnings; when a closed body's inertia is unknown (a mesh body whose mesh does not close, or a failed exact integration, named in warnings), total.inertia_g_mm2 stays null and total.partial_inertia_g_mm2 (the other bodies, about the same centre) and total.inertia_omitted_bodies appear; total.first_moment_g_mm (mass × center of mass), inertia_g_mm2 about the total center of mass, principal_moments_g_mm2 (smallest first) and principal_axes (unit, right-handed); with about, total.inertia_about: {point, inertia_g_mm2} (the tensor about the point, world axes) or {axis: {origin, direction}, moment_g_mm2, radius_of_gyration_mm} (one moment about the line, the same either way along it); while total.inertia_g_mm2 is null, its inertia_g_mm2, or its moment_g_mm2 and radius_of_gyration_mm, are null too. A placement inside it that counts as a reference (its occurrence's bom_type, else its component's) adds nothing, nor does anything inside that; the placement measured counts whatever its type
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "mass_properties",
  "id": "component.properties",
  "label": "Component Physical Properties",
  "panel": "",
  "params": "component?: id or name (default active); descendants?: bool (default true); about?: [x, y, z] | {point} | {axis} (what to give the moment of inertia about too: a point in mm; point: {vertex: [x, y, z]} or a construction point's name; axis: {edge: [x, y, z]} (straight or circular), {face: [x, y, z]} (cylinder, cone or torus), X, Y, Z, a construction axis's name, {sketch, curve} (a sketch line) or {origin?, dir}. A pick is a point on it in world mm, and body beside it, the body's name as the view shows it such as `Block (Block:2)`, says which placement of a part is meant; one that finds nothing, or an edge with no axis, is refused with the reason); measures the first placement, or all placements for root, including pending moves; material-aware mass and center of mass in world coordinates; volume, density, mass, center of mass and inertia_g_mm2 (the inertia tensor about the body's center of mass, world axes, integrated on its exact surfaces; a mesh body's from its triangles) only for closed, consistently oriented bodies; total.open_bodies_skipped counts open bodies excluded from volume/mass totals; a body the kernel cannot measure (degenerate or zero volume) is left out and named in unmeasured_bodies and warnings; when a closed body's inertia is unknown (a mesh body whose mesh does not close, or a failed exact integration, named in warnings), total.inertia_g_mm2 stays null and total.partial_inertia_g_mm2 (the other bodies, about the same centre) and total.inertia_omitted_bodies appear; total.first_moment_g_mm (mass × center of mass), inertia_g_mm2 about the total center of mass, principal_moments_g_mm2 (smallest first) and principal_axes (unit, right-handed); with about, total.inertia_about: {point, inertia_g_mm2} (the tensor about the point, world axes) or {axis: {origin, direction}, moment_g_mm2, radius_of_gyration_mm} (one moment about the line, the same either way along it); while total.inertia_g_mm2 is null, its inertia_g_mm2, or its moment_g_mm2 and radius_of_gyration_mm, are null too. A placement inside it that counts as a reference (its occurrence's bom_type, else its component's) adds nothing, nor does anything inside that; the placement measured counts whatever its type",
  "ribbon": [
    {
      "group": "Measure",
      "in_menu": false,
      "label": "Properties",
      "tab": "Inspect"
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
| 0.75.0 | metadata changed | input: modified, output: modified |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | metadata changed | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | metadata changed | output: modified |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | output: modified |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | metadata changed | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
