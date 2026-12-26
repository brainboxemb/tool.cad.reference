{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "inspect.measure — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-inspect.measure.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.measure.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/count_only ` | **Not present** | `` {"default": null, "description": "Return only `body_count` (matching `bodies` and `within`/`mode`), without listing or\nmeasuring bodies. Default: false. Refused with `items`.", "type": ["boolean", "null"]} `` |
| ` /properties/limit ` | See value pair 2 | See value pair 2 |
| ` /properties/offset ` | **Not present** | `` {"default": null, "description": "Skip this many matching bodies first (default 0); adds `offset` and `truncated`. Refused\nwith `items`, not read with `count_only`.", "format": "uint", "minimum": 0, "type": ["integer", "null"]} `` |

#### Value pair 2: ` /properties/limit `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "default": null,
  "description": "At most this many bodies in the reply; adds `offset` and `truncated`, while `body_count`\nkeeps the total matching count and `total` sums the returned page. Default: all. Refused\nwith `items`, not read with `count_only`.",
  "format": "uint",
  "minimum": 1,
  "type": [
    "integer",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/BodyCount ` | See value pair 1 | See value pair 1 |
| ` /$defs/BodyNames/properties/offset ` | **Not present** | `` {"description": "Starting index applied to `bodies`; present only when `limit` or `offset` is given.", "format": "uint", "minimum": 0, "type": ["integer", "null"]} `` |
| ` /$defs/BodyNames/properties/truncated ` | **Not present** | `` {"description": "Whether more bodies follow this page; present only when `limit` or `offset` is given.", "type": ["boolean", "null"]} `` |
| ` /$defs/BodyNames/properties/warnings ` | **Not present** | ` {"description": "What the reply says of itself, such as bodies of an assembly too large to walk whole left\nout of the list. Omitted when empty.", "items": {"type": "string"}, "type": "array"} ` |
| ` /$defs/MeasuredBodies/properties/offset ` | **Not present** | `` {"description": "Starting index applied to `bodies`; present only when `limit` or `offset` is given.", "format": "uint", "minimum": 0, "type": ["integer", "null"]} `` |
| ` /$defs/MeasuredBodies/properties/truncated ` | **Not present** | `` {"description": "Whether more bodies follow this page; present only when `limit` or `offset` is given.", "type": ["boolean", "null"]} `` |
| ` /$defs/MeasuredBody/properties/mass_g/description ` | ` "Its mass (g); only for a body with a volume." ` | `` "Its mass (g); only for a body with a volume, and 0 for one left out of the mass\n(`body.mass`)." `` |
| ` /anyOf ` | See value pair 8 | See value pair 8 |

#### Value pair 1: ` /$defs/BodyCount `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "How many world bodies matched (`count_only: true`).",
  "properties": {
    "body_count": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "warnings": {
      "description": "What the reply says of itself, such as bodies of an assembly too large to walk whole left\nout of the count. Omitted when empty.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "body_count"
  ],
  "type": "object"
}
```

#### Value pair 8: ` /anyOf `

**0.61.0**

```json
[
  {
    "$ref": "#/$defs/MeasuredItems",
    "description": "With `items`."
  },
  {
    "$ref": "#/$defs/BodyNames",
    "description": "With `names_only`."
  },
  {
    "$ref": "#/$defs/MeasuredBodies",
    "description": "Bodies."
  }
]
```

**0.73.0**

```json
[
  {
    "$ref": "#/$defs/MeasuredItems",
    "description": "With `items`."
  },
  {
    "$ref": "#/$defs/BodyCount",
    "description": "With `count_only`."
  },
  {
    "$ref": "#/$defs/BodyNames",
    "description": "With `names_only`."
  },
  {
    "$ref": "#/$defs/MeasuredBodies",
    "description": "Bodies."
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
