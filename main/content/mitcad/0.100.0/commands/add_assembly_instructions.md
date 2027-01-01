{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "add_assembly_instructions",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/add_assembly_instructions.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/add_assembly_instructions.json)

Assembly instructions

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/add_assembly_instructions.json)

## Native command JSON Schema

Makes a drawing of assembly instructions of an explode view in one undo step: a cover (the design assembled and its name), parts pages (each different component once with picture, name, Bill of Materials number and count, library fasteners at 1:1) and a page for each step or for 2, 4 or 6 of them. The design is put together in the opposite order to the explode view, so step 1 is the view's last step. A step's picture shows what is in place before it light and what the step adds in its color, with trail lines ending in an arrowhead. The pages are ordinary sheets without a title block; they follow the design and the explode view, and keep what is added or moved on them. A step's note (edit\_explode\_view) is on its page. Result: drawing, name, component, sheets \[\{sheet, name, page: cover \| parts \| steps\}\], steps \[\{step, id, name, note, sheet, view, components \[\{component, name, number, count\}\]\}\], warnings (a step whose parts are hidden behind what is in place). model\_reference \{"section": "Assembly instructions"\}. Its reference: model\_reference \{"command": "add\_assembly\_instructions"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "add_assembly_instructions" ` | Yes |  |  |
| ` explode ` | ` string ` | Yes | The explode view, by name; it needs a step |  |
| ` cover ` | ` boolean ` | No | The cover | default: ` true ` |
| ` name ` | ` string ` | No | The drawing's name; the component's name with Instructions after it when left out, made free |  |
| ` orientation ` | ` string ` | No | The pages' orientation; portrait when left out | enum: ` ["landscape", "portrait"] ` |
| ` parts_page ` | ` boolean ` | No | The pages of the parts needed | default: ` true ` |
| ` size ` | ` string ` \| ` object ` | No | The sheet size: a named one, or \{"width", "height"\} in mm of the user's own (10 to 10 000 each way) |  |
| ` steps_per_page ` | ` integer ` | No | How many steps a page shows | default: ` 1 `; enum: ` [1, 2, 4, 6] ` |
| ` words ` | ` object ` | No | The pages' texts in another language than English; \{n\} stands for the number, the count or the scale |  |


### Structure: ` size `

- ` oneOf 1 ` — ` string `: enum: ` ["A4", "A3", "A2", "A1", "A0", "ANSI_A", "ANSI_B", "ANSI_C", "ANSI_D", "ANSI_E"] `
- ` oneOf 2 ` — ` object `
    - ` height ` — ` number ` (required in this object)
    - ` width ` — ` number ` (required in this object)

### Structure: ` words `

- ` actual_size ` — ` string `: On a parts page with fasteners: they are drawn at 1:1
- ` count ` — ` string `: How many of a part: \{n\} x
- ` cover ` — ` string `: The cover's sheet name: Cover
- ` number ` — ` string `: A part's number in the Bill of Materials: No. \{n\}
- ` page ` — ` string `: At a page's foot: Page \{n\}
- ` parts ` — ` string `: Over a parts page: Parts needed
- ` scale ` — ` string `: Under a fastener too large for the page at 1:1: Scale \{n\}
- ` step ` — ` string `: Over a step: Step \{n\}

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "add_assembly_instructions",
    "explode": "Explode1"
  },
  {
    "cmd": "add_assembly_instructions",
    "cover": false,
    "explode": "Explode1",
    "name": "Cabinet Instructions",
    "steps_per_page": 4
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Makes a drawing of assembly instructions of an explode view in one undo step: a cover (the design assembled and its name), parts pages (each different component once with picture, name, Bill of Materials number and count, library fasteners at 1:1) and a page for each step or for 2, 4 or 6 of them. The design is put together in the opposite order to the explode view, so step 1 is the view's last step. A step's picture shows what is in place before it light and what the step adds in its color, with trail lines ending in an arrowhead. The pages are ordinary sheets without a title block; they follow the design and the explode view, and keep what is added or moved on them. A step's note (edit_explode_view) is on its page. Result: drawing, name, component, sheets [{sheet, name, page: cover | parts | steps}], steps [{step, id, name, note, sheet, view, components [{component, name, number, count}]}], warnings (a step whose parts are hidden behind what is in place). model_reference {\"section\": \"Assembly instructions\"}. Its reference: model_reference {\"command\": \"add_assembly_instructions\"}.",
  "examples": [
    {
      "cmd": "add_assembly_instructions",
      "explode": "Explode1"
    },
    {
      "cmd": "add_assembly_instructions",
      "cover": false,
      "explode": "Explode1",
      "name": "Cabinet Instructions",
      "steps_per_page": 4
    }
  ],
  "properties": {
    "cmd": {
      "const": "add_assembly_instructions"
    },
    "cover": {
      "default": true,
      "description": "The cover",
      "type": "boolean"
    },
    "explode": {
      "description": "The explode view, by name; it needs a step",
      "type": "string"
    },
    "name": {
      "description": "The drawing's name; the component's name with Instructions after it when left out, made free",
      "type": "string"
    },
    "orientation": {
      "description": "The pages' orientation; portrait when left out",
      "enum": [
        "landscape",
        "portrait"
      ],
      "type": "string"
    },
    "parts_page": {
      "default": true,
      "description": "The pages of the parts needed",
      "type": "boolean"
    },
    "size": {
      "description": "The sheet size: a named one, or {\"width\", \"height\"} in mm of the user's own (10 to 10 000 each way)",
      "oneOf": [
        {
          "enum": [
            "A4",
            "A3",
            "A2",
            "A1",
            "A0",
            "ANSI_A",
            "ANSI_B",
            "ANSI_C",
            "ANSI_D",
            "ANSI_E"
          ],
          "type": "string"
        },
        {
          "properties": {
            "height": {
              "type": "number"
            },
            "width": {
              "type": "number"
            }
          },
          "required": [
            "width",
            "height"
          ],
          "type": "object"
        }
      ]
    },
    "steps_per_page": {
      "default": 1,
      "description": "How many steps a page shows",
      "enum": [
        1,
        2,
        4,
        6
      ],
      "type": "integer"
    },
    "words": {
      "additionalProperties": false,
      "description": "The pages' texts in another language than English; {n} stands for the number, the count or the scale",
      "properties": {
        "actual_size": {
          "description": "On a parts page with fasteners: they are drawn at 1:1",
          "type": "string"
        },
        "count": {
          "description": "How many of a part: {n} x",
          "type": "string"
        },
        "cover": {
          "description": "The cover's sheet name: Cover",
          "type": "string"
        },
        "number": {
          "description": "A part's number in the Bill of Materials: No. {n}",
          "type": "string"
        },
        "page": {
          "description": "At a page's foot: Page {n}",
          "type": "string"
        },
        "parts": {
          "description": "Over a parts page: Parts needed",
          "type": "string"
        },
        "scale": {
          "description": "Under a fastener too large for the page at 1:1: Scale {n}",
          "type": "string"
        },
        "step": {
          "description": "Over a step: Step {n}",
          "type": "string"
        }
      },
      "type": "object"
    }
  },
  "required": [
    "cmd",
    "explode"
  ],
  "title": "add_assembly_instructions",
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

Assembly instructions

| Command | Fields | Result |
| --- | --- | --- |
| `add_assembly_instructions` | `explode` (the explode view, by name), `name` (the drawing's; `<component> Instructions`, made free, when left out), `size` (A4 when left out), `orientation` (`portrait` when left out, or `landscape`), `steps_per_page` (1 when left out, 2, 4 or 6), `parts_page` (true), `cover` (true), `words` (the pages' texts in another language, below) | `drawing`, `name`, `component`, `sheets` `[{sheet, name, page}]` (`page`: `cover`, `parts` or `steps`), `steps` `[{step, id, name, note, sheet, view, components}]` (`components`: `[{component, name, number, count}]`, what the step adds), `warnings`; undo step `Add <name>` |

## Assembly instructions

```json
{"cmd": "add_assembly_instructions", "explode": "Explode1"}
{"cmd": "add_assembly_instructions", "explode": "Explode1", "steps_per_page": 4, "cover": false}
```

The drawing is of the explode view's component and an ordinary one: its
pages are sheets with base and detail views and text notes, without a frame,
a title block or dimensions, each with its number at the foot. It shows the
bodies the 3D view shows when it is made. The pictures made on the pages have
no label with their scale until one is given with `label`; a detail's is its
letter.
