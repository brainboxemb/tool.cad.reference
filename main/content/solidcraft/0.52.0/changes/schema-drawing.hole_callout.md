{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "drawing.hole_callout — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-drawing.hole_callout.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/drawing.hole_callout.md)

[Current command](../commands/drawing.hole_callout.md)

## Input: introduced

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` (root) ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` (root) `

**0.50.0**

```json
null
```

**0.52.0**

```json
{
  "$defs": {
    "HoleCalloutDecimals": {
      "maximum": 6,
      "minimum": 0,
      "type": "integer"
    },
    "HoleFeatureId": {
      "description": "The Hole feature's id.",
      "minimum": 1,
      "type": "integer"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What a drawing's callout of one Hole feature's hole says, worked out from the model. Read-only:\nnothing is saved and nothing is placed on a sheet. Works with a drawing open or with none.",
  "properties": {
    "decimals": {
      "anyOf": [
        {
          "$ref": "#/$defs/HoleCalloutDecimals"
        },
        {
          "type": "null"
        }
      ],
      "description": "0 to 6 (inches show at least 3). Default: 2, as a new dimension's."
    },
    "feature": {
      "$ref": "#/$defs/HoleFeatureId",
      "description": "The Hole feature's id."
    },
    "language": {
      "default": null,
      "description": "The content language of the words (`THRU`), a BCP 47 tag. Default: the open drawing's,\nelse `en`.",
      "type": [
        "string",
        "null"
      ]
    },
    "point": {
      "default": null,
      "description": "Its sketch point id, for a hole drilled at sketch points (one of the holes it drills).\nDefault: none, for a hole placed by position or a Single hole.",
      "type": [
        "string",
        "null"
      ]
    },
    "units": {
      "default": null,
      "description": "The length unit of the numbers, any of the expression unit table's (`mm`, `in`, `yd`,\n…). Default: the open drawing's fixed unit, else the design's.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "feature"
  ],
  "title": "CalloutParams",
  "type": "object"
}
```

## Output: introduced

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` (root) ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` (root) `

**0.50.0**

```json
null
```

**0.52.0**

```json
{
  "$defs": {
    "CalloutValues": {
      "description": "What the feature drills there, in mm and radians.",
      "properties": {
        "count": {
          "description": "How many holes the feature drills (all of them, which may differ in extent; see `extent`).",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "diameter": {
          "description": "The drilled diameter (for a tapped hole, the tap drill).",
          "format": "double",
          "type": "number"
        },
        "direction": {
          "description": "The drilling direction, into the material, in the frame of `start`.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "extent": {
          "$ref": "#/$defs/ExtentResult",
          "description": "This hole's extent."
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "form": {
          "$ref": "#/$defs/FormResult",
          "description": "The hole's form at its top."
        },
        "hand": {
          "anyOf": [
            {
              "$ref": "#/$defs/HandResult"
            },
            {
              "type": "null"
            }
          ],
          "description": "The tapped thread's hand, `right` or `left`: present with `thread`."
        },
        "start": {
          "description": "Where the hole starts, on the face it is drilled into, in the frame of the model as it is\nnow (after a later `solid.move` of its body) and of the hole's own component.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "start_face": {
          "description": "The name of that face, in the model before the hole (empty when it has none).",
          "type": "string"
        },
        "thread": {
          "description": "A tapped hole's thread by its standard designation (`M8`, `M8x1`, `1/4-20 UNC`, `G 1/4`),\nshown in place of the diameter with its class and hand (`M22x1-6H-LH`).",
          "type": [
            "string",
            "null"
          ]
        },
        "thread_class": {
          "description": "The tapped thread's tolerance class as the Hole feature keeps it (`6H`, `2B`), when it has one.",
          "type": [
            "string",
            "null"
          ]
        },
        "thread_depth": {
          "description": "The thread's depth when the feature gives it one, from the face the hole starts on as the\nblind depth is: the feature's own thread depth (which starts below any counterbore or\ncountersink) plus that recess. Without one, the thread runs the hole's length.\nPresent whenever the feature sets one; the text drops it when it reaches the hole's floor.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        }
      },
      "required": [
        "count",
        "diameter",
        "extent",
        "form",
        "start",
        "start_face",
        "direction"
      ],
      "type": "object"
    },
    "ExtentResult": {
      "description": "How far a hole goes.",
      "oneOf": [
        {
          "description": "Through the material.",
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "type": {
              "const": "through",
              "type": "string"
            }
          },
          "required": [
            "type"
          ],
          "type": "object"
        },
        {
          "description": "To this depth below its start face (to the shoulder of a drill point), in mm.",
          "properties": {
            "depth": {
              "format": "double",
              "type": "number"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "type": {
              "const": "blind",
              "type": "string"
            }
          },
          "required": [
            "type",
            "depth"
          ],
          "type": "object"
        }
      ]
    },
    "FormResult": {
      "description": "The hole's form at its top, in mm and radians.",
      "oneOf": [
        {
          "description": "A plain hole, flat at the bottom when blind.",
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "type": {
              "const": "simple",
              "type": "string"
            }
          },
          "required": [
            "type"
          ],
          "type": "object"
        },
        {
          "description": "A drill point at the bottom of a blind hole.",
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "tip_angle": {
              "description": "The drill point's included angle.",
              "format": "double",
              "type": "number"
            },
            "type": {
              "const": "drilled",
              "type": "string"
            }
          },
          "required": [
            "type",
            "tip_angle"
          ],
          "type": "object"
        },
        {
          "description": "A counterbore at the top.",
          "properties": {
            "depth": {
              "description": "Its depth from the face the hole starts on.",
              "format": "double",
              "type": "number"
            },
            "diameter": {
              "description": "The counterbore's diameter.",
              "format": "double",
              "type": "number"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "type": {
              "const": "counterbore",
              "type": "string"
            }
          },
          "required": [
            "type",
            "diameter",
            "depth"
          ],
          "type": "object"
        },
        {
          "description": "A countersink at the top.",
          "properties": {
            "angle": {
              "description": "Its included angle.",
              "format": "double",
              "type": "number"
            },
            "diameter": {
              "description": "The countersink's diameter at the face the hole starts on.",
              "format": "double",
              "type": "number"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "type": {
              "const": "countersink",
              "type": "string"
            }
          },
          "required": [
            "type",
            "diameter",
            "angle"
          ],
          "type": "object"
        }
      ]
    },
    "HandResult": {
      "description": "Which way a tapped hole's thread turns.",
      "enum": [
        "right",
        "left"
      ],
      "type": "string"
    },
    "HoleResult": {
      "description": "The hole a callout names, by its ids as given.",
      "properties": {
        "feature": {
          "description": "The Hole feature's id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "point": {
          "description": "Its sketch point id, when the call named one.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "feature"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `drawing.hole_callout` returns.",
  "properties": {
    "callout": {
      "anyOf": [
        {
          "$ref": "#/$defs/CalloutValues"
        },
        {
          "type": "null"
        }
      ],
      "description": "What it says, when resolved."
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "hole": {
      "$ref": "#/$defs/HoleResult",
      "description": "The hole the call named."
    },
    "lines": {
      "description": "The callout's text, one line each.",
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "reason": {
      "description": "Why it failed or is lost.",
      "type": [
        "string",
        "null"
      ]
    },
    "status": {
      "description": "`resolved`, `suppressed` (the feature is), `failed` (it did not evaluate; a later feature\nremoved the hole, moved it some way other than `solid.move`, or changed its diameter or\ndepth; or it is in sheet metal, not supported yet) or `lost` (the feature or the point is\ngone; never moved to another hole). A string with these values, as the sibling drawing\nreplies' statuses are.",
      "type": "string"
    },
    "text": {
      "description": "The lines joined by newlines.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "hole",
    "status"
  ],
  "title": "CalloutResult",
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
