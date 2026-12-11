{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "drawing.scene — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-drawing.scene.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.scene.md)

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/SheetPaperScene/properties/groups/items/properties/items/items/anyOf ` | See value pair 1 | See value pair 1 |
| ` /$defs/SheetPaperScene/properties/groups/items/properties/kind/enum ` | ` ["drawing_border", "sheet_image", "view", "dimension", "note", "view_label", "centre_mark", "centre_line", "balloon", "parts_list", "revision_table", "fill", "sketch", "revision_tag", "title_block"] ` | ` ["drawing_border", "sheet_image", "view", "dimension", "note", "view_label", "centre_mark", "centre_line", "balloon", "parts_list", "revision_table", "fill", "sketch", "placed_symbol", "revision_tag", "title_block"] ` |

#### Value pair 1: ` /$defs/SheetPaperScene/properties/groups/items/properties/items/items/anyOf `

**0.57.0**

```json
[
  {
    "additionalProperties": false,
    "properties": {
      "closed": {
        "type": "boolean"
      },
      "kind": {
        "const": "stroke"
      },
      "path": {
        "items": {
          "$ref": "#/$defs/SheetPaperSegment"
        },
        "type": "array"
      },
      "pattern": {
        "additionalProperties": false,
        "properties": {
          "lengths_mm": {
            "items": {
              "exclusiveMinimum": 0,
              "maximum": 1000.0,
              "type": "number"
            },
            "maxItems": 12,
            "minItems": 2,
            "type": "array"
          },
          "phase_mm": {
            "minimum": 0,
            "type": "number"
          }
        },
        "required": [
          "lengths_mm",
          "phase_mm"
        ],
        "type": "object"
      },
      "width_mm": {
        "exclusiveMinimum": 0,
        "type": "number"
      }
    },
    "required": [
      "kind",
      "path",
      "closed",
      "width_mm"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "kind": {
        "const": "fill"
      },
      "region": {
        "additionalProperties": false,
        "properties": {
          "holes": {
            "items": {
              "additionalProperties": false,
              "properties": {
                "segs": {
                  "items": {
                    "$ref": "#/$defs/SheetPaperSegment"
                  },
                  "type": "array"
                }
              },
              "required": [
                "segs"
              ],
              "type": "object"
            },
            "type": "array"
          },
          "outer": {
            "additionalProperties": false,
            "properties": {
              "segs": {
                "items": {
                  "$ref": "#/$defs/SheetPaperSegment"
                },
                "type": "array"
              }
            },
            "required": [
              "segs"
            ],
            "type": "object"
          }
        },
        "required": [
          "outer",
          "holes"
        ],
        "type": "object"
      }
    },
    "required": [
      "kind",
      "region"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "kind": {
        "const": "picture"
      },
      "opacity": {
        "type": "number"
      },
      "rect": {
        "additionalProperties": false,
        "properties": {
          "max": {
            "items": {
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "min": {
            "items": {
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          }
        },
        "required": [
          "min",
          "max"
        ],
        "type": "object"
      },
      "source": {
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "kind",
      "source",
      "rect",
      "opacity"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "angle": {
        "type": "number"
      },
      "clusters": {
        "items": {
          "additionalProperties": false,
          "properties": {
            "glyphs": {
              "additionalProperties": false,
              "properties": {
                "end": {
                  "minimum": 0,
                  "type": "integer"
                },
                "start": {
                  "minimum": 0,
                  "type": "integer"
                }
              },
              "required": [
                "start",
                "end"
              ],
              "type": "object"
            },
            "text": {
              "additionalProperties": false,
              "properties": {
                "end": {
                  "minimum": 0,
                  "type": "integer"
                },
                "start": {
                  "minimum": 0,
                  "type": "integer"
                }
              },
              "required": [
                "start",
                "end"
              ],
              "type": "object"
            }
          },
          "required": [
            "glyphs",
            "text"
          ],
          "type": "object"
        },
        "type": "array"
      },
      "font": {
        "items": {
          "maximum": 255,
          "minimum": 0,
          "type": "integer"
        },
        "maxItems": 32,
        "minItems": 32,
        "type": "array"
      },
      "glyphs": {
        "items": {
          "additionalProperties": false,
          "properties": {
            "advance": {
              "type": "number"
            },
            "id": {
              "minimum": 0,
              "type": "integer"
            },
            "rise": {
              "type": "number"
            },
            "x": {
              "type": "number"
            }
          },
          "required": [
            "id",
            "x",
            "rise",
            "advance"
          ],
          "type": "object"
        },
        "type": "array"
      },
      "kind": {
        "const": "text"
      },
      "origin": {
        "items": {
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "rtl": {
        "type": "boolean"
      },
      "scale": {
        "type": "number"
      },
      "slant": {
        "type": "number"
      },
      "text": {
        "type": "string"
      }
    },
    "required": [
      "kind",
      "font",
      "scale",
      "origin",
      "angle",
      "slant",
      "glyphs",
      "text",
      "clusters",
      "rtl"
    ],
    "type": "object"
  }
]
```

**0.61.0**

```json
[
  {
    "additionalProperties": false,
    "properties": {
      "closed": {
        "type": "boolean"
      },
      "kind": {
        "const": "stroke"
      },
      "path": {
        "items": {
          "$ref": "#/$defs/SheetPaperSegment"
        },
        "type": "array"
      },
      "pattern": {
        "additionalProperties": false,
        "properties": {
          "lengths_mm": {
            "items": {
              "exclusiveMinimum": 0,
              "maximum": 1000.0,
              "type": "number"
            },
            "maxItems": 12,
            "minItems": 2,
            "type": "array"
          },
          "phase_mm": {
            "minimum": 0,
            "type": "number"
          }
        },
        "required": [
          "lengths_mm",
          "phase_mm"
        ],
        "type": "object"
      },
      "width_mm": {
        "exclusiveMinimum": 0,
        "type": "number"
      }
    },
    "required": [
      "kind",
      "path",
      "closed",
      "width_mm"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "kind": {
        "const": "fill"
      },
      "region": {
        "additionalProperties": false,
        "properties": {
          "holes": {
            "items": {
              "additionalProperties": false,
              "properties": {
                "segs": {
                  "items": {
                    "$ref": "#/$defs/SheetPaperSegment"
                  },
                  "type": "array"
                }
              },
              "required": [
                "segs"
              ],
              "type": "object"
            },
            "type": "array"
          },
          "outer": {
            "additionalProperties": false,
            "properties": {
              "segs": {
                "items": {
                  "$ref": "#/$defs/SheetPaperSegment"
                },
                "type": "array"
              }
            },
            "required": [
              "segs"
            ],
            "type": "object"
          }
        },
        "required": [
          "outer",
          "holes"
        ],
        "type": "object"
      }
    },
    "required": [
      "kind",
      "region"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "clip": {
        "anyOf": [
          {
            "additionalProperties": false,
            "properties": {
              "rect": {
                "additionalProperties": false,
                "properties": {
                  "max": {
                    "items": {
                      "type": "number"
                    },
                    "maxItems": 2,
                    "minItems": 2,
                    "type": "array"
                  },
                  "min": {
                    "items": {
                      "type": "number"
                    },
                    "maxItems": 2,
                    "minItems": 2,
                    "type": "array"
                  }
                },
                "required": [
                  "min",
                  "max"
                ],
                "type": "object"
              }
            },
            "required": [
              "rect"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "properties": {
              "circle": {
                "additionalProperties": false,
                "properties": {
                  "center": {
                    "items": {
                      "type": "number"
                    },
                    "maxItems": 2,
                    "minItems": 2,
                    "type": "array"
                  },
                  "radius": {
                    "exclusiveMinimum": 0,
                    "type": "number"
                  }
                },
                "required": [
                  "center",
                  "radius"
                ],
                "type": "object"
              }
            },
            "required": [
              "circle"
            ],
            "type": "object"
          }
        ]
      },
      "kind": {
        "const": "picture"
      },
      "opacity": {
        "type": "number"
      },
      "rect": {
        "additionalProperties": false,
        "properties": {
          "max": {
            "items": {
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "min": {
            "items": {
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          }
        },
        "required": [
          "min",
          "max"
        ],
        "type": "object"
      },
      "source": {
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "kind",
      "source",
      "rect",
      "opacity"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "angle": {
        "type": "number"
      },
      "clusters": {
        "items": {
          "additionalProperties": false,
          "properties": {
            "glyphs": {
              "additionalProperties": false,
              "properties": {
                "end": {
                  "minimum": 0,
                  "type": "integer"
                },
                "start": {
                  "minimum": 0,
                  "type": "integer"
                }
              },
              "required": [
                "start",
                "end"
              ],
              "type": "object"
            },
            "text": {
              "additionalProperties": false,
              "properties": {
                "end": {
                  "minimum": 0,
                  "type": "integer"
                },
                "start": {
                  "minimum": 0,
                  "type": "integer"
                }
              },
              "required": [
                "start",
                "end"
              ],
              "type": "object"
            }
          },
          "required": [
            "glyphs",
            "text"
          ],
          "type": "object"
        },
        "type": "array"
      },
      "font": {
        "items": {
          "maximum": 255,
          "minimum": 0,
          "type": "integer"
        },
        "maxItems": 32,
        "minItems": 32,
        "type": "array"
      },
      "glyphs": {
        "items": {
          "additionalProperties": false,
          "properties": {
            "advance": {
              "type": "number"
            },
            "id": {
              "minimum": 0,
              "type": "integer"
            },
            "rise": {
              "type": "number"
            },
            "x": {
              "type": "number"
            }
          },
          "required": [
            "id",
            "x",
            "rise",
            "advance"
          ],
          "type": "object"
        },
        "type": "array"
      },
      "kind": {
        "const": "text"
      },
      "origin": {
        "items": {
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "rtl": {
        "type": "boolean"
      },
      "scale": {
        "type": "number"
      },
      "slant": {
        "type": "number"
      },
      "text": {
        "type": "string"
      }
    },
    "required": [
      "kind",
      "font",
      "scale",
      "origin",
      "angle",
      "slant",
      "glyphs",
      "text",
      "clusters",
      "rtl"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
