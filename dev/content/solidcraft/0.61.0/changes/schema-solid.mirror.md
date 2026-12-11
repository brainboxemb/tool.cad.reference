{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "solid.mirror — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-solid.mirror.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/solid.mirror.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/MirrorAs ` | **Not present** | ` {"description": "instance or opposite_hand.", "enum": ["instance", "opposite_hand"], "type": "string"} ` |
| ` /$defs/MirrorSymmetry ` | **Not present** | ` {"description": "auto, X, Y or Z (case ignored).", "pattern": "^([Aa][Uu][Tt][Oo]\|[XxYyZz])$", "type": "string"} ` |
| ` /description ` | See value pair 3 | See value pair 3 |
| ` /properties/as ` | **Not present** | `` {"$ref": "#/$defs/MirrorAs", "description": "With `components`: `instance` (the same part, the default) or `opposite_hand` (a new\n`<name> (mirror)` part). See `component.mirror`."} `` |
| ` /properties/components ` | See value pair 5 | See value pair 5 |
| ` /properties/follow ` | **Not present** | `` {"default": null, "description": "With `components`: keep each mirrored occurrence at the mirror image of its source.\nDefault: true.", "type": ["boolean", "null"]} `` |
| ` /properties/symmetry ` | **Not present** | `` {"$ref": "#/$defs/MirrorSymmetry", "description": "With `components`: the part's own mid-plane the placement reflects it in: auto (the\ndefault), X, Y or Z."} `` |

#### Value pair 3: ` /description `

**0.57.0**

```json
"Copy features or bodies across a plane: the features replayed mirrored, or the bodies copied\nmirrored, each copy a body of its own unless `combine` joins it to its original. Give\n`features` or `bodies`: a call with neither is the handler's to refuse, with its message.\nWhether each name exists is the handler's to check."
```

**0.61.0**

```json
"Copy features or bodies across a plane: the features replayed mirrored, or the bodies copied\nmirrored, each copy a body of its own unless `combine` joins it to its original. Or place\nwhole components again as their mirror image (`components`, as `component.mirror` does). Give\n`features`, `bodies` or `components`: a call with none is the handler's to refuse, with its\nmessage.\nWhether each name exists is the handler's to check."
```

#### Value pair 5: ` /properties/components `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/StringList"
    },
    {
      "type": "null"
    }
  ],
  "description": "Whole components to mirror: occurrence or component names or ids, each as text (an id as\n`\"17\"`). Not with `features`, `bodies` or what only those take. The plane is then read in the active component's frame."
}
```

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/FeatureResult ` | See value pair 1 | See value pair 1 |
| ` /$defs/MirrorComponentsResult ` | See value pair 2 | See value pair 2 |
| ` /$defs/MirroredOccurrence ` | See value pair 3 | See value pair 3 |
| ` /anyOf ` | **Not present** | `` [{"$ref": "#/$defs/FeatureResult", "description": "With `features` or `bodies`: the Mirror feature."}, {"$ref": "#/$defs/MirrorComponentsResult", "description": "With `components`: the mirrored occurrences."}] `` |
| ` /description ` | ` "What a feature command returns." ` | `` "What `solid.mirror` returns." `` |
| ` /properties ` | See value pair 6 | See value pair 6 |
| ` /required ` | ` ["feature", "name", "bodies", "created_bodies", "changed_bodies", "removed_bodies", "warning", "ms"] ` | **Not present** |
| ` /title ` | ` "FeatureResult" ` | ` "MirrorResult" ` |
| ` /type ` | ` "object" ` | **Not present** |

#### Value pair 1: ` /$defs/FeatureResult `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "description": "What a feature command returns.",
  "properties": {
    "bodies": {
      "description": "Every body after the feature.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "changed_bodies": {
      "description": "Bodies that were there before and now have other geometry.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "component": {
      "description": "The component a feature made with `operation: new_component`. Left out otherwise.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "created_bodies": {
      "description": "The bodies the feature made.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "feature": {
      "description": "The new feature's id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "ms": {
      "description": "How long the feature took to evaluate, in milliseconds.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "name": {
      "description": "The new feature's name.",
      "type": "string"
    },
    "note": {
      "description": "An informational message: a hole's start moved to the first face, or a cut or intersect\nsplit a body into pieces (each with its volume; the first keeps the body's name, #29302).",
      "type": [
        "string",
        "null"
      ]
    },
    "notice": {
      "anyOf": [
        {
          "$ref": "#/$defs/FeatureNotice"
        },
        {
          "type": "null"
        }
      ],
      "description": "A join that split pieces into bodies of their own because they touch the others only along\nan edge or at a point (its `touching: separate`): what to tell the user, and the edit that\nmakes them one body instead. Left out otherwise, also when the join kept pieces that touch\nnothing in one body."
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "removed_bodies": {
      "description": "Bodies that are gone.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "warning": {
      "description": "A warning from the evaluation (a Boolean that needed a retry, a reference found again\nelsewhere), or `null`.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "feature",
    "name",
    "bodies",
    "created_bodies",
    "changed_bodies",
    "removed_bodies",
    "warning",
    "ms"
  ],
  "type": "object"
}
```

#### Value pair 2: ` /$defs/MirrorComponentsResult `

**0.57.0**

Not present.

**0.61.0**

```json
{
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
  "type": "object"
}
```

#### Value pair 3: ` /$defs/MirroredOccurrence `

**0.57.0**

Not present.

**0.61.0**

```json
{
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
```

#### Value pair 6: ` /properties `

**0.57.0**

```json
{
  "bodies": {
    "description": "Every body after the feature.",
    "items": {
      "type": "string"
    },
    "type": "array"
  },
  "changed_bodies": {
    "description": "Bodies that were there before and now have other geometry.",
    "items": {
      "type": "string"
    },
    "type": "array"
  },
  "component": {
    "description": "The component an extrude made with `operation: new_component`. Left out otherwise.",
    "format": "uint64",
    "minimum": 0,
    "type": [
      "integer",
      "null"
    ]
  },
  "created_bodies": {
    "description": "The bodies the feature made.",
    "items": {
      "type": "string"
    },
    "type": "array"
  },
  "feature": {
    "description": "The new feature's id.",
    "format": "uint64",
    "minimum": 0,
    "type": "integer"
  },
  "finished_sketch": {
    "description": "Name of the sketch finished before this edit started.",
    "type": "string"
  },
  "ms": {
    "description": "How long the feature took to evaluate, in milliseconds.",
    "format": "double",
    "type": [
      "number",
      "null"
    ]
  },
  "name": {
    "description": "The new feature's name.",
    "type": "string"
  },
  "note": {
    "description": "An informational message when a hole's start moved to the first face.",
    "type": [
      "string",
      "null"
    ]
  },
  "notice": {
    "anyOf": [
      {
        "$ref": "#/$defs/FeatureNotice"
      },
      {
        "type": "null"
      }
    ],
    "description": "A join that split pieces into bodies of their own because they touch the others only along\nan edge or at a point (its `touching: separate`): what to tell the user, and the edit that\nmakes them one body instead. Left out otherwise, also when the join kept pieces that touch\nnothing in one body."
  },
  "param_warnings": {
    "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
    "items": {
      "type": "string"
    },
    "type": "array"
  },
  "removed_bodies": {
    "description": "Bodies that are gone.",
    "items": {
      "type": "string"
    },
    "type": "array"
  },
  "warning": {
    "description": "A warning from the evaluation (a Boolean that needed a retry, a reference found again\nelsewhere), or `null`.",
    "type": [
      "string",
      "null"
    ]
  }
}
```

**0.61.0**

Not present.

Native metadata comparison only; runtime compatibility is not verified.
