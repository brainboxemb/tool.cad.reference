{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "inspect.terminals",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/inspect.terminals.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/inspect.terminals.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/inspect.terminals.json)

## Input JSON Schema

\`inspect.terminals\`: the pads, pins and sockets of bodies, found on their exact faces.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies to look at, by name (default: every solid body). |  |
| ` max_area ` | ` number \| null ` | No | The largest flat face that counts, in mm² (default 25): a terminal is small; a part's own faces are larger. | default: ` null `; maximum: ` 1000000.0 `; exclusiveMinimum: ` 0 ` |
| ` max_diameter ` | ` number \| null ` | No | The widest round pin or socket that counts, in mm (default 5). | default: ` null `; maximum: ` 1000.0 `; exclusiveMinimum: ` 0 ` |


### Structure: ` bodies `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type StringList

` string ` \| ` array ` of (` string `)

A name, or a list of names.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "StringList": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "items": {
            "type": "string"
          },
          "maxItems": 10000,
          "type": "array"
        }
      ],
      "description": "A name, or a list of names."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`inspect.terminals`: the pads, pins and sockets of bodies, found on their exact faces.",
  "properties": {
    "bodies": {
      "anyOf": [
        {
          "$ref": "#/$defs/StringList"
        },
        {
          "type": "null"
        }
      ],
      "description": "The bodies to look at, by name (default: every solid body)."
    },
    "max_area": {
      "default": null,
      "description": "The largest flat face that counts, in mm² (default 25): a terminal is small; a part's\nown faces are larger.",
      "exclusiveMinimum": 0,
      "maximum": 1000000.0,
      "type": [
        "number",
        "null"
      ]
    },
    "max_diameter": {
      "default": null,
      "description": "The widest round pin or socket that counts, in mm (default 5).",
      "exclusiveMinimum": 0,
      "maximum": 1000.0,
      "type": [
        "number",
        "null"
      ]
    }
  },
  "title": "TerminalsParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`inspect.terminals\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of ([` BodyTerminals `](#output-json-schema-type-bodyterminals)) | Yes | Each body read that has a terminal, in the design's body order. |  |
| ` max_area_mm2 ` | ` number ` | Yes | The largest flat face that counted, mm². | format: ` "double" ` |
| ` max_diameter_mm ` | ` number ` | Yes | The widest round pin or socket that counted, mm. | format: ` "double" ` |
| ` unchecked ` | ` array ` of ([` TerminalsUnchecked `](#output-json-schema-type-terminalsunchecked)) | Yes | Bodies not read: mesh bodies, which have no exact faces, and bodies the kernel refused. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` bodies `

- ` Array item ` — [` BodyTerminals `](#output-json-schema-type-bodyterminals)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` unchecked `

- ` Array item ` — [` TerminalsUnchecked `](#output-json-schema-type-terminalsunchecked)

### Referenced types

#### Output JSON Schema type BodyTerminals

` object `

One body's terminals.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes |  |  |
| ` floors ` | ` array ` of ([` TerminalFace `](#output-json-schema-type-terminalface)) | Yes | Flat faces bounded by concave edges only, smallest first. |  |
| ` pins ` | ` array ` of ([` RoundTerminal `](#output-json-schema-type-roundterminal)) | Yes | Whole round bosses no wider than \`max\_diameter\`. |  |
| ` sockets ` | ` array ` of ([` RoundTerminal `](#output-json-schema-type-roundterminal)) | Yes | Whole round holes no wider than \`max\_diameter\`. |  |
| ` tips ` | ` array ` of ([` TerminalFace `](#output-json-schema-type-terminalface)) | Yes | Flat faces bounded by convex edges only, smallest first. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type RoundTerminal

` object `

A whole round pin (a boss) or socket (a hole) of the body.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` axis ` | ` array ` of (` number `) | Yes | Its unit axis. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` faces ` | ` array ` of (` integer `) | Yes | Its faces, by index on the body. |  |
| ` length_mm ` | ` number ` | Yes | Its length along the axis, mm. | format: ` "double" ` |
| ` origin ` | ` array ` of (` number `) | Yes | The point on its axis at its lower end along \`axis\`, world mm. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` radius_mm ` | ` number ` | Yes | Its radius, mm. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type TerminalFace

` object `

A flat terminal face: a tip (bounded by convex edges only: a pad's top, a pin's end) or a floor (concave edges only: a socket's or a pocket's floor).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` area_mm2 ` | ` number ` | Yes | The face's area, mm². | format: ` "double" ` |
| ` center ` | ` array ` of (` number `) | Yes | The face's centre (the centroid of its area), world mm: where a wire or a probe goes. On an L-shaped or ring-shaped face it can lie outside the face; \`point\_inside\` never does. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` face ` | ` integer ` | Yes | The face, by its index on the body (\`model.faces\`). | minimum: ` 0 `; format: ` "uint" ` |
| ` normal ` | ` array ` of (` number `) | Yes | The face's outward unit normal: the way a wire or a plug comes to it. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` point_inside ` | ` array ` of (` number `) | Yes | A point inside the face, world mm: anywhere in it, often near an edge. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type TerminalsUnchecked

` object `

A body that was not read, and why.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes |  |  |
| ` reason ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "BodyTerminals": {
      "description": "One body's terminals.",
      "properties": {
        "body": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "floors": {
          "description": "Flat faces bounded by concave edges only, smallest first.",
          "items": {
            "$ref": "#/$defs/TerminalFace"
          },
          "type": "array"
        },
        "pins": {
          "description": "Whole round bosses no wider than `max_diameter`.",
          "items": {
            "$ref": "#/$defs/RoundTerminal"
          },
          "type": "array"
        },
        "sockets": {
          "description": "Whole round holes no wider than `max_diameter`.",
          "items": {
            "$ref": "#/$defs/RoundTerminal"
          },
          "type": "array"
        },
        "tips": {
          "description": "Flat faces bounded by convex edges only, smallest first.",
          "items": {
            "$ref": "#/$defs/TerminalFace"
          },
          "type": "array"
        }
      },
      "required": [
        "body",
        "tips",
        "floors",
        "pins",
        "sockets"
      ],
      "type": "object"
    },
    "RoundTerminal": {
      "description": "A whole round pin (a boss) or socket (a hole) of the body.",
      "properties": {
        "axis": {
          "description": "Its unit axis.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "faces": {
          "description": "Its faces, by index on the body.",
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "length_mm": {
          "description": "Its length along the axis, mm.",
          "format": "double",
          "type": "number"
        },
        "origin": {
          "description": "The point on its axis at its lower end along `axis`, world mm.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "radius_mm": {
          "description": "Its radius, mm.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "faces",
        "origin",
        "axis",
        "radius_mm",
        "length_mm"
      ],
      "type": "object"
    },
    "TerminalFace": {
      "description": "A flat terminal face: a tip (bounded by convex edges only: a pad's top, a pin's end) or a\nfloor (concave edges only: a socket's or a pocket's floor).",
      "properties": {
        "area_mm2": {
          "description": "The face's area, mm².",
          "format": "double",
          "type": "number"
        },
        "center": {
          "description": "The face's centre (the centroid of its area), world mm: where a wire or a probe goes. On an\nL-shaped or ring-shaped face it can lie outside the face; `point_inside` never does.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "face": {
          "description": "The face, by its index on the body (`model.faces`).",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "normal": {
          "description": "The face's outward unit normal: the way a wire or a plug comes to it.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "point_inside": {
          "description": "A point inside the face, world mm: anywhere in it, often near an edge.",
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
        "face",
        "center",
        "point_inside",
        "normal",
        "area_mm2"
      ],
      "type": "object"
    },
    "TerminalsUnchecked": {
      "description": "A body that was not read, and why.",
      "properties": {
        "body": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "reason": {
          "type": "string"
        }
      },
      "required": [
        "body",
        "reason"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `inspect.terminals` returns.",
  "properties": {
    "bodies": {
      "description": "Each body read that has a terminal, in the design's body order.",
      "items": {
        "$ref": "#/$defs/BodyTerminals"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "max_area_mm2": {
      "description": "The largest flat face that counted, mm².",
      "format": "double",
      "type": "number"
    },
    "max_diameter_mm": {
      "description": "The widest round pin or socket that counted, mm.",
      "format": "double",
      "type": "number"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "unchecked": {
      "description": "Bodies not read: mesh bodies, which have no exact faces, and bodies the kernel refused.",
      "items": {
        "$ref": "#/$defs/TerminalsUnchecked"
      },
      "type": "array"
    }
  },
  "required": [
    "bodies",
    "max_area_mm2",
    "max_diameter_mm",
    "unchecked"
  ],
  "title": "Terminals",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
bodies?: [names] (default every solid body); max_area?: mm² (above 0, default 25: the largest flat face that counts); max_diameter?: mm (above 0, default 5: the widest round pin or socket that counts) → bodies: [{body, tips: [{face, center (the centroid of its area; can lie outside an L-shaped or ring-shaped face), point_inside (somewhere in the face), normal, area_mm2}] (small plane faces bounded by convex edges only: a pad's top, a pin's end, a plug's tip; smallest first), floors: [same] (bounded by concave edges only: a socket's or a pocket's floor), pins: [{faces, origin, axis, radius_mm, length_mm}] (whole round bosses), sockets: [same] (whole round holes)}] (each body with a terminal, world coordinates), max_area_mm2, max_diameter_mm, unchecked: [{body, reason}] (mesh bodies, bodies the kernel refused). Found on the exact faces; a pad joined flush to its trace is listed as one face with its trace, if the two together are within `max_area`; each sloped face of a chamfered end is a tip of its own, and the end is the one facing along the pin
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "inspect.terminals",
  "label": "Find Terminals",
  "panel": "",
  "params": "bodies?: [names] (default every solid body); max_area?: mm² (above 0, default 25: the largest flat face that counts); max_diameter?: mm (above 0, default 5: the widest round pin or socket that counts) → bodies: [{body, tips: [{face, center (the centroid of its area; can lie outside an L-shaped or ring-shaped face), point_inside (somewhere in the face), normal, area_mm2}] (small plane faces bounded by convex edges only: a pad's top, a pin's end, a plug's tip; smallest first), floors: [same] (bounded by concave edges only: a socket's or a pocket's floor), pins: [{faces, origin, axis, radius_mm, length_mm}] (whole round bosses), sockets: [same] (whole round holes)}] (each body with a terminal, world coordinates), max_area_mm2, max_diameter_mm, unchecked: [{body, reason}] (mesh bodies, bodies the kernel refused). Found on the exact faces; a pad joined flush to its trace is listed as one face with its trace, if the two together are within `max_area`; each sloped face of a chamfered end is a tip of its own, and the end is the one facing along the pin",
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
