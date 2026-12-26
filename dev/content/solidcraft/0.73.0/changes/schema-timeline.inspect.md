{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "timeline.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-timeline.inspect.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/timeline.inspect.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/InspectFeatures ` | See value pair 1 | See value pair 1 |
| ` /anyOf ` | ` [{"required": ["group"]}, {"required": ["feature"]}] ` | ` [{"required": ["group"]}, {"required": ["feature"]}, {"required": ["features"]}] ` |
| ` /description ` | See value pair 3 | See value pair 3 |
| ` /not ` | **Not present** | ` {"anyOf": [{"required": ["features", "feature"]}, {"required": ["features", "group"]}]} ` |
| ` /properties/feature/description ` | `` "A feature, by id or name. Without `group`, needed; `null` is refused." `` | `` "A feature, by id or name. Without `group` or `features`, needed; `null` is refused." `` |
| ` /properties/features ` | See value pair 6 | See value pair 6 |

#### Value pair 1: ` /$defs/InspectFeatures `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "anyOf": [
    {
      "enum": [
        "all"
      ],
      "type": "string"
    },
    {
      "items": {
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 10000,
      "type": "array"
    }
  ],
  "description": "\"all\" for every feature in timeline order, or a list of feature ids (whole numbers, not names: a name is looked up in the active component)."
}
```

#### Value pair 3: ` /description `

**0.61.0**

```json
"Describe a timeline folder (`group`), or a feature (`feature`): its definition, the fields\n`timeline.edit` changes with their values, and its named inputs. Nothing is changed."
```

**0.73.0**

```json
"Describe a timeline folder (`group`), a feature (`feature`), or several features at one state\nof the design (`features`): a feature's definition, the fields `timeline.edit` changes with\ntheir values, and its named inputs. Nothing is changed."
```

#### Value pair 6: ` /properties/features `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "$ref": "#/$defs/InspectFeatures",
  "description": "Several features, read at one state of the design: `\"all\"`, or a list of up to 10000\nfeature ids. Only without `feature` and `group`; `null` is refused. The reply then gives\nthe design's `document_id` and `revision` (as `document.revision`), each feature with its\n`component`, and the ids that name no feature in `missing`."
}
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/FeatureInfo/properties/definition/description ` | `` "The fields `timeline.edit`'s `set` changes, with their values now." `` | `` "The fields `timeline.edit`'s `set` changes, with their values now. A fillet's and a\nchamfer's always give `tangent_chain`." `` |
| ` /$defs/FeatureInfo/properties/pick_names ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/PickNames"}, {"type": "null"}], "description": "The names the feature follows its picked edges and faces by; left out when it stores none."} ` |
| ` /$defs/FeatureInfo/properties/position_now ` | See value pair 3 | See value pair 3 |
| ` /$defs/FeatureInfo/properties/report ` | **Not present** | ` {"description": "What the last build of the feature counted, for features that keep a report (Living\nHinge: the fields of its create reply, slots to band_width_mm); absent for the others.", "type": "object"} ` |
| ` /$defs/ListedFeature ` | See value pair 5 | See value pair 5 |
| ` /$defs/PickNames ` | See value pair 6 | See value pair 6 |
| ` /anyOf ` | See value pair 7 | See value pair 7 |
| ` /description ` | `` "What `timeline.inspect` returns: a folder, or a feature." `` | `` "What `timeline.inspect` returns: a folder, a feature, or several features." `` |

#### Value pair 3: ` /$defs/FeatureInfo/properties/position_now `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "For a hole placed by length expressions (`at`) or at one sketch point: where they place it\nnow, as the hole is drilled from it, in the frame of `definition.position`, which keeps\nthe point the hole was given when it was made. Left out for any other feature.",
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
}
```

#### Value pair 5: ` /$defs/ListedFeature `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "A feature in `timeline.inspect`'s reply for `features`: what it gives for that one feature,\nand the feature's component.",
  "properties": {
    "component": {
      "description": "The component the feature belongs to, by id; 0 for the root.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "definition": {
      "description": "The fields `timeline.edit`'s `set` changes, with their values now. A fillet's and a\nchamfer's always give `tangent_chain`.",
      "type": "object"
    },
    "error": {
      "description": "Why the feature fails to build; null when it doesn't.",
      "type": [
        "string",
        "null"
      ]
    },
    "error_code": {
      "anyOf": [
        {
          "$ref": "#/$defs/ErrorCodeReply"
        },
        {
          "type": "null"
        }
      ],
      "description": "The stable code of the kernel call it fails with; present only when it fails with one."
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "id": {
      "description": "The feature's id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "inputs": {
      "description": "The named inputs `parameters.change` can also set.",
      "items": {
        "$ref": "#/$defs/FeatureInput"
      },
      "type": "array"
    },
    "name": {
      "type": "string"
    },
    "note": {
      "description": "An informational message when a hole's start moved to the first face.",
      "type": [
        "string",
        "null"
      ]
    },
    "omitted": {
      "description": "Fields left out of `definition` for their size, with what each holds.",
      "items": {
        "$ref": "#/$defs/OmittedField"
      },
      "type": "array"
    },
    "pick_names": {
      "anyOf": [
        {
          "$ref": "#/$defs/PickNames"
        },
        {
          "type": "null"
        }
      ],
      "description": "The names the feature follows its picked edges and faces by; left out when it stores none."
    },
    "position_now": {
      "description": "For a hole placed by length expressions (`at`) or at one sketch point: where they place it\nnow, as the hole is drilled from it, in the frame of `definition.position`, which keeps\nthe point the hole was given when it was made. Left out for any other feature.",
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
    "report": {
      "description": "What the last build of the feature counted, for features that keep a report (Living\nHinge: the fields of its create reply, slots to band_width_mm); absent for the others.",
      "type": "object"
    },
    "rolled_back": {
      "description": "Whether the feature is after the history marker, so it is not built.",
      "type": "boolean"
    },
    "suppressed": {
      "type": "boolean"
    },
    "type": {
      "description": "The feature's type key (as the command that made it names it).",
      "type": "string"
    },
    "type_name": {
      "description": "The type, in words.",
      "type": "string"
    },
    "warning": {
      "description": "A warning the feature built with; null when there is none.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "id",
    "name",
    "type",
    "type_name",
    "suppressed",
    "rolled_back",
    "definition",
    "omitted",
    "inputs",
    "error",
    "warning",
    "component"
  ],
  "type": "object"
}
```

#### Value pair 6: ` /$defs/PickNames `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "The names a feature follows its picks by, as the design file stores them and\n`timeline.export_script` writes them. `timeline.edit` does not change them: it works them out\nagain from the picks. A key is left out when the feature stores none of that kind.",
  "properties": {
    "edge_names": {
      "description": "The persistent names of the picked edges, in the order of the picks.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "edge_refs": {
      "description": "Where each picked edge sat in its body when it was picked.",
      "items": {
        "description": "The edge's direction (zero for a curved edge), and the corners of its body's bounding box then.",
        "properties": {
          "dir": {
            "items": {
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "max": {
            "items": {
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "min": {
            "items": {
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          }
        },
        "required": [
          "dir",
          "min",
          "max"
        ],
        "type": "object"
      },
      "type": "array"
    },
    "face_names": {
      "description": "The persistent names of the faces at the feature's face points, in their order.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    }
  },
  "type": "object"
}
```

#### Value pair 7: ` /anyOf `

**0.61.0**

```json
[
  {
    "description": "A timeline folder, for `group`.",
    "properties": {
      "features": {
        "description": "Its features, by id.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "group": {
        "description": "The folder, by id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "joints": {
        "description": "Its joints, by id.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "name": {
        "description": "Its name.",
        "type": "string"
      },
      "parent": {
        "description": "The folder that holds it; null at the timeline root.",
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      }
    },
    "required": [
      "group",
      "name",
      "parent",
      "features",
      "joints"
    ],
    "type": "object"
  },
  {
    "$ref": "#/$defs/FeatureInfo",
    "description": "A feature, for `feature`."
  }
]
```

**0.73.0**

```json
[
  {
    "description": "A timeline folder, for `group`.",
    "properties": {
      "features": {
        "description": "Its features, by id.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "group": {
        "description": "The folder, by id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "joints": {
        "description": "Its joints, by id.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "name": {
        "description": "Its name.",
        "type": "string"
      },
      "parent": {
        "description": "The folder that holds it; null at the timeline root.",
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      }
    },
    "required": [
      "group",
      "name",
      "parent",
      "features",
      "joints"
    ],
    "type": "object"
  },
  {
    "$ref": "#/$defs/FeatureInfo",
    "description": "A feature, for `feature`."
  },
  {
    "description": "Several features, for `features`, all read at one state of the design.",
    "properties": {
      "document_id": {
        "description": "The open design's identity, as `document.revision` gives it.",
        "type": "string"
      },
      "features": {
        "description": "The features, in the order asked for (timeline order for `\"all\"`), without repeats.",
        "items": {
          "$ref": "#/$defs/ListedFeature"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "missing": {
        "description": "The ids asked for that name no feature, in the order given, without repeats.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "revision": {
        "description": "The state of the design the features were read at, as `document.revision` gives it.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "document_id",
      "revision",
      "features",
      "missing"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
