{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_match_properties",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_match_properties.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_match_properties.json)

2D drafting \> Layers, line types and the Properties palette \> \`drafting\_match\_properties\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_match_properties.json)

## Native command JSON Schema

Match Properties (mitcad#4743, mitcad#5324): copies a source entity's properties onto entities of the same space, in one undo step: the general ones (layer, color, linetype, lineweight, linetype\_scale, transparency, plot\_style), or those named, the special ones too, each only between entities of the kinds that have it: text (a text's or multiline text's style and height; a text's width factor and oblique angle from a text), dimension (its style and overrides, laid out again), hatch (pattern, angle, scale and spacing, or the fill; its boundary stays), polyline (its width), viewport (its scale and frozen layers), table (its style), multileader (its style, leader type, arrow, landing, dogleg and gap). Entities on a locked layer are refused. Result: drawing, handles, and not\_copied: the named special properties no entity took (the source or every entity of another kind). Its reference: model\_reference \{"command": "drafting\_match\_properties"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_match_properties" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` handles ` | ` array ` of (` string `) | Yes | Entities' handles (hexadecimal digits) | minItems: ` 1 ` |
| ` source ` | ` string ` | Yes | An entity's handle (hexadecimal digits) |  |
| ` properties ` | ` array ` of (` string `) | No | Which properties; left out, the general ones (layer to plot\_style) |  |
| ` sheet ` | ` integer ` | No | A sheet (from 0): the entities of its paper space; left out, of the drawing's model space | minimum: ` 0 ` |


### Structure: ` handles `

- ` Array item ` — ` string `

### Structure: ` properties `

- ` Array item ` — ` string `: enum: ` ["layer", "color", "linetype", "lineweight", "linetype_scale", "transparency", "plot_style", "text", "dimension", "hatch", "polyline", "viewport", "table", "multileader"] `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_match_properties",
    "drawing": "D1",
    "handles": [
      "2B"
    ],
    "properties": [
      "layer",
      "color"
    ],
    "source": "2A"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Match Properties (mitcad#4743, mitcad#5324): copies a source entity's properties onto entities of the same space, in one undo step: the general ones (layer, color, linetype, lineweight, linetype_scale, transparency, plot_style), or those named, the special ones too, each only between entities of the kinds that have it: text (a text's or multiline text's style and height; a text's width factor and oblique angle from a text), dimension (its style and overrides, laid out again), hatch (pattern, angle, scale and spacing, or the fill; its boundary stays), polyline (its width), viewport (its scale and frozen layers), table (its style), multileader (its style, leader type, arrow, landing, dogleg and gap). Entities on a locked layer are refused. Result: drawing, handles, and not_copied: the named special properties no entity took (the source or every entity of another kind). Its reference: model_reference {\"command\": \"drafting_match_properties\"}.",
  "examples": [
    {
      "cmd": "drafting_match_properties",
      "drawing": "D1",
      "handles": [
        "2B"
      ],
      "properties": [
        "layer",
        "color"
      ],
      "source": "2A"
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_match_properties"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "handles": {
      "description": "Entities' handles (hexadecimal digits)",
      "items": {
        "type": "string"
      },
      "minItems": 1,
      "type": "array"
    },
    "properties": {
      "description": "Which properties; left out, the general ones (layer to plot_style)",
      "items": {
        "enum": [
          "layer",
          "color",
          "linetype",
          "lineweight",
          "linetype_scale",
          "transparency",
          "plot_style",
          "text",
          "dimension",
          "hatch",
          "polyline",
          "viewport",
          "table",
          "multileader"
        ],
        "type": "string"
      },
      "type": "array"
    },
    "sheet": {
      "description": "A sheet (from 0): the entities of its paper space; left out, of the drawing's model space",
      "minimum": 0,
      "type": "integer"
    },
    "source": {
      "description": "An entity's handle (hexadecimal digits)",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "source",
    "handles"
  ],
  "title": "drafting_match_properties",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

#### `drafting_match_properties`

```json
{"cmd": "drafting_match_properties", "drawing": "D1", "source": "2A",
 "handles": ["2B"], "properties": ["layer", "color"]}
```

- Copies the source's `layer`, `color`, `linetype`, `lineweight`,
  `linetype_scale`, `transparency` and `plot_style` (those named, else
  all) onto the entities. Refused for an entity on a locked layer.
- `properties` takes the special properties of the command line's Match
  Properties too, copied as it copies them, each only
  between entities of the kinds that have it: `text` (a text's or
  multiline text's style and height; a text's width factor and oblique
  angle from a text), `dimension` (its style and overrides, laid out
  again), `hatch` (pattern, angle, scale and spacing, or the solid or
  gradient fill; its boundary stays), `polyline` (its width), `viewport`
  (its scale and frozen layers; its center and size stay), `table` (its
  style) and `multileader` (its style, leader type, arrow and arrow size,
  landing, dogleg and landing gap). Left out, `properties` is the general
  ones only. One undo step. Answer: `drawing`, `handles`; `not_copied`
  (when there are any) lists the named special properties no entity took,
  because the source or every entity is of a kind without them.


### 2D drafting > Command line history, Undo and variables

**Match Properties** (`match_properties`, `MA`): *Source object* (picked,
or a point typed), then *Destination objects* until Enter or Esc, each
selection taking the source's properties (the source itself and objects
on locked layers left as they are; the line says how many took them).
*Settings* turns properties on or off for this run, one option each:
*Layer*, *Color*, *Line Type*, *Line Weight*, *Line Type Scale*,
*Transparency*, *Plot Style* (the general ones, those
`drafting_match_properties` copies when told nothing) and *Text* (a text's or
multiline text's style and height; a text's width factor and oblique
angle from a text), *Dimension* (its style and overrides, laid out
again), *Hatch* (pattern, angle, scale and spacing, or the fill),
*Polyline* (its width), *Viewport* (its scale and frozen layers),
*Table* (its style) and *Multileader* (its style, leader type, arrow,
landing, dogleg and gap), each copied only between objects of the kinds
that have it; Enter closes Settings. Every one is on at first.
