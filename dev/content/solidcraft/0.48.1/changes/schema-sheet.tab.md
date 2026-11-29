{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "sheet.tab — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-sheet.tab.html"
}

**Added** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Current command](../commands/sheet.tab.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "IdOrName": {
        "description": "A feature's id (a number) or its name.",
        "type": [
          "number",
          "string"
        ]
      },
      "Point2": {
        "anyOf": [
          {
            "items": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          {
            "properties": {
              "x": {
                "exclusiveMaximum": 1000000000.0,
                "exclusiveMinimum": -1000000000.0,
                "type": "number"
              },
              "y": {
                "exclusiveMaximum": 1000000000.0,
                "exclusiveMinimum": -1000000000.0,
                "type": "number"
              }
            },
            "required": [
              "x",
              "y"
            ],
            "type": "object"
          }
        ],
        "description": "A sketch point in mm: [x, y] or {\"x\", \"y\"}."
      },
      "Profiles": {
        "anyOf": [
          {
            "pattern": "^[Aa][Ll][Ll]$",
            "type": "string"
          },
          {
            "maximum": 18446744073709551615,
            "minimum": 0,
            "type": "integer"
          },
          {
            "items": {
              "maximum": 18446744073709551615,
              "minimum": 0,
              "type": "integer"
            },
            "maxItems": 10000,
            "minItems": 1,
            "type": "array"
          },
          {
            "items": {
              "properties": {
                "point": {
                  "$ref": "#/$defs/Point2"
                }
              },
              "required": [
                "point"
              ],
              "type": "object"
            },
            "maxItems": 10000,
            "minItems": 1,
            "type": "array"
          },
          {
            "items": {
              "anyOf": [
                {
                  "items": {
                    "type": "string"
                  },
                  "minItems": 1,
                  "type": "array"
                },
                {
                  "properties": {
                    "curves": {
                      "anyOf": [
                        {
                          "type": "string"
                        },
                        {
                          "items": {
                            "type": "string"
                          },
                          "minItems": 1,
                          "type": "array"
                        }
                      ]
                    }
                  },
                  "required": [
                    "curves"
                  ],
                  "type": "object"
                },
                {
                  "not": {
                    "required": [
                      "curves"
                    ]
                  },
                  "properties": {
                    "loops": {
                      "items": {
                        "properties": {
                          "curves": {
                            "anyOf": [
                              {
                                "type": "string"
                              },
                              {
                                "items": {
                                  "type": "string"
                                },
                                "minItems": 1,
                                "type": "array"
                              }
                            ]
                          },
                          "outer": {
                            "type": "boolean"
                          }
                        },
                        "required": [
                          "curves"
                        ],
                        "type": "object"
                      },
                      "minItems": 1,
                      "type": "array"
                    }
                  },
                  "required": [
                    "loops"
                  ],
                  "type": "object"
                }
              ]
            },
            "maxItems": 10000,
            "minItems": 1,
            "not": {
              "items": {
                "required": [
                  "point"
                ],
                "type": "object"
              }
            },
            "type": "array"
          },
          {
            "anyOf": [
              {
                "properties": {
                  "type": {
                    "enum": [
                      "whole_boundaries"
                    ]
                  }
                },
                "required": [
                  "type"
                ],
                "type": "object"
              },
              {
                "not": {
                  "properties": {
                    "type": {
                      "enum": [
                        "whole_boundaries"
                      ]
                    }
                  },
                  "required": [
                    "type"
                  ]
                },
                "properties": {
                  "offset_boundaries": {
                    "items": {
                      "maxLength": 512,
                      "minLength": 1,
                      "type": "string"
                    },
                    "maxItems": 128,
                    "minItems": 1,
                    "type": "array",
                    "uniqueItems": true
                  }
                },
                "required": [
                  "offset_boundaries"
                ],
                "type": "object"
              },
              {
                "not": {
                  "required": [
                    "offset_boundaries"
                  ]
                },
                "properties": {
                  "associations": {
                    "items": {
                      "maxLength": 512,
                      "minLength": 1,
                      "type": "string"
                    },
                    "maxItems": 128,
                    "minItems": 1,
                    "type": "array",
                    "uniqueItems": true
                  },
                  "type": {
                    "enum": [
                      "offset_boundaries"
                    ]
                  }
                },
                "required": [
                  "type",
                  "associations"
                ],
                "type": "object"
              }
            ],
            "description": "Internal selections written by the app."
          }
        ],
        "description": "Which sketch profiles to use: \"all\" (the default, any case), an index, or a list of indices, of {\"point\": [x, y]} inside a profile, or of curve selections (a list of curve ids, {\"curves\": [ids]} or {\"loops\": [...]}). Picks by index or point are stored by the curves around the profile."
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
    "description": "Add a tab to a sheet metal body: the closed profiles of a sketch drawn on a flat face of the\nsheet (either side, or in a plane level with one) join that panel through the sheet's\nthickness, part of its outline. The body stays one sheet: the tab unfolds with its panel (the\nflat pattern and DXF carry it), and later flanges, hems and folds can use its edges. Refused\nwhen the profile doesn't touch or overlap the face's outline, adds nothing to it, reaches into\na bend zone, or would overlap another panel once folded or in the flat pattern, and while the\nsheet is unfolded. Makes no body.",
    "properties": {
      "body": {
        "default": null,
        "description": "The sheet metal body to add the tab to. Default: the first sheet with a face in the\nsketch's plane that the profile meets.",
        "type": [
          "string",
          "null"
        ]
      },
      "body_name": {
        "default": null,
        "description": "The new body's name.",
        "type": [
          "string",
          "null"
        ]
      },
      "body_names": {
        "anyOf": [
          {
            "$ref": "#/$defs/StringList"
          },
          {
            "type": "null"
          }
        ],
        "description": "Names for the new bodies, in order."
      },
      "exact_regions": {
        "default": null,
        "description": "Each index or point pick in `profiles` is exactly the region it names. Without it, a pick\non a drawn profile that reference geometry (the face's projected outline) cuts into\nregions takes the whole drawn profile. The dialogs send `true`.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "name": {
        "default": null,
        "description": "The feature's name in the timeline.",
        "type": [
          "string",
          "null"
        ]
      },
      "participants": {
        "anyOf": [
          {
            "$ref": "#/$defs/StringList"
          },
          {
            "type": "null"
          }
        ],
        "description": "The bodies taking part, each an existing body or `*`; what that changes depends on the\nfeature."
      },
      "profiles": {
        "$ref": "#/$defs/Profiles",
        "description": "Which of the sketch's closed profiles make the tab. Default: all of them."
      },
      "sketch": {
        "$ref": "#/$defs/IdOrName",
        "description": "The tab's sketch, by id or name, drawn on a flat face of the sheet. Default: the active\nsketch, else the last one."
      }
    },
    "title": "TabParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "FeatureNotice": {
        "description": "Something a feature's result tells the user without stopping them, with an action to take.",
        "properties": {
          "action": {
            "$ref": "#/$defs/NoticeAction",
            "description": "The command that changes the feature as the notice offers."
          },
          "contact": {
            "description": "How the bodies split off touched the others: `along_edge`, `at_point` or `touching` (along\na line or at a point their boundaries don't hold).",
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "message": {
            "description": "The text to show.",
            "type": "string"
          }
        },
        "required": [
          "message",
          "contact",
          "action"
        ],
        "type": "object"
      },
      "NoticeAction": {
        "description": "A command a notice offers to run.",
        "properties": {
          "command": {
            "description": "The command's id.",
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "label": {
            "description": "The action's label.",
            "type": "string"
          },
          "params": {
            "description": "Its parameters."
          }
        },
        "required": [
          "label",
          "command",
          "params"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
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
    "title": "FeatureResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
