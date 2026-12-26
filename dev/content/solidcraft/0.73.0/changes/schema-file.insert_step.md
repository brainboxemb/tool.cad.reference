{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "file.insert_step — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-file.insert_step.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/file.insert_step.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/ReaderParam/description ` | See value pair 1 | See value pair 1 |
| ` /description ` | See value pair 2 | See value pair 2 |
| ` /properties/translate/description ` | ` "Importer placement, as component.insert_design accepts it." ` | `` "Translation in mm (`[x, y, z]` or `{\"x\", \"y\", \"z\"}`), applied after `up` as\n`component.insert_design` accepts it (also with `split_to_files`). Not with `matrix`." `` |

#### Value pair 1: ` /$defs/ReaderParam/description `

**0.61.0**

```json
"solidcraft (the default) is SolidCraft's own STEP or IGES reader, which keeps the STEP text (an IGES file is restated as STEP; a FreeCAD or Rhino file is restated as STEP by cadmpeg's STEP writer first); cadmpeg reads cadmpeg's model straight into B-rep records, with no STEP text in between (a STEP or IGES file decoded by cadmpeg's STEP or IGES decoder), to compare the two. Matching ignores case and surrounding spaces."
```

**0.73.0**

```json
"solidcraft (the default) is SolidCraft's own STEP or IGES reader, which keeps the STEP text (an IGES file is restated as STEP; a FreeCAD or Rhino file is restated as STEP by cadmpeg's STEP writer first); cadmpeg reads cadmpeg's model straight into B-rep records, with no STEP text in between (a STEP or IGES file decoded by cadmpeg's STEP or IGES decoder), to compare the two. A Creo file is always read by cadmpeg straight into B-rep records. Matching ignores case and surrounding spaces."
```

#### Value pair 2: ` /description `

**0.61.0**

```json
"Insert a STEP, IGES, FreeCAD or Rhino file into the design as an Import base feature, in a new component named after the file and placed in the active component. An assembly's products become nested components held as one rigid group until `component.unlock`, and a part the file places more than once becomes one component with an occurrence per placement. With `flatten`, every solid is a body of the import's own component instead, with no subcomponents or joints."
```

**0.73.0**

```json
"Insert a STEP, IGES, FreeCAD, Rhino or Creo file into the design as an Import base feature, in a new component named after the file and placed in the active component. An assembly's products become nested components held as one rigid group until `component.unlock`, and a part the file places more than once becomes one component with an occurrence per placement. With `flatten`, every solid is a body of the import's own component instead, with no subcomponents or joints."
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/InsertDesignResult/properties/angle_note ` | **Not present** | `` {"description": "When `angle` was a plain number: that it was read as radians, the turn in degrees, and\nhow to give degrees instead.", "type": ["string", "null"]} `` |
| ` /$defs/StepInserted/properties/transform/description ` | `` "With `matrix`: the import's placement in the active component after the move, as the design\nstores a placement: 4 rows of 4 numbers, its translation in the last row." `` | `` "With `matrix` or `translate` (without `split_to_files`): the import's placement in the\nactive component after the move, as the design stores a placement: 4 rows of 4 numbers, its\ntranslation in the last row." `` |
| ` /$defs/StepInserted/properties/warnings/description ` | ` "What the file reader noticed and put right." ` | ` "What the file reader noticed and put right, then each part SMLib's check of the parts\nfinds needs repair (when the session waits for that check)." ` |

Native metadata comparison only; runtime compatibility is not verified.
