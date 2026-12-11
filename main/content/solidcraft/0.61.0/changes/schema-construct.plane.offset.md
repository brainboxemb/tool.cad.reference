{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "construct.plane.offset — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-construct.plane.offset.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/construct.plane.offset.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/OffsetBase ` | See value pair 1 | See value pair 1 |
| ` /properties/base/$ref ` | ` "#/$defs/PlaneOrFace" ` | ` "#/$defs/OffsetBase" ` |
| ` /properties/base/description ` | ` "The plane it is parallel to." ` | ` "The plane it is parallel to: a plane, a planar face (the plane's origin at its middle) or\na sketch (its plane, the origin at the middle of its geometry)." ` |
| ` /properties/centred ` | See value pair 4 | See value pair 4 |

#### Value pair 1: ` /$defs/OffsetBase `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "anyOf": [
    {
      "additionalProperties": false,
      "properties": {
        "sketch": {
          "anyOf": [
            {
              "maximum": 18446744073709551615,
              "minimum": 0,
              "type": "integer"
            },
            {
              "minLength": 1,
              "type": "string"
            }
          ]
        }
      },
      "required": [
        "sketch"
      ],
      "type": "object"
    },
    {
      "anyOf": [
        {
          "$ref": "#/$defs/PlaneOrFace"
        }
      ],
      "not": {
        "required": [
          "sketch"
        ],
        "type": "object"
      }
    }
  ],
  "description": "A plane or planar face, as PlaneOrFace (a face gives the plane its origin at the face's middle), or a sketch {\"sketch\": id or name}: the plane the sketch lies on, with its origin at the middle of the sketch's geometry, which it follows as the sketch changes."
}
```

#### Value pair 4: ` /properties/centred `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "default": null,
  "description": "With a planar face as `base`: true (the default) puts the plane's origin at the face's\nmiddle, which it follows as the face changes; false keeps it where the world origin falls\non the face, as Offset Planes made before had it, so an edit leaves such a plane where it\nis. `null` counts as not given.",
  "type": [
    "boolean",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /properties/component/description ` | `` "The component an extrude made with `operation: new_component`. Left out otherwise." `` | `` "The component a feature made with `operation: new_component`. Left out otherwise." `` |
| ` /properties/note/description ` | ` "An informational message when a hole's start moved to the first face." ` | ` "An informational message: a hole's start moved to the first face, or a cut or intersect\nsplit a body into pieces (each with its volume; the first keeps the body's name, #29302)." ` |

Native metadata comparison only; runtime compatibility is not verified.
