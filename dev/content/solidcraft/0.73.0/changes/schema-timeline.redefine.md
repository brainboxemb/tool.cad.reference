{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "timeline.redefine — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-timeline.redefine.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/timeline.redefine.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/world ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/world `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "default": null,
  "description": "Read every axis, direction, origin and translation in `params` in the world, also one\nwith the same numbers as the saved one. Default: false, which keeps a value sent back as\n`timeline.inspect` prints it (in the component's coordinates) as saved.",
  "type": [
    "boolean",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/error ` | **Not present** | `` {"description": "Why the feature fails to build, when the edit was kept with the feature in its failed\nstate (`Session::set_keep_failed_features`, #34504). Left out otherwise.", "type": ["string", "null"]} `` |
| ` /properties/note/description ` | See value pair 2 | See value pair 2 |
| ` /properties/warning/description ` | See value pair 3 | See value pair 3 |

#### Value pair 2: ` /properties/note/description `

**0.61.0**

```json
"With `rolled_back`: that the feature is not built, and what to do about it."
```

**0.73.0**

```json
"With `rolled_back`: that the feature is not built, and what to do about it. Also that a\nloft saved leaning off its guide rails follows them after this edit, or a reduced fillet,\nkept at the radius an older version saved it with, gets the size this version builds."
```

#### Value pair 3: ` /properties/warning/description `

**0.61.0**

```json
"What the feature's command noticed building it. Absent when there is nothing."
```

**0.73.0**

```json
"What the feature's command noticed building it. Also, where a value in `params` reads\ndifferently in the world and in the component's coordinates: that it was kept as saved, or\nthat it was within 1e-9 of the saved one and read in the world. Absent when there is nothing."
```

Native metadata comparison only; runtime compatibility is not verified.
