{
  "referenceBackend": "solidcraft",
  "referenceCategory": "contact",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "contact.check",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/contact.check.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/contact.check.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/contact.check.json)

## Input JSON Schema

No parameters: \`contact.enable\_all\` (every occurrence takes part in contact, as one set), \`contact.disable\_all\` (contact off), \`contact.list\` and \`contact.check\` (read only).


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "No parameters: `contact.enable_all` (every occurrence takes part in contact, as one set),\n`contact.disable_all` (contact off), `contact.list` and `contact.check` (read only).",
  "title": "ContactNoParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`contact.check\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` collisions ` | ` array ` of ([` ContactCollision `](#output-json-schema-type-contactcollision)) | Yes | The pairs of occurrences in one contact set whose bodies pass through each other now; none while contact is off. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` unchecked ` | ` array ` of ([` ContactUnchecked `](#output-json-schema-type-contactunchecked)) | No | Bodies of an active contact set without a complete measurement. These include mesh bodies, bodies whose placement failed, and bodies in pairs the kernel could not measure to the contact tolerance. Enable All Contact also lists bodies in no component. |  |


### Structure: ` collisions `

- ` Array item ` — [` ContactCollision `](#output-json-schema-type-contactcollision)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` unchecked `

- ` Array item ` — [` ContactUnchecked `](#output-json-schema-type-contactunchecked)

### Referenced types

#### Output JSON Schema type ContactCollision

` object `

Two occurrences whose bodies pass through each other.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` string ` | Yes | The occurrences' names. |  |
| ` b ` | ` string ` | Yes |  |  |
| ` depth_mm ` | ` number ` | Yes | The witnessed depth in millimetres. If the maximum could not be bounded to the contact tolerance, the bodies also appear in \`unchecked\` and this depth is a lower bound: 0 for a pair decided by the volume the bodies share (a body with no depth bound, such as an offset face, or a depth search that ran out of work). | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ContactUnchecked

` object `

A body \`contact.check\` could not check.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body's name. |  |
| ` code ` | ` string ` | Yes | Why, as a stable code: \`mesh\` (a mesh body), \`placement\` (its placement could not be applied), \`overlap\` (the kernel could not measure the pair to the contact tolerance), or \`not\_in\_component\` (Enable All Contact checks the bodies of components; this one is in none). |  |
| ` occurrence ` | ` string ` | Yes | The contact set member (occurrence) the body is in; empty for a body in no component. |  |
| ` reason ` | ` string ` | Yes | Why it was not checked, in English. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ContactCollision": {
      "description": "Two occurrences whose bodies pass through each other.",
      "properties": {
        "a": {
          "description": "The occurrences' names.",
          "type": "string"
        },
        "b": {
          "type": "string"
        },
        "depth_mm": {
          "description": "The witnessed depth in millimetres. If the maximum could not be bounded to the contact\ntolerance, the bodies also appear in `unchecked` and this depth is a lower bound: 0 for a\npair decided by the volume the bodies share (a body with no depth bound, such as an offset\nface, or a depth search that ran out of work).",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "a",
        "b",
        "depth_mm"
      ],
      "type": "object"
    },
    "ContactUnchecked": {
      "description": "A body `contact.check` could not check.",
      "properties": {
        "body": {
          "description": "The body's name.",
          "type": "string"
        },
        "code": {
          "description": "Why, as a stable code: `mesh` (a mesh body), `placement` (its placement could not be\napplied), `overlap` (the kernel could not measure the pair to the contact tolerance), or\n`not_in_component` (Enable All Contact checks the bodies of components; this one is in none).",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "occurrence": {
          "description": "The contact set member (occurrence) the body is in; empty for a body in no component.",
          "type": "string"
        },
        "reason": {
          "description": "Why it was not checked, in English.",
          "type": "string"
        }
      },
      "required": [
        "occurrence",
        "body",
        "code",
        "reason"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `contact.check` returns.",
  "properties": {
    "collisions": {
      "description": "The pairs of occurrences in one contact set whose bodies pass through each other now;\nnone while contact is off.",
      "items": {
        "$ref": "#/$defs/ContactCollision"
      },
      "type": "array"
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
    },
    "unchecked": {
      "description": "Bodies of an active contact set without a complete measurement. These include mesh bodies,\nbodies whose placement failed, and bodies in pairs the kernel could not measure to the\ncontact tolerance. Enable All Contact also lists bodies in no component.",
      "items": {
        "$ref": "#/$defs/ContactUnchecked"
      },
      "type": "array"
    }
  },
  "required": [
    "collisions"
  ],
  "title": "ContactCheck",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
→ collisions: [{a, b, depth_mm}], one for each pair of bodies whose boundary penetrates the other body beyond the contact tolerance, in two occurrences of one unsuppressed contact set (under Enable All Contact, in any two occurrences). Coincident boundaries have zero penetration. A pair the depth search gives no bound for (a body with an offset or other procedural face, or the command's depth work ran out) is decided by the volume the bodies share: any shared volume, coincident copies included, is a collision. Each set lists its own pairs. a and b name the occurrences. depth_mm is the measured depth or its lower bound if the pair could not be measured completely (0 for a pair decided by shared volume). unchecked?: [{occurrence, body, code, reason}], bodies checked only partly or skipped. The code is mesh (a mesh body), placement (invalid placement), overlap (incomplete overlap measurement) or not_in_component (a body in no component under Enable All Contact; occurrence is empty). reason explains the code in English. While contact is off, collisions is empty and unchecked is absent.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "interference",
  "id": "contact.check",
  "label": "Check Contact",
  "panel": "",
  "params": "→ collisions: [{a, b, depth_mm}], one for each pair of bodies whose boundary penetrates the other body beyond the contact tolerance, in two occurrences of one unsuppressed contact set (under Enable All Contact, in any two occurrences). Coincident boundaries have zero penetration. A pair the depth search gives no bound for (a body with an offset or other procedural face, or the command's depth work ran out) is decided by the volume the bodies share: any shared volume, coincident copies included, is a collision. Each set lists its own pairs. a and b name the occurrences. depth_mm is the measured depth or its lower bound if the pair could not be measured completely (0 for a pair decided by shared volume). unchecked?: [{occurrence, body, code, reason}], bodies checked only partly or skipped. The code is mesh (a mesh body), placement (invalid placement), overlap (incomplete overlap measurement) or not_in_component (a body in no component under Enable All Contact; occurrence is empty). reason explains the code in English. While contact is off, collisions is empty and unchecked is absent.",
  "ribbon": [
    {
      "group": "Contact",
      "in_menu": false,
      "label": "Contact",
      "tab": "Assemble"
    },
    {
      "group": "Check",
      "in_menu": false,
      "label": "Contact",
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
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | output: modified |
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
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
