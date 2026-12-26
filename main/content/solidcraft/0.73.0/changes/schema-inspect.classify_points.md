{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "inspect.classify_points — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-inspect.classify_points.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.classify_points.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /description `

**0.61.0**

```json
"Classify world-space points against an exact body at its modelling tolerance."
```

**0.73.0**

```json
"Classify world-space points against an exact body. In the interior of a face the gap may\nreach the sum of the body and face tolerances (0.00002 mm if each is 0.00001 mm).\nAt a vertex the combined body and vertex tolerances apply separately along each axis."
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/ClassifiedPoint/oneOf ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /$defs/ClassifiedPoint/oneOf `

**0.61.0**

```json
[
  {
    "description": "In the body's material.",
    "properties": {
      "class": {
        "const": "inside",
        "type": "string"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      }
    },
    "required": [
      "class"
    ],
    "type": "object"
  },
  {
    "description": "Outside the body or in a hole or cavity.",
    "properties": {
      "class": {
        "const": "outside",
        "type": "string"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      }
    },
    "required": [
      "class"
    ],
    "type": "object"
  },
  {
    "description": "On a trimmed boundary face within the body's modelling tolerance.",
    "properties": {
      "class": {
        "const": "on",
        "type": "string"
      },
      "face": {
        "description": "Persistent face name, as model.faces lists it.",
        "type": "string"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "normal": {
        "description": "Outward unit normal in world coordinates, away from material (into a hole).",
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
      "class",
      "face",
      "normal"
    ],
    "type": "object"
  }
]
```

**0.73.0**

```json
[
  {
    "description": "In the body's material.",
    "properties": {
      "class": {
        "const": "inside",
        "type": "string"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      }
    },
    "required": [
      "class"
    ],
    "type": "object"
  },
  {
    "description": "Outside the body or in a hole or cavity.",
    "properties": {
      "class": {
        "const": "outside",
        "type": "string"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      }
    },
    "required": [
      "class"
    ],
    "type": "object"
  },
  {
    "description": "On a face, edge or vertex. At a vertex the per-axis test can accept a point farther\nfrom the reported face than the combined body and face tolerances.",
    "properties": {
      "class": {
        "const": "on",
        "type": "string"
      },
      "face": {
        "description": "Persistent face name, as model.faces lists it.",
        "type": "string"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "normal": {
        "description": "Outward unit normal in world coordinates, away from material (into a hole).",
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
      "class",
      "face",
      "normal"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
