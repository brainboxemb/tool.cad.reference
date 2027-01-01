{
  "referenceBackend": "solidcraft",
  "referenceCategory": "component",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "component.mirror",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/component.mirror.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/component.mirror.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/component.mirror.json)

## Input JSON Schema

Mirror components across a plane. Each occurrence is placed again as its mirror image, as the same part (\`as: instance\`, for a part symmetric about one of its own mid-planes) or as a new opposite-hand part (\`as: opposite\_hand\`). A placement is a rigid move: the mirror image is placed as the reflection across the plane followed by the part's own reflection in its mid-plane, which shows the mirror image exactly. The mirrored occurrence follows its source and the plane until either is deleted (unless \`follow\` is false). Joints of the source are not copied. Never opens a dialog.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` components ` | [` StringList `](#input-json-schema-type-stringlist) | Yes | What to mirror: occurrence names (\`Bracket:2\`) or ids, or component names or ids (their first occurrence), each as text (an id as \`"17"\`). Not the design's root. |  |
| ` plane ` | [` MirrorPlane `](#input-json-schema-type-mirrorplane) | Yes | The mirror plane, in world coordinates: XY, XZ, YZ (or Top, Front, Right), a construction plane's name or id (followed when it changes), \`\{origin, normal\}\` or \`\{origin, x\_dir, y\_dir\}\` (origin coordinates may be length expressions, followed when their parameters change). |  |
| ` as ` | [` MirrorAs `](#input-json-schema-type-mirroras) | No | What the mirror makes. \`instance\`: a new occurrence of the same component, refused for a part that is not symmetric about one of its own X, Y or Z mid-planes unless \`symmetry\` names one. \`opposite\_hand\`: a new component named \`\<name\> (mirror)\`, its bodies the source's own bodies mirrored in the part's own frame (a Mirror feature in it, rebuilt when the source's features change), placed so it is the exact mirror image; a component that holds other components is refused. Default: instance. |  |
| ` follow ` | ` boolean \| null ` | No | Keep each mirrored occurrence at the mirror image of its source as the source moves and the plane changes; a following occurrence is not moved on its own. False places it once. Default: true. | default: ` null ` |
| ` symmetry ` | [` MirrorSymmetry `](#input-json-schema-type-mirrorsymmetry) | No | The part's own mid-plane (through the middle of its box, square to its own X, Y or Z axis; case ignored) that the placement reflects it in. \`auto\` (the default): for an instance, the one of these the part is symmetric about, the one most square to the mirror plane first; for an opposite hand, the one most square to the mirror plane. |  |


### Referenced types

#### Input JSON Schema type MirrorAs

` string `

instance or opposite\_hand. enum: ` ["instance", "opposite_hand"] `


#### Input JSON Schema type MirrorPlane

` string ` \| ` integer ` \| ` object `

XY, XZ, YZ, a construction plane's name or id, \{origin, normal\} or \{origin, x\_dir, y\_dir\}.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` integer `: minimum: ` 0 `
- ` anyOf 3 ` — ` object `

#### Input JSON Schema type MirrorSymmetry

` string `

auto, X, Y or Z (case ignored). pattern: ` "^([Aa][Uu][Tt][Oo]\|[XxYyZz])$" `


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
    "MirrorAs": {
      "description": "instance or opposite_hand.",
      "enum": [
        "instance",
        "opposite_hand"
      ],
      "type": "string"
    },
    "MirrorPlane": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "minimum": 0,
          "type": "integer"
        },
        {
          "type": "object"
        }
      ],
      "description": "XY, XZ, YZ, a construction plane's name or id, {origin, normal} or {origin, x_dir, y_dir}."
    },
    "MirrorSymmetry": {
      "description": "auto, X, Y or Z (case ignored).",
      "pattern": "^([Aa][Uu][Tt][Oo]|[XxYyZz])$",
      "type": "string"
    },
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
  "description": "Mirror components across a plane. Each occurrence is placed again as its mirror image, as\nthe same part (`as: instance`, for a part symmetric about one of its own mid-planes) or as a\nnew opposite-hand part (`as: opposite_hand`). A placement is a rigid move: the mirror image\nis placed as the reflection across the plane followed by the part's own reflection in its\nmid-plane, which shows the mirror image exactly. The mirrored occurrence follows its source\nand the plane until either is deleted (unless `follow` is false). Joints of the source are\nnot copied. Never opens a dialog.",
  "properties": {
    "as": {
      "$ref": "#/$defs/MirrorAs",
      "description": "What the mirror makes. `instance`: a new occurrence of the same component, refused for a\npart that is not symmetric about one of its own X, Y or Z mid-planes unless `symmetry`\nnames one. `opposite_hand`: a new component named `<name> (mirror)`, its bodies the\nsource's own bodies mirrored in the part's own frame (a Mirror feature in it, rebuilt\nwhen the source's features change), placed so it is the exact mirror image; a component\nthat holds other components is refused. Default: instance."
    },
    "components": {
      "$ref": "#/$defs/StringList",
      "description": "What to mirror: occurrence names (`Bracket:2`) or ids, or component names or ids (their\nfirst occurrence), each as text (an id as `\"17\"`). Not the design's root."
    },
    "follow": {
      "default": null,
      "description": "Keep each mirrored occurrence at the mirror image of its source as the source moves and\nthe plane changes; a following occurrence is not moved on its own. False places it once.\nDefault: true.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "plane": {
      "$ref": "#/$defs/MirrorPlane",
      "description": "The mirror plane, in world coordinates: XY, XZ, YZ (or Top, Front, Right), a construction\nplane's name or id (followed when it changes), `{origin, normal}` or\n`{origin, x_dir, y_dir}` (origin coordinates may be length expressions, followed when\ntheir parameters change)."
    },
    "symmetry": {
      "$ref": "#/$defs/MirrorSymmetry",
      "description": "The part's own mid-plane (through the middle of its box, square to its own X, Y or Z\naxis; case ignored) that the placement reflects it in. `auto` (the default): for an\ninstance, the one of these the part is symmetric about, the one most square to the\nmirror plane first; for an opposite hand, the one most square to the mirror plane."
    }
  },
  "required": [
    "components",
    "plane"
  ],
  "title": "MirrorComponentsParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`component.mirror\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` mirrored ` | ` array ` of ([` MirroredOccurrence `](#output-json-schema-type-mirroredoccurrence)) | Yes | Each one with what it mirrors and how. |  |
| ` occurrences ` | ` array ` of (` integer `) | Yes | The new occurrences, in the order of \`components\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` independent ` | ` array ` of ([` IndependentPlacement `](#output-json-schema-type-independentplacement)) | No | Each part a Combine had used up a body of, tools not kept: its new placements place a copy of it of its own instead, as \`occurrence.copy\` does (\`mirrored\` names that copy's). Left out when there is none. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` independent `

- ` Array item ` — [` IndependentPlacement `](#output-json-schema-type-independentplacement)

### Structure: ` mirrored `

- ` Array item ` — [` MirroredOccurrence `](#output-json-schema-type-mirroredoccurrence)

### Structure: ` occurrences `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type IndependentPlacement

` object `

A part placed again after a Combine used up one of its bodies, tools not kept. Placed again, the part would lose that body at every placement, and the Combine refuses that. So the new placements place a copy of the part of its own, made as Paste New makes it: the part as it is shown, without that body, unlinked from it. The Combine keeps the placement it used.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body it used up. |  |
| ` combine ` | ` string ` | Yes | The Combine that used up a body of \`part\`. |  |
| ` component ` | ` integer ` | Yes | The copy, by component id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` copy ` | ` string ` | Yes | The copy of its own that the new placements place, unlinked from \`part\`. |  |
| ` part ` | ` string ` | Yes | The part placed again. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type MirroredOccurrence

` object `

One mirrored occurrence.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` as ` | ` string ` | Yes | \`instance\` or \`opposite\_hand\`. |  |
| ` component ` | ` integer ` | Yes | Its component: the source's for an instance, the new opposite-hand part's otherwise. | minimum: ` 0 `; format: ` "uint64" ` |
| ` follows ` | ` boolean ` | Yes | Whether it follows its source and the plane. |  |
| ` name ` | ` string ` | Yes | Its name (\`Bracket:2\`, \`Bracket (mirror):1\`). |  |
| ` occurrence ` | ` integer ` | Yes | The new occurrence, placed at the mirror image. | minimum: ` 0 `; format: ` "uint64" ` |
| ` source ` | ` integer ` | Yes | The occurrence it mirrors. | minimum: ` 0 `; format: ` "uint64" ` |
| ` symmetry ` | ` string ` | Yes | The part's own axis square to the mid-plane it is reflected in: X, Y or Z. |  |
| ` feature ` | ` integer \| null ` | No | The Mirror feature that makes an opposite-hand part's bodies. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "IndependentPlacement": {
      "description": "A part placed again after a Combine used up one of its bodies, tools not kept. Placed again,\nthe part would lose that body at every placement, and the Combine refuses that. So the new\nplacements place a copy of the part of its own, made as Paste New makes it: the part as it is\nshown, without that body, unlinked from it. The Combine keeps the placement it used.",
      "properties": {
        "body": {
          "description": "The body it used up.",
          "type": "string"
        },
        "combine": {
          "description": "The Combine that used up a body of `part`.",
          "type": "string"
        },
        "component": {
          "description": "The copy, by component id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "copy": {
          "description": "The copy of its own that the new placements place, unlinked from `part`.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "part": {
          "description": "The part placed again.",
          "type": "string"
        }
      },
      "required": [
        "part",
        "copy",
        "component",
        "combine",
        "body"
      ],
      "type": "object"
    },
    "MirroredOccurrence": {
      "description": "One mirrored occurrence.",
      "properties": {
        "as": {
          "description": "`instance` or `opposite_hand`.",
          "type": "string"
        },
        "component": {
          "description": "Its component: the source's for an instance, the new opposite-hand part's otherwise.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "feature": {
          "description": "The Mirror feature that makes an opposite-hand part's bodies.",
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "follows": {
          "description": "Whether it follows its source and the plane.",
          "type": "boolean"
        },
        "name": {
          "description": "Its name (`Bracket:2`, `Bracket (mirror):1`).",
          "type": "string"
        },
        "occurrence": {
          "description": "The new occurrence, placed at the mirror image.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "source": {
          "description": "The occurrence it mirrors.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "symmetry": {
          "description": "The part's own axis square to the mid-plane it is reflected in: X, Y or Z.",
          "type": "string"
        }
      },
      "required": [
        "source",
        "occurrence",
        "name",
        "component",
        "as",
        "symmetry",
        "follows"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `component.mirror` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "independent": {
      "description": "Each part a Combine had used up a body of, tools not kept: its new placements place a copy\nof it of its own instead, as `occurrence.copy` does (`mirrored` names that copy's). Left out\nwhen there is none.",
      "items": {
        "$ref": "#/$defs/IndependentPlacement"
      },
      "type": "array"
    },
    "mirrored": {
      "description": "Each one with what it mirrors and how.",
      "items": {
        "$ref": "#/$defs/MirroredOccurrence"
      },
      "type": "array"
    },
    "occurrences": {
      "description": "The new occurrences, in the order of `components`.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "occurrences",
    "mirrored"
  ],
  "title": "MirrorComponentsResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
components: [component or occurrence names]; plane: XY|XZ|YZ|construction plane|{origin, normal}; as?: instance (default: the same part, for a part symmetric about one of its own mid-planes) | opposite_hand (a new `<name> (mirror)` part, the exact mirror image); symmetry?: auto|X|Y|Z (the part's own mid-plane); follow?: bool (default true: follows the source and the plane). Joints are not copied. An instance of a part a Combine used up a body of, tools not kept, is a copy of its own (`independent`), as occurrence.copy places it
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "mirror",
  "id": "component.mirror",
  "label": "Mirror Components",
  "panel": "",
  "params": "components: [component or occurrence names]; plane: XY|XZ|YZ|construction plane|{origin, normal}; as?: instance (default: the same part, for a part symmetric about one of its own mid-planes) | opposite_hand (a new `<name> (mirror)` part, the exact mirror image); symmetry?: auto|X|Y|Z (the part's own mid-plane); follow?: bool (default true: follows the source and the plane). Joints are not copied. An instance of a part a Combine used up a body of, tools not kept, is a copy of its own (`independent`), as occurrence.copy places it",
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
| 0.79.0 (current) | metadata changed | output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
