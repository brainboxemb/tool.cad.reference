{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "component.mirror — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-component.mirror.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/component.mirror.md)

## Native metadata

```json
{
  "input": {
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
  },
  "output": {
    "$defs": {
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
}
```

Native metadata comparison only; runtime compatibility is not verified.
