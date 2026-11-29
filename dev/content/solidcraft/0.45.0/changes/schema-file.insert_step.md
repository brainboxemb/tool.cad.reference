{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "file.insert_step — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-file.insert_step.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/file.insert_step.md)

[Current command](../commands/file.insert_step.md)

## Input: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /$defs/EnvelopeParam ` | **Not present** | `` {"description": "The envelopes `file.insert_step` can add.", "oneOf": [{"const": "box", "description": "A box around every body of the import, where each is placed.", "type": "string"}]} `` |
| ` /$defs/ReaderParam ` | See value pair 2 | See value pair 2 |
| ` /description ` | See value pair 3 | See value pair 3 |
| ` /properties/envelope ` | See value pair 4 | See value pair 4 |
| ` /properties/flatten ` | See value pair 5 | See value pair 5 |
| ` /properties/folder/description ` | `` "true puts an import that brings more than one item into the history (its Import feature\nand the rigid joints holding its parts) into a new history folder named `Group #N`.\nDefault: false." `` | `` "true puts an assembly's import (one with subcomponents) into a new history folder named\n`Group #N`.\nDefault: false." `` |
| ` /properties/reader ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/ReaderParam"}, {"type": "null"}], "description": "For a STEP (`.step`, `.stp`), FreeCAD or Rhino file (ignored for other files): which\nreader reads it, `solidcraft` (the default) or `cadmpeg`."} `` |

#### Value pair 2: ` /$defs/ReaderParam `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "description": "solidcraft (the default) is SolidCraft's own STEP reader, which keeps the STEP text (a FreeCAD or Rhino file is restated as STEP by cadmpeg's STEP writer first); cadmpeg reads cadmpeg's model straight into B-rep records, with no STEP text in between (a STEP file decoded by cadmpeg's STEP decoder), to compare the two. Matching ignores case and surrounding spaces.",
  "enum": [
    "solidcraft",
    "cadmpeg"
  ],
  "type": "string"
}
```

#### Value pair 3: ` /description `

**0.43.0**

```json
"Insert a STEP, IGES, FreeCAD or Rhino file into the design as an Import base feature, in a new component named after the file and placed in the active component. An assembly's products become nested components held as one rigid group until `component.unlock`, and a part the file places more than once becomes one component with an occurrence per placement."
```

**0.45.0**

```json
"Insert a STEP, IGES, FreeCAD or Rhino file into the design as an Import base feature, in a new component named after the file and placed in the active component. An assembly's products become nested components held as one rigid group until `component.unlock`, and a part the file places more than once becomes one component with an occurrence per placement. With `flatten`, every solid is a body of the import's own component instead, with no subcomponents or joints."
```

#### Value pair 4: ` /properties/envelope `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/EnvelopeParam"
    },
    {
      "type": "null"
    }
  ],
  "description": "`box` also adds the import's envelope: a Bounding Solid around every body it placed (its\nsubcomponents' at any depth), in the import's component and axes, named `<component>\nEnvelope` and hidden. It moves with the import; `inspect.clearance` and\n`inspect.interference` check it instead of the parts with `envelopes: true`. Default: none."
}
```

#### Value pair 5: ` /properties/flatten `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "description": "true brings every solid in as a body of the import's own component: no components below\nit, no occurrences and no joints, a part the file places several times one body per\nplacement where the file places it. Each body's name is prefixed with the outermost named\npart holding it (`R63: Terminal`), a placeholder name (empty, a bare number, or an\nexporter's `… STEP translator …`) giving way to its nearest named product's. Default:\nfalse (the file's assembly structure is kept).",
  "type": [
    "boolean",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /properties/envelope ` | **Not present** | `` {"description": "With `envelope`: the envelope body's name.", "type": ["string", "null"]} `` |
| ` /properties/group/description ` | `` "With `folder: true`: the history folder the import's feature and joints went into. Only\nwhen the import has joints to put in one." `` | `` "With `folder: true`: the history folder the import's feature went into. Only for an\nassembly's import." `` |
| ` /properties/rigid_joints ` | `` {"description": "How many rigid joints hold its contents together. Only when `subcomponents` is given.", "format": "uint", "minimum": 0, "type": ["integer", "null"]} `` | **Not present** |
| ` /properties/rigid_members ` | **Not present** | `` {"description": "How many occurrences its rigid group holds together. Only when `subcomponents` is given.", "format": "uint", "minimum": 0, "type": ["integer", "null"]} `` |

Native metadata comparison only; runtime compatibility is not verified.
