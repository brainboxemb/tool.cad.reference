{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "override_mass_properties",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/override_mass_properties.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/override_mass_properties.json)

Mass property overrides

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/override_mass_properties.json)

## Native command JSON Schema

Overrides the mass properties of a body, a placed component's definition or one occurrence with measured values: the mass, and optionally the center of mass and the moments of inertia, independent of the geometry, the density and the material. Physical Properties, the Center of Mass marker, Property Sets, bills of materials, drawings and URDF links count them; a component's or an occurrence's stands once for all it holds (an occurrence's own before its definition's), a body's for the body. Refused for a mass that is not greater than zero, a value that is not finite and moments no object has. One undo step that recomputes nothing. Result: target (with name), stored, changed. Its reference: model\_reference \{"command": "override\_mass\_properties"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "override_mass_properties" ` | Yes |  |  |
| ` mass ` | ` number ` | Yes | The measured mass, in \`unit\` | exclusiveMinimum: ` 0 ` |
| ` body ` | ` string ` | No | A body (F2.b0): its override counts wherever it is placed, or only at \`occurrence\` when that is given | pattern: ` "^F(0\|[1-9][0-9]*)\\.b(0\|[1-9][0-9]*)$" ` |
| ` center ` | ` array ` of (` number `) | No | The center of mass, mm, in the target's own coordinates (the body's component's, or the component's); left out: the calculated center | minItems: ` 3 `; maxItems: ` 3 ` |
| ` component ` | ` string ` | No | A placed component by uid (C2) or name: its definition's override, for every occurrence of it with all it holds |  |
| ` inertia ` | ` object ` | No | Moments of inertia about the center of mass along the target's own axes, kg mm², as the tensor's entries (products as -∫xy dm, the properties query's inertia); left out: the calculated inertia scaled with the mass |  |
| ` occurrence ` | ` string ` | No | An occurrence path by uids (O1/O4) or names (Arm:1): that occurrence's own override, or with \`body\` the body's at that placement |  |
| ` unit ` | ` string ` | No | The mass's unit | default: ` "kg" `; enum: ` ["kg", "g"] ` |


### Structure: ` center `

- ` Array item ` — ` number `

### Structure: ` inertia `

- ` ixx ` — ` number ` (required in this object)
- ` ixy ` — ` number `: default: ` 0 `
- ` ixz ` — ` number `: default: ` 0 `
- ` iyy ` — ` number ` (required in this object)
- ` iyz ` — ` number `: default: ` 0 `
- ` izz ` — ` number ` (required in this object)

### Upstream examples (not replay-verified)

```json
[
  {
    "center": [
      0,
      0,
      0
    ],
    "cmd": "override_mass_properties",
    "component": "Battery",
    "mass": 250,
    "unit": "g"
  },
  {
    "cmd": "override_mass_properties",
    "inertia": {
      "ixx": 120,
      "iyy": 120,
      "izz": 80
    },
    "mass": 0.75,
    "occurrence": "Motor:2"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Overrides the mass properties of a body, a placed component's definition or one occurrence with measured values: the mass, and optionally the center of mass and the moments of inertia, independent of the geometry, the density and the material. Physical Properties, the Center of Mass marker, Property Sets, bills of materials, drawings and URDF links count them; a component's or an occurrence's stands once for all it holds (an occurrence's own before its definition's), a body's for the body. Refused for a mass that is not greater than zero, a value that is not finite and moments no object has. One undo step that recomputes nothing. Result: target (with name), stored, changed. Its reference: model_reference {\"command\": \"override_mass_properties\"}.",
  "examples": [
    {
      "center": [
        0,
        0,
        0
      ],
      "cmd": "override_mass_properties",
      "component": "Battery",
      "mass": 250,
      "unit": "g"
    },
    {
      "cmd": "override_mass_properties",
      "inertia": {
        "ixx": 120,
        "iyy": 120,
        "izz": 80
      },
      "mass": 0.75,
      "occurrence": "Motor:2"
    }
  ],
  "properties": {
    "body": {
      "description": "A body (F2.b0): its override counts wherever it is placed, or only at `occurrence` when that is given",
      "pattern": "^F(0|[1-9][0-9]*)\\.b(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "center": {
      "description": "The center of mass, mm, in the target's own coordinates (the body's component's, or the component's); left out: the calculated center",
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "cmd": {
      "const": "override_mass_properties"
    },
    "component": {
      "description": "A placed component by uid (C2) or name: its definition's override, for every occurrence of it with all it holds",
      "type": "string"
    },
    "inertia": {
      "additionalProperties": false,
      "description": "Moments of inertia about the center of mass along the target's own axes, kg mm², as the tensor's entries (products as -∫xy dm, the properties query's inertia); left out: the calculated inertia scaled with the mass",
      "properties": {
        "ixx": {
          "type": "number"
        },
        "ixy": {
          "default": 0,
          "type": "number"
        },
        "ixz": {
          "default": 0,
          "type": "number"
        },
        "iyy": {
          "type": "number"
        },
        "iyz": {
          "default": 0,
          "type": "number"
        },
        "izz": {
          "type": "number"
        }
      },
      "required": [
        "ixx",
        "iyy",
        "izz"
      ],
      "type": "object"
    },
    "mass": {
      "description": "The measured mass, in `unit`",
      "exclusiveMinimum": 0,
      "type": "number"
    },
    "occurrence": {
      "description": "An occurrence path by uids (O1/O4) or names (Arm:1): that occurrence's own override, or with `body` the body's at that placement",
      "type": "string"
    },
    "unit": {
      "default": "kg",
      "description": "The mass's unit",
      "enum": [
        "kg",
        "g"
      ],
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "mass"
  ],
  "title": "override_mass_properties",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Mass property overrides

| Command | Fields | Result |
|---|---|---|
| `override_mass_properties` | the target: `body` (with `occurrence`, the body at that placement only), `component` (uid or name; not the root) or `occurrence` (a path by uids `O1/O4` or names `Arm:1`; with `component` it must place it); `mass` (> 0), `unit` (`kg`, the default, or `g`), `center` ([x, y, z] mm, optional), `inertia` (`ixx`, `iyy`, `izz`, and `ixy`, `ixz`, `iyz` (0 when left out), kg mm², optional) | `target` (the fields above with `name`), `stored` (`mass` in kg, `center`, `inertia`), `changed`; undo step `Override Mass Properties of <name>`, none when nothing changes; replaces the target's override |

## Mass property overrides

| Query | Fields | Result |
|---|---|---|
| `mass_overrides` | | `overrides`: `[{"target", "stored"}]`, bodies first, then bodies at a placement, components and occurrences; with any, `inherited`: `[{"target", "stored", "from"}]`, what linked designs give targets without an override here (`from`: the linked component, `component` and `name`; `target.bodies` when it stands for some of the component's bodies only) |
| `check_mass_properties` | the values of `override_mass_properties`, each optional: `mass` with `unit`, `center`, `inertia`; no target | `problems`: `[{"field", "message"}]`, at most one for each of `mass`, `center` and `inertia` (`field`), with the words the command refuses it with; empty when the command would take the values. Nothing changes |
