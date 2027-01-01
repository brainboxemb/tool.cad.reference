{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.set",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.set.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.set.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.set.json)

**Typed schema status:** Input — Available; Output — Native null.

[Recorded upstream source (5aa5a232)](https://github.com/tangency-labs/solidcraft/tree/5aa5a2321c2b3c37799ce69174d7ccbf438618ff)

## Input JSON Schema

Change the open drawing's own settings: one undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` alternate_unit ` | [` SecondUnitParam `](#input-json-schema-type-secondunitparam) \| ` null ` | No | The second unit its dimensions' lengths show (#22084), or \`null\` for none. |  |
| ` dates ` | ` string ` | No | How its revision dates show (#22084). | enum: ` ["iso", "day_month_year_slash", "month_day_year_slash", "day_month_year_dot", "computer"] ` |
| ` font ` | ` string ` | No | The font family its text is set in, by name, never a file ("": the built-in font). |  |
| ` fraction_denominator ` | ` integer ` | No | For \`fractional\_inch\`: 2, 4, 8, 16, 32 or 64, the fraction a length is rounded to. | minimum: ` 0 `; maximum: ` 255 `; format: ` "uint8" ` |
| ` language ` | ` string ` | No | Its content language, a BCP 47 tag. |  |
| ` length_format ` | ` string ` | No | How a dimension writes its length: \`decimal\`, or \`fractional\_inch\` (where the unit is the inch). |  |
| ` line_group ` | [` LineGroup `](#input-json-schema-type-linegroup) | No | The ISO 128 line group its lines are drawn in; a sheet or a view may choose another. |  |
| ` line_weights ` | ` not specified ` | No | Line weights by layer (\`visible\`, \`hidden\`, \`tangent\`, \`centre\`, \`dimension\`, \`section\_line\`, \`hatching\`, \`section\_outline\`, \`sketch\`): each a width in millimetres from 0.05 to 2.11, or text with \`mm\`, \`in\` or \`"\`; \`null\` for a layer follows the line group. |  |
| ` name ` | ` string ` | No |  |  |
| ` profile ` | [` DraftingProfileParam `](#input-json-schema-type-draftingprofileparam) | No | A built-in id or complete profile record, copied into this drawing to format its dimensions. |  |
| ` projection ` | ` string ` | No | Which every projected view follows. | enum: ` ["first", "third"] ` |
| ` revision_numbering ` | ` object ` | No | The number new revisions count from: rows already there stay as typed. |  |
| ` show_units ` | ` boolean ` | No | Whether a dimension writes the unit after its length, as \`80 mm\`. |  |
| ` tangent_edges ` | [` TangentEdges `](#input-json-schema-type-tangentedges) | No | Whether its views draw tangent edges unless a view chooses: hide or show. |  |
| ` text_height ` | ` number ` | No | The height its dimension texts are set at, in millimetres; a dimension may still set its own. | format: ` "double" ` |
| ` units ` | ` string ` | No | "follow\_model" (the model's unit), or one length unit such as "mm". |  |
| ` updates ` | ` string ` | No | When its views follow a changed model: automatic, or deferred (only on drawing.update). | enum: ` ["automatic", "deferred"] ` |
| ` view_letters_reuse ` | ` boolean ` | No | Whether a deleted view's letter is given again (true) or never (false). |  |


### Structure: ` alternate_unit `

- ` anyOf 1 ` — [` SecondUnitParam `](#input-json-schema-type-secondunitparam)
- ` anyOf 2 ` — ` null `

### Structure: ` revision_numbering `

- ` start ` — ` integer ` (required in this object): enum: ` [0, 1] `

### Referenced types

#### Input JSON Schema type DraftingProfileParam

` string ` \| ` object `



- ` oneOf 1 ` — ` string `: enum: ` ["iso_decimal_point", "iso_129_1", "asme_y14_5"] `
- ` oneOf 2 ` — ` object `
    - ` angle_decimals ` — ` integer ` (required in this object): minimum: ` 0 `; maximum: ` 8 `
    - ` border_zones ` — ` object \| null `
        - ` cap_mm ` — ` number ` (required in this object): minimum: ` 2 `; maximum: ` 5000 `
        - ` min_cap_mm ` — ` number ` (required in this object): minimum: ` 2 `; maximum: ` 5000 `
        - ` strip_mm ` — ` number ` (required in this object): minimum: ` 1 `; maximum: ` 5000 `
        - ` tight_strip_mm ` — ` number ` (required in this object): minimum: ` 1 `; maximum: ` 5000 `
    - ` edition ` — ` string ` (required in this object): maxLength: ` 128 `
    - ` general_tolerance ` — ` "none" ` \| ` object ` \| ` object `
        - ` oneOf 1 ` — ` "none" `
        - ` oneOf 2 ` — ` object `
            - ` by_decimals ` — ` object ` (required in this object)
                - Further nesting: see exact JSON Schema.
        - ` oneOf 3 ` — ` object `
            - ` by_range ` — ` object ` (required in this object)
                - Further nesting: see exact JSON Schema.
    - ` id ` — ` string ` (required in this object): pattern: ` "^[a-z][a-z0-9_]{0,63}$" `
    - ` length_decimals ` — ` integer ` (required in this object): minimum: ` 0 `; maximum: ` 8 `
    - ` name ` — ` string ` (required in this object): minLength: ` 1 `; maxLength: ` 128 `
    - ` number ` — ` object ` (required in this object)
        - ` groups ` — ` boolean `
        - ` leading_zero ` — ` boolean `
        - ` marker ` — ` enum `: enum: ` ["point", "comma"] `
        - ` ties ` — ` enum `: enum: ` ["half_even", "half_away_from_zero"] `
        - ` trailing_zeros ` — ` boolean `
    - ` repeat ` — ` enum ` (required in this object): enum: ` ["times", "x"] `
    - ` tolerance_decimals ` — ` integer ` (required in this object): minimum: ` 0 `; maximum: ` 8 `
    - ` trailing_zeros_outside_mm ` — ` boolean `
    - ` version ` — ` integer ` (required in this object): minimum: ` 1 `; maximum: ` 4294967295 `

#### Input JSON Schema type LineGroup

` string `

An ISO 128 line group, by its wide line in millimetres. enum: ` ["0.25", "0.35", "0.5", "0.7", "1", "1.4", "2"] `


#### Input JSON Schema type SecondUnitParam

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` decimals ` | ` integer ` | Yes |  | minimum: ` 0 `; maximum: ` 8 ` |
| ` place ` | ` string ` | Yes | after the first value, in brackets, or on a line under it | enum: ` ["brackets", "below"] ` |
| ` unit ` | ` string ` | Yes | a length unit, such as in or mm |  |


#### Input JSON Schema type TangentEdges

` string `

Edges where faces meet smoothly: hide (the default) or show. enum: ` ["hide", "show"] `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "DraftingProfileParam": {
      "oneOf": [
        {
          "enum": [
            "iso_decimal_point",
            "iso_129_1",
            "asme_y14_5"
          ],
          "type": "string"
        },
        {
          "additionalProperties": false,
          "properties": {
            "angle_decimals": {
              "maximum": 8,
              "minimum": 0,
              "type": "integer"
            },
            "border_zones": {
              "additionalProperties": false,
              "properties": {
                "cap_mm": {
                  "maximum": 5000,
                  "minimum": 2,
                  "type": "number"
                },
                "min_cap_mm": {
                  "maximum": 5000,
                  "minimum": 2,
                  "type": "number"
                },
                "strip_mm": {
                  "maximum": 5000,
                  "minimum": 1,
                  "type": "number"
                },
                "tight_strip_mm": {
                  "maximum": 5000,
                  "minimum": 1,
                  "type": "number"
                }
              },
              "required": [
                "cap_mm",
                "min_cap_mm",
                "strip_mm",
                "tight_strip_mm"
              ],
              "type": [
                "object",
                "null"
              ]
            },
            "edition": {
              "maxLength": 128,
              "type": "string"
            },
            "general_tolerance": {
              "oneOf": [
                {
                  "const": "none"
                },
                {
                  "additionalProperties": false,
                  "properties": {
                    "by_decimals": {
                      "additionalProperties": false,
                      "properties": {
                        "angle": {
                          "type": [
                            "number",
                            "null"
                          ]
                        },
                        "linear": {
                          "items": {
                            "additionalProperties": false,
                            "properties": {
                              "decimals": {
                                "maximum": 8,
                                "minimum": 0,
                                "type": "integer"
                              },
                              "deviation": {
                                "type": "number"
                              }
                            },
                            "required": [
                              "decimals",
                              "deviation"
                            ],
                            "type": "object"
                          },
                          "type": "array"
                        },
                        "unit": {
                          "type": "string"
                        }
                      },
                      "required": [
                        "unit",
                        "linear"
                      ],
                      "type": "object"
                    }
                  },
                  "required": [
                    "by_decimals"
                  ],
                  "type": "object"
                },
                {
                  "additionalProperties": false,
                  "properties": {
                    "by_range": {
                      "additionalProperties": false,
                      "properties": {
                        "angle": {
                          "type": [
                            "number",
                            "null"
                          ]
                        },
                        "ranges": {
                          "items": {
                            "additionalProperties": false,
                            "properties": {
                              "deviation": {
                                "type": "number"
                              },
                              "up_to": {
                                "type": [
                                  "number",
                                  "null"
                                ]
                              }
                            },
                            "required": [
                              "deviation"
                            ],
                            "type": "object"
                          },
                          "type": "array"
                        },
                        "unit": {
                          "type": "string"
                        }
                      },
                      "required": [
                        "unit",
                        "ranges"
                      ],
                      "type": "object"
                    }
                  },
                  "required": [
                    "by_range"
                  ],
                  "type": "object"
                }
              ]
            },
            "id": {
              "pattern": "^[a-z][a-z0-9_]{0,63}$",
              "type": "string"
            },
            "length_decimals": {
              "maximum": 8,
              "minimum": 0,
              "type": "integer"
            },
            "name": {
              "maxLength": 128,
              "minLength": 1,
              "type": "string"
            },
            "number": {
              "additionalProperties": false,
              "properties": {
                "groups": {
                  "type": "boolean"
                },
                "leading_zero": {
                  "type": "boolean"
                },
                "marker": {
                  "enum": [
                    "point",
                    "comma"
                  ]
                },
                "ties": {
                  "enum": [
                    "half_even",
                    "half_away_from_zero"
                  ]
                },
                "trailing_zeros": {
                  "type": "boolean"
                }
              },
              "type": "object"
            },
            "repeat": {
              "enum": [
                "times",
                "x"
              ]
            },
            "tolerance_decimals": {
              "maximum": 8,
              "minimum": 0,
              "type": "integer"
            },
            "trailing_zeros_outside_mm": {
              "type": "boolean"
            },
            "version": {
              "maximum": 4294967295,
              "minimum": 1,
              "type": "integer"
            }
          },
          "required": [
            "id",
            "version",
            "name",
            "edition",
            "number",
            "length_decimals",
            "angle_decimals",
            "tolerance_decimals",
            "repeat"
          ],
          "type": "object"
        }
      ]
    },
    "LineGroup": {
      "description": "An ISO 128 line group, by its wide line in millimetres.",
      "enum": [
        "0.25",
        "0.35",
        "0.5",
        "0.7",
        "1",
        "1.4",
        "2"
      ],
      "type": "string"
    },
    "SecondUnitParam": {
      "additionalProperties": false,
      "properties": {
        "decimals": {
          "maximum": 8,
          "minimum": 0,
          "type": "integer"
        },
        "place": {
          "description": "after the first value, in brackets, or on a line under it",
          "enum": [
            "brackets",
            "below"
          ],
          "type": "string"
        },
        "unit": {
          "description": "a length unit, such as in or mm",
          "type": "string"
        }
      },
      "required": [
        "unit",
        "decimals",
        "place"
      ],
      "type": "object"
    },
    "TangentEdges": {
      "description": "Edges where faces meet smoothly: hide (the default) or show.",
      "enum": [
        "hide",
        "show"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Change the open drawing's own settings: one undo step.",
  "properties": {
    "alternate_unit": {
      "anyOf": [
        {
          "$ref": "#/$defs/SecondUnitParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "The second unit its dimensions' lengths show (#22084), or `null` for none."
    },
    "dates": {
      "description": "How its revision dates show (#22084).",
      "enum": [
        "iso",
        "day_month_year_slash",
        "month_day_year_slash",
        "day_month_year_dot",
        "computer"
      ],
      "type": "string"
    },
    "font": {
      "description": "The font family its text is set in, by name, never a file (\"\": the built-in font).",
      "type": "string"
    },
    "fraction_denominator": {
      "description": "For `fractional_inch`: 2, 4, 8, 16, 32 or 64, the fraction a length is rounded to.",
      "format": "uint8",
      "maximum": 255,
      "minimum": 0,
      "type": "integer"
    },
    "language": {
      "description": "Its content language, a BCP 47 tag.",
      "type": "string"
    },
    "length_format": {
      "description": "How a dimension writes its length: `decimal`, or `fractional_inch` (where the unit is the inch).",
      "type": "string"
    },
    "line_group": {
      "$ref": "#/$defs/LineGroup",
      "description": "The ISO 128 line group its lines are drawn in; a sheet or a view may choose another."
    },
    "line_weights": {
      "description": "Line weights by layer (`visible`, `hidden`, `tangent`, `centre`, `dimension`,\n`section_line`, `hatching`, `section_outline`, `sketch`): each a width in millimetres from 0.05 to 2.11, or text\nwith `mm`, `in` or `\"`; `null` for a layer follows the line group."
    },
    "name": {
      "type": "string"
    },
    "profile": {
      "$ref": "#/$defs/DraftingProfileParam",
      "description": "A built-in id or complete profile record, copied into this drawing to format its dimensions."
    },
    "projection": {
      "description": "Which every projected view follows.",
      "enum": [
        "first",
        "third"
      ],
      "type": "string"
    },
    "revision_numbering": {
      "additionalProperties": false,
      "description": "The number new revisions count from: rows already there stay as typed.",
      "properties": {
        "start": {
          "enum": [
            0,
            1
          ],
          "type": "integer"
        }
      },
      "required": [
        "start"
      ],
      "type": "object"
    },
    "show_units": {
      "description": "Whether a dimension writes the unit after its length, as `80 mm`.",
      "type": "boolean"
    },
    "tangent_edges": {
      "$ref": "#/$defs/TangentEdges",
      "description": "Whether its views draw tangent edges unless a view chooses: hide or show."
    },
    "text_height": {
      "description": "The height its dimension texts are set at, in millimetres; a dimension may still set its own.",
      "format": "double",
      "type": "number"
    },
    "units": {
      "description": "\"follow_model\" (the model's unit), or one length unit such as \"mm\".",
      "type": "string"
    },
    "updates": {
      "description": "When its views follow a changed model: automatic, or deferred (only on drawing.update).",
      "enum": [
        "automatic",
        "deferred"
      ],
      "type": "string"
    },
    "view_letters_reuse": {
      "description": "Whether a deleted view's letter is given again (true) or never (false).",
      "type": "boolean"
    }
  },
  "title": "DrawingSetParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Upstream returned null: no typed schema is published for this field.

## Registry metadata

Native parameter summary:

```text
name?, profile?: a built-in drafting profile id or complete profile record, copied to this drawing and used to format its dimensions. language?: a BCP 47 tag; a drawing saved before the words SolidCraft gives a sheet followed it prints them as it did until its language or profile is set, units?: "follow_model" or one length unit such as "mm", projection?: first or third (angle), which every projected view follows, updates?: automatic, or deferred: its views follow a changed model only on drawing.update, font?: the font family its text is set in, by name, never a file ("": the built-in font). text_height?: the height its dimension texts are set at, in millimetres, 1 to 50 (default: 3.5); a dimension may still set a height of its own. line_group?: the ISO 128 line group its lines are drawn in, by its wide line: 0.25, 0.35, 0.5, 0.7, 1, 1.4 or 2; a sheet or a view may choose another. line_weights?: {layer: width or null}, merged into the ones it has, a width for any of its layers of lines (visible, hidden, tangent, centre, dimension, section_line, hatching, section_outline: the outline of the material a section cuts, drawn only with a weight of its own, sketch) drawn instead of the line group's: a number of millimetres from 0.05 to 2.11, or text such as "0.014 in"; null for a layer follows the line group again, null for the whole object clears them all; a sheet may set its own. tangent_edges?: hide or show, whether its views draw edges where faces meet smoothly (a view's own choice wins). revision_numbering?: {start: 0 or 1}, the number new revisions count from: rows already there stay as typed. view_letters_reuse?: whether a deleted view's letter is given again (true, the default) or never (false). length_format?: how a dimension writes a length: decimal (the default), or fractional_inch, as 1 3/8 where the drawing's unit is the inch; fraction_denominator?: 2, 4, 8, 16 (the default), 32 or 64, what fractional_inch rounds to. show_units?: whether a dimension writes the unit after its length, as 80 mm or 3 1/8 in (default: false); after a tolerance, before a fit, and with the number where its own text says {value}; angles keep their degree sign. alternate_unit?: the second unit its dimensions' lengths show (#22084): {unit: a length unit such as in or mm, decimals: 0 to 8, place: brackets (after the first value, as 25 [0.984 in]) or below (on a line under it)}, or null for none (the default). dates?: how its revision dates show: iso (2026-12-21, what a new drawing has), day_month_year_slash (21/12/2026), month_day_year_slash (12/21/2026) or day_month_year_dot (21.12.2026), a day typed in that format stored as ISO and other text as typed; or computer, what a drawing saved before formats has: every date as typed, those the app fills in written as the computer's region writes them. One undo step.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "settings",
  "id": "drawing.set",
  "label": "Drawing Settings",
  "panel": "",
  "params": "name?, profile?: a built-in drafting profile id or complete profile record, copied to this drawing and used to format its dimensions. language?: a BCP 47 tag; a drawing saved before the words SolidCraft gives a sheet followed it prints them as it did until its language or profile is set, units?: \"follow_model\" or one length unit such as \"mm\", projection?: first or third (angle), which every projected view follows, updates?: automatic, or deferred: its views follow a changed model only on drawing.update, font?: the font family its text is set in, by name, never a file (\"\": the built-in font). text_height?: the height its dimension texts are set at, in millimetres, 1 to 50 (default: 3.5); a dimension may still set a height of its own. line_group?: the ISO 128 line group its lines are drawn in, by its wide line: 0.25, 0.35, 0.5, 0.7, 1, 1.4 or 2; a sheet or a view may choose another. line_weights?: {layer: width or null}, merged into the ones it has, a width for any of its layers of lines (visible, hidden, tangent, centre, dimension, section_line, hatching, section_outline: the outline of the material a section cuts, drawn only with a weight of its own, sketch) drawn instead of the line group's: a number of millimetres from 0.05 to 2.11, or text such as \"0.014 in\"; null for a layer follows the line group again, null for the whole object clears them all; a sheet may set its own. tangent_edges?: hide or show, whether its views draw edges where faces meet smoothly (a view's own choice wins). revision_numbering?: {start: 0 or 1}, the number new revisions count from: rows already there stay as typed. view_letters_reuse?: whether a deleted view's letter is given again (true, the default) or never (false). length_format?: how a dimension writes a length: decimal (the default), or fractional_inch, as 1 3/8 where the drawing's unit is the inch; fraction_denominator?: 2, 4, 8, 16 (the default), 32 or 64, what fractional_inch rounds to. show_units?: whether a dimension writes the unit after its length, as 80 mm or 3 1/8 in (default: false); after a tolerance, before a fit, and with the number where its own text says {value}; angles keep their degree sign. alternate_unit?: the second unit its dimensions' lengths show (#22084): {unit: a length unit such as in or mm, decimals: 0 to 8, place: brackets (after the first value, as 25 [0.984 in]) or below (on a line under it)}, or null for none (the default). dates?: how its revision dates show: iso (2026-12-21, what a new drawing has), day_month_year_slash (21/12/2026), month_day_year_slash (12/21/2026) or day_month_year_dot (21.12.2026), a day typed in that format stored as ISO and other text as typed; or computer, what a drawing saved before formats has: every date as typed, those the app fills in written as the computer's region writes them. One undo step.",
  "ribbon": [],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | metadata changed | input: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | metadata changed | input: modified |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | input: modified |
| 0.56.0 | metadata changed | input: modified |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | unchanged |
| 0.45.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
