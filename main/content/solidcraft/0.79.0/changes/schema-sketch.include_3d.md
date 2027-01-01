{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "sketch.include_3d — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-sketch.include_3d.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.include_3d.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/ProjectRef/anyOf ` | See value pair 1 | See value pair 1 |
| ` /$defs/ProjectRef/description ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /$defs/ProjectRef/anyOf `

**0.77.0**

```json
[
  {
    "type": "string"
  },
  {
    "properties": {
      "body": {
        "description": "The body's name. Default: any body. Text only: the handler reads anything else as left out, which the schema does not take.",
        "type": "string"
      },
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
      "body": {
        "description": "The body's name. Default: any body. Text only: the handler reads anything else as left out, which the schema does not take.",
        "type": "string"
      },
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
    "properties": {
      "body": {
        "description": "The body's name. Default: any body. Text only: the handler reads anything else as left out, which the schema does not take.",
        "type": "string"
      },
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
    "properties": {
      "curve": {
        "type": "string"
      },
      "sketch": {
        "type": [
          "number",
          "string"
        ]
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
      "point": {
        "type": "string"
      },
      "sketch": {
        "type": [
          "number",
          "string"
        ]
      }
    },
    "required": [
      "sketch",
      "point"
    ],
    "type": "object"
  },
  {
    "properties": {
      "body": {
        "type": "string"
      }
    },
    "required": [
      "body"
    ],
    "type": "object"
  },
  {
    "properties": {
      "axis": {
        "type": "string"
      }
    },
    "required": [
      "axis"
    ],
    "type": "object"
  },
  {
    "properties": {
      "plane": {
        "type": "string"
      }
    },
    "required": [
      "plane"
    ],
    "type": "object"
  },
  {
    "required": [
      "origin"
    ],
    "type": "object"
  }
]
```

**0.79.0**

```json
[
  {
    "type": "string"
  },
  {
    "properties": {
      "body": {
        "description": "The body's name. Default: any body. Text only: the handler reads anything else as left out, which the schema does not take.",
        "type": "string"
      },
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
      "body": {
        "description": "The body's name. Default: any body. Text only: the handler reads anything else as left out, which the schema does not take.",
        "type": "string"
      },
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
    "properties": {
      "body": {
        "description": "The body's name. Default: any body. Text only: the handler reads anything else as left out, which the schema does not take.",
        "type": "string"
      },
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
    "properties": {
      "curve": {
        "type": "string"
      },
      "sketch": {
        "type": [
          "number",
          "string"
        ]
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
      "point": {
        "type": "string"
      },
      "sketch": {
        "type": [
          "number",
          "string"
        ]
      }
    },
    "required": [
      "sketch",
      "point"
    ],
    "type": "object"
  },
  {
    "properties": {
      "body": {
        "type": "string"
      }
    },
    "required": [
      "body"
    ],
    "type": "object"
  },
  {
    "properties": {
      "feature": {
        "type": [
          "number",
          "string"
        ]
      }
    },
    "required": [
      "feature"
    ],
    "type": "object"
  },
  {
    "properties": {
      "axis": {
        "type": "string"
      }
    },
    "required": [
      "axis"
    ],
    "type": "object"
  },
  {
    "properties": {
      "plane": {
        "type": "string"
      }
    },
    "required": [
      "plane"
    ],
    "type": "object"
  },
  {
    "required": [
      "origin"
    ],
    "type": "object"
  }
]
```

#### Value pair 2: ` /$defs/ProjectRef/description `

**0.77.0**

```json
"a reference: `{\"edge\": [x, y, z], \"body\"?}` (the edge through that point), `{\"face\": [x, y, z], \"body\"?}` (the edges of the face), `{\"vertex\": [x, y, z], \"body\"?}`, `{\"body\": name}` (its silhouette or outline), `{\"sketch\": id or name, \"curve\": id}` or `{\"sketch\": id or name, \"point\": id}` (a curve or point of another sketch), `\"origin\"` or `{\"origin\": …}`, `{\"axis\": \"X\"|\"Y\"|\"Z\"|a construction axis's name|a component's origin axis, \"o:<ids>/origin/X\"}`, `{\"plane\": \"XY\"|\"XZ\"|\"YZ\"|a plane's name}`; text alone is `origin`, X, Y, Z (any case) or a body's name"
```

**0.79.0**

```json
"a reference: `{\"edge\": [x, y, z], \"body\"?}` (the edge through that point), `{\"face\": [x, y, z], \"body\"?}` (the edges of the face), `{\"vertex\": [x, y, z], \"body\"?}`, `{\"body\": name}` (its silhouette or outline), `{\"feature\": id or name}` (every live body of an upstream feature, tracked across rebuilds), `{\"sketch\": id or name, \"curve\": id}` or `{\"sketch\": id or name, \"point\": id}` (a curve or point of another sketch), `\"origin\"` or `{\"origin\": …}`, `{\"axis\": \"X\"|\"Y\"|\"Z\"|a construction axis's name|a component's origin axis, \"o:<ids>/origin/X\"}`, `{\"plane\": \"XY\"|\"XZ\"|\"YZ\"|a plane's name}`; text alone is `origin`, X, Y, Z (any case) or a body's name"
```

Native metadata comparison only; runtime compatibility is not verified.
