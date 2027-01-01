{
  "referenceBackend": "solidcraft",
  "referenceCategory": "file",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "file.insert_step",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/file.insert_step.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/file.insert_step.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/file.insert_step.json)

## Input JSON Schema

Insert a STEP, IGES, FreeCAD, Rhino or Creo file into the design as an Import base feature, in a new component named after the file and placed in the active component. An assembly's products become nested components held as one rigid group until \`component.unlock\`, and a part the file places more than once becomes one component with an occurrence per placement. With \`flatten\`, every solid is a body of the import's own component instead, with no subcomponents or joints.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string ` | Yes | The file to insert: \`.step\`, \`.stp\`, \`.stpz\` or \`.step.gz\` (a packed STEP file), \`.stpx\` (STEP XML), \`.igs\`, \`.iges\`, \`.fcstd\` or \`.3dm\` (any case), not blank and fewer than 4096 UTF-8 bytes; also accepts files an installed importer reads. | maxLength: ` 4095 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" ` |
| ` angle ` | [` MoveAngle `](#input-json-schema-type-moveangle) \| ` null ` | No | Importer placement, as component.insert\_design accepts it. |  |
| ` axis ` | [` Direction3 `](#input-json-schema-type-direction3) \| ` null ` | No | Importer placement, as component.insert\_design accepts it. |  |
| ` body_index ` | ` integer \| null ` | No | For a STEP file (\`.step\`, \`.stp\`) read by SolidCraft's own reader: import only the body occurrence with this zero-based index, in the reader's order. A body that cannot be read keeps its index, and each placement of a repeated part has an index of its own. An index past the last, or a file or reader that cannot select, is refused. Default: every body. | default: ` null `; minimum: ` 0 `; format: ` "uint" ` |
| ` envelope ` | [` EnvelopeParam `](#input-json-schema-type-envelopeparam) \| ` null ` | No | \`box\` also adds the import's envelope: a Bounding Solid around every body it placed (its subcomponents' at any depth), in the import's component and axes, named \`\<component\> Envelope\` and hidden. It moves with the import; \`inspect.clearance\` and \`inspect.interference\` check it instead of the parts with \`envelopes: true\`. Default: none. |  |
| ` flatten ` | ` boolean \| null ` | No | true brings every solid in as a body of the import's own component: no components below it, no occurrences and no joints, a part the file places several times one body per placement where the file places it. Each body's name is prefixed with the outermost named part holding it (\`R63: Terminal\`), a placeholder name (empty, a bare number, or an exporter's \`… STEP translator …\`) giving way to its nearest named product's. Default: false (the file's assembly structure is kept). |  |
| ` folder ` | ` boolean \| null ` | No | true puts an assembly's import (one with subcomponents) into a new history folder named \`Group #N\`. Default: false. |  |
| ` format ` | ` string \| null ` | No | Importer id; applies only to files outside the built-in STEP family. | default: ` null ` |
| ` history ` | [` HistoryParam `](#input-json-schema-type-historyparam) \| ` null ` | No | For a FreeCAD file: its sketches and features rebuilt as SolidCraft features (the default), or only its solids as one Import feature. |  |
| ` link ` | ` boolean \| null ` | No | Keep a STEP source link for Update Links (default true). False keeps an independent copy; without a disk path the web app keeps a copy. |  |
| ` matrix ` | [` MoveMatrixExprs `](#input-json-schema-type-movematrixexprs) \| ` null ` | No | Where the import goes in the active component, as a rigid move applied after \`up\`: a row-major 3×4 (12 numbers) or 4×4 (16 numbers) matrix, flat or as rows, as \`occurrence.move\` takes it; its translation column may be length expressions that name parameters, which the import then follows (#8192). The reply gives the placement it made as \`transform\`. |  |
| ` name ` | ` string \| null ` | No | The Import feature's name, and the new component's. Default (also when blank): the root product's name in the file, else the file's. | default: ` null ` |
| ` names ` | [` NamesParam `](#input-json-schema-type-namesparam) \| ` null ` | No | What the file's bodies are named after: \`auto\` (the default), \`solid\`, \`product\` or \`instance\`. |  |
| ` options ` | ` object \| null ` | No | Options passed to the importer. | default: ` null ` |
| ` origin ` | [` Point3 `](#input-json-schema-type-point3) \| ` null ` | No | Importer placement, as component.insert\_design accepts it. |  |
| ` overwrite ` | ` boolean \| null ` | No | With \`split\_to\_files\`: replace an existing \`.sc\` at the same path. Default: false (refused). |  |
| ` parent ` | [` ComponentRef `](#input-json-schema-type-componentref) \| ` null ` | No | Importer placement, as component.insert\_design accepts it. |  |
| ` pmi ` | ` boolean \| null ` | No | For a STEP file read by SolidCraft's own reader: true brings its AP242 semantic PMI in as model annotations (datums and geometric tolerances on the imported faces and edges, on a new annotation plane of each component whose bodies have some), as \`file.export\_step\` with \`pmi: true\` writes it. Table records appear separately in the reply. Default: false. |  |
| ` reader ` | [` ReaderParam `](#input-json-schema-type-readerparam) \| ` null ` | No | For a STEP (\`.step\`, \`.stp\`), IGES (\`.igs\`, \`.iges\`), FreeCAD or Rhino file (ignored for other files): which reader reads it, \`solidcraft\` (the default) or \`cadmpeg\`. |  |
| ` split_folder ` | ` string \| null ` | No | With \`split\_to\_files\`: folder for the written \`.sc\` files. Default: the STEP file's directory. | default: ` null ` |
| ` split_to_files ` | ` boolean \| null ` | No | On a STEP file (\`.step\` / \`.stp\`): true writes each leaf product once as a \`.sc\` and each assembly as a \`.sc\` that links its children, under \`split\_folder\`, then inserts the top assembly. Mutually exclusive with \`flatten\`. Default: false. |  |
| ` structure ` | ` boolean \| null ` | No | With \`split\_to\_files\`: true (the default when splitting) keeps each linked assembly's components, as \`component.insert\_design\` with \`structure: true\`. False puts every body of a linked assembly into that one component. Refused without \`split\_to\_files\`. |  |
| ` tolerance ` | ` not specified ` | No | With \`matrix\` only: the largest accepted \|RᵀR − I\| per entry, above 0 and at most 0.001. Default: 1e-9. Read nowhere else, and \`matrix::rigid\` is the one that refuses both. |  |
| ` translate ` | [` Translation `](#input-json-schema-type-translation) \| ` null ` | No | Translation in mm (\`\[x, y, z\]\` or \`\{"x", "y", "z"\}\`), applied after \`up\` as \`component.insert\_design\` accepts it (also with \`split\_to\_files\`). Not with \`matrix\`. |  |
| ` up ` | [` UpParam `](#input-json-schema-type-upparam) \| ` null ` | No | Which way is up in the file: \`z\` (its axes are kept, the default) or \`y\` (the file has Y up, so the import's component is turned a quarter turn about X and its Y becomes Z). |  |


### Structure: ` angle `

- ` anyOf 1 ` — [` MoveAngle `](#input-json-schema-type-moveangle)
- ` anyOf 2 ` — ` null `

### Structure: ` axis `

- ` anyOf 1 ` — [` Direction3 `](#input-json-schema-type-direction3)
- ` anyOf 2 ` — ` null `

### Structure: ` envelope `

- ` anyOf 1 ` — [` EnvelopeParam `](#input-json-schema-type-envelopeparam)
- ` anyOf 2 ` — ` null `

### Structure: ` history `

- ` anyOf 1 ` — [` HistoryParam `](#input-json-schema-type-historyparam)
- ` anyOf 2 ` — ` null `

### Structure: ` matrix `

- ` anyOf 1 ` — [` MoveMatrixExprs `](#input-json-schema-type-movematrixexprs)
- ` anyOf 2 ` — ` null `

### Structure: ` names `

- ` anyOf 1 ` — [` NamesParam `](#input-json-schema-type-namesparam)
- ` anyOf 2 ` — ` null `

### Structure: ` origin `

- ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
- ` anyOf 2 ` — ` null `

### Structure: ` parent `

- ` anyOf 1 ` — [` ComponentRef `](#input-json-schema-type-componentref)
- ` anyOf 2 ` — ` null `

### Structure: ` reader `

- ` anyOf 1 ` — [` ReaderParam `](#input-json-schema-type-readerparam)
- ` anyOf 2 ` — ` null `

### Structure: ` translate `

- ` anyOf 1 ` — [` Translation `](#input-json-schema-type-translation)
- ` anyOf 2 ` — ` null `

### Structure: ` up `

- ` anyOf 1 ` — [` UpParam `](#input-json-schema-type-upparam)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type ComponentRef

` number \| string `

A component's id (a number) or its name.


#### Input JSON Schema type Direction3

` array ` of (` number `) \| ` object `

A direction: \[x, y, z\] or \{"x", "y", "z"\}. Only which way it points counts, so it has no unit.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type EnvelopeParam

` "box" `

The envelopes \`file.insert\_step\` can add.

- ` oneOf 1 ` — ` "box" `: A box around every body of the import, where each is placed.

#### Input JSON Schema type HistoryParam

` "features" ` \| ` "solids" `

\`history\` of \`doc.open\`: rebuild a FreeCAD file's sketches and features, or bring in only its solids.

- ` oneOf 1 ` — ` "features" `: The file's sketches and features, when every one rebuilds and they build what the file holds; otherwise the solids come in with a warning.
- ` oneOf 2 ` — ` "solids" `: Only the file's solids, as one Import feature.

#### Input JSON Schema type LengthExpr

` number ` \| ` string `

A length: a number in the design's length unit, or an expression such as "w / 2" or "30 mm".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type MatrixTolerance

` number `

A number above 0 and at most 0.001. maximum: ` 0.001 `; exclusiveMinimum: ` 0 `


#### Input JSON Schema type MoveAngle

` number \| string `

An angle in radians (a number) or an angle expression such as "30 deg".


#### Input JSON Schema type MoveMatrixExprs

` array<never> ` \| ` array<never> ` \| ` array<never> `

A rigid move as a row-major 3x4 (12 numbers) or 4x4 (16 numbers) matrix, flat or as 3 or 4 rows of 4. The translation column (the 4th entry of each of the first three rows) may be a number in mm or a length expression; one that names a parameter is kept, and the occurrence follows the parameter.

- ` anyOf 1 ` — ` array<never> `: minItems: ` 12 `; maxItems: ` 12 `
    - ` Array item ` — ` never `
    - ` Item 1 ` — ` number `
    - ` Item 2 ` — ` number `
    - ` Item 3 ` — ` number `
    - ` Item 4 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
    - ` Item 5 ` — ` number `
    - ` Item 6 ` — ` number `
    - ` Item 7 ` — ` number `
    - ` Item 8 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
    - ` Item 9 ` — ` number `
    - ` Item 10 ` — ` number `
    - ` Item 11 ` — ` number `
    - ` Item 12 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` array<never> `: minItems: ` 16 `; maxItems: ` 16 `
    - ` Array item ` — ` never `
    - ` Item 1 ` — ` number `
    - ` Item 2 ` — ` number `
    - ` Item 3 ` — ` number `
    - ` Item 4 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
    - ` Item 5 ` — ` number `
    - ` Item 6 ` — ` number `
    - ` Item 7 ` — ` number `
    - ` Item 8 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
    - ` Item 9 ` — ` number `
    - ` Item 10 ` — ` number `
    - ` Item 11 ` — ` number `
    - ` Item 12 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
    - ` Item 13 ` — ` number `
    - ` Item 14 ` — ` number `
    - ` Item 15 ` — ` number `
    - ` Item 16 ` — ` number `
- ` anyOf 3 ` — ` array<never> `: minItems: ` 3 `; maxItems: ` 4 `
    - ` Array item ` — ` never `
    - ` Item 1 ` — ` array<never> `: minItems: ` 4 `; maxItems: ` 4 `
        - ` Array item ` — ` never `
        - ` Item 1 ` — ` number `
        - ` Item 2 ` — ` number `
        - ` Item 3 ` — ` number `
        - ` Item 4 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
    - ` Item 2 ` — ` array<never> `: minItems: ` 4 `; maxItems: ` 4 `
        - ` Array item ` — ` never `
        - ` Item 1 ` — ` number `
        - ` Item 2 ` — ` number `
        - ` Item 3 ` — ` number `
        - ` Item 4 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
    - ` Item 3 ` — ` array<never> `: minItems: ` 4 `; maxItems: ` 4 `
        - ` Array item ` — ` never `
        - ` Item 1 ` — ` number `
        - ` Item 2 ` — ` number `
        - ` Item 3 ` — ` number `
        - ` Item 4 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
    - ` Item 4 ` — ` array ` of (` number `): minItems: ` 4 `; maxItems: ` 4 `
        - ` Array item ` — ` number `

#### Input JSON Schema type NamesParam

` string `

auto (the default) keeps meaningful solid names and replaces placeholders with the nearest named product, else the instance's; solid is the solid's own name; product the part's name; instance the occurrence's name, else the product's. Matching ignores case and surrounding spaces. enum: ` ["auto", "solid", "product", "instance"] `


#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type ReaderParam

` string `

solidcraft (the default) is SolidCraft's own STEP or IGES reader, which keeps the STEP text (an IGES file is restated as STEP; a FreeCAD or Rhino file is restated as STEP by cadmpeg's STEP writer first); cadmpeg reads cadmpeg's model straight into B-rep records, with no STEP text in between (a STEP or IGES file decoded by cadmpeg's STEP or IGES decoder), to compare the two. A Creo file is always read by cadmpeg straight into B-rep records. Matching ignores case and surrounding spaces. enum: ` ["solidcraft", "cadmpeg"] `


#### Input JSON Schema type Translation

` array ` of (` number `) \| ` object `

A distance in mm, as \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type UpParam

` string `

z keeps the file's axes (the default); y says the file has Y up, so what it brings is turned a quarter turn about X, its Y becoming Z. Matching ignores case and surrounding spaces. enum: ` ["z", "y"] `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "ComponentRef": {
      "description": "A component's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    },
    "Direction3": {
      "anyOf": [
        {
          "items": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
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
            },
            "z": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            }
          },
          "required": [
            "x",
            "y",
            "z"
          ],
          "type": "object"
        }
      ],
      "description": "A direction: [x, y, z] or {\"x\", \"y\", \"z\"}. Only which way it points counts, so it has no unit."
    },
    "EnvelopeParam": {
      "description": "The envelopes `file.insert_step` can add.",
      "oneOf": [
        {
          "const": "box",
          "description": "A box around every body of the import, where each is placed.",
          "type": "string"
        }
      ]
    },
    "HistoryParam": {
      "description": "`history` of `doc.open`: rebuild a FreeCAD file's sketches and features, or bring in only\nits solids.",
      "oneOf": [
        {
          "const": "features",
          "description": "The file's sketches and features, when every one rebuilds and they build what the file\nholds; otherwise the solids come in with a warning.",
          "type": "string"
        },
        {
          "const": "solids",
          "description": "Only the file's solids, as one Import feature.",
          "type": "string"
        }
      ]
    },
    "LengthExpr": {
      "anyOf": [
        {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        {
          "maxLength": 4096,
          "minLength": 1,
          "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
          "type": "string"
        }
      ],
      "description": "A length: a number in the design's length unit, or an expression such as \"w / 2\" or \"30 mm\"."
    },
    "MatrixTolerance": {
      "description": "A number above 0 and at most 0.001.",
      "exclusiveMinimum": 0,
      "maximum": 0.001,
      "type": "number"
    },
    "MoveAngle": {
      "description": "An angle in radians (a number) or an angle expression such as \"30 deg\".",
      "type": [
        "number",
        "string"
      ]
    },
    "MoveMatrixExprs": {
      "anyOf": [
        {
          "items": false,
          "maxItems": 12,
          "minItems": 12,
          "prefixItems": [
            {
              "type": "number"
            },
            {
              "type": "number"
            },
            {
              "type": "number"
            },
            {
              "$ref": "#/$defs/LengthExpr"
            },
            {
              "type": "number"
            },
            {
              "type": "number"
            },
            {
              "type": "number"
            },
            {
              "$ref": "#/$defs/LengthExpr"
            },
            {
              "type": "number"
            },
            {
              "type": "number"
            },
            {
              "type": "number"
            },
            {
              "$ref": "#/$defs/LengthExpr"
            }
          ],
          "type": "array"
        },
        {
          "items": false,
          "maxItems": 16,
          "minItems": 16,
          "prefixItems": [
            {
              "type": "number"
            },
            {
              "type": "number"
            },
            {
              "type": "number"
            },
            {
              "$ref": "#/$defs/LengthExpr"
            },
            {
              "type": "number"
            },
            {
              "type": "number"
            },
            {
              "type": "number"
            },
            {
              "$ref": "#/$defs/LengthExpr"
            },
            {
              "type": "number"
            },
            {
              "type": "number"
            },
            {
              "type": "number"
            },
            {
              "$ref": "#/$defs/LengthExpr"
            },
            {
              "type": "number"
            },
            {
              "type": "number"
            },
            {
              "type": "number"
            },
            {
              "type": "number"
            }
          ],
          "type": "array"
        },
        {
          "items": false,
          "maxItems": 4,
          "minItems": 3,
          "prefixItems": [
            {
              "items": false,
              "maxItems": 4,
              "minItems": 4,
              "prefixItems": [
                {
                  "type": "number"
                },
                {
                  "type": "number"
                },
                {
                  "type": "number"
                },
                {
                  "$ref": "#/$defs/LengthExpr"
                }
              ],
              "type": "array"
            },
            {
              "items": false,
              "maxItems": 4,
              "minItems": 4,
              "prefixItems": [
                {
                  "type": "number"
                },
                {
                  "type": "number"
                },
                {
                  "type": "number"
                },
                {
                  "$ref": "#/$defs/LengthExpr"
                }
              ],
              "type": "array"
            },
            {
              "items": false,
              "maxItems": 4,
              "minItems": 4,
              "prefixItems": [
                {
                  "type": "number"
                },
                {
                  "type": "number"
                },
                {
                  "type": "number"
                },
                {
                  "$ref": "#/$defs/LengthExpr"
                }
              ],
              "type": "array"
            },
            {
              "items": {
                "type": "number"
              },
              "maxItems": 4,
              "minItems": 4,
              "type": "array"
            }
          ],
          "type": "array"
        }
      ],
      "description": "A rigid move as a row-major 3x4 (12 numbers) or 4x4 (16 numbers) matrix, flat or as 3 or 4 rows of 4. The translation column (the 4th entry of each of the first three rows) may be a number in mm or a length expression; one that names a parameter is kept, and the occurrence follows the parameter."
    },
    "NamesParam": {
      "description": "auto (the default) keeps meaningful solid names and replaces placeholders with the nearest named product, else the instance's; solid is the solid's own name; product the part's name; instance the occurrence's name, else the product's. Matching ignores case and surrounding spaces.",
      "enum": [
        "auto",
        "solid",
        "product",
        "instance"
      ],
      "type": "string"
    },
    "Point3": {
      "anyOf": [
        {
          "items": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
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
            },
            "z": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            }
          },
          "required": [
            "x",
            "y",
            "z"
          ],
          "type": "object"
        }
      ],
      "description": "A point in mm: [x, y, z] or {\"x\", \"y\", \"z\"}."
    },
    "ReaderParam": {
      "description": "solidcraft (the default) is SolidCraft's own STEP or IGES reader, which keeps the STEP text (an IGES file is restated as STEP; a FreeCAD or Rhino file is restated as STEP by cadmpeg's STEP writer first); cadmpeg reads cadmpeg's model straight into B-rep records, with no STEP text in between (a STEP or IGES file decoded by cadmpeg's STEP or IGES decoder), to compare the two. A Creo file is always read by cadmpeg straight into B-rep records. Matching ignores case and surrounding spaces.",
      "enum": [
        "solidcraft",
        "cadmpeg"
      ],
      "type": "string"
    },
    "Translation": {
      "anyOf": [
        {
          "items": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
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
            },
            "z": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            }
          },
          "required": [
            "x",
            "y",
            "z"
          ],
          "type": "object"
        }
      ],
      "description": "A distance in mm, as [x, y, z] or {\"x\", \"y\", \"z\"}."
    },
    "UpParam": {
      "description": "z keeps the file's axes (the default); y says the file has Y up, so what it brings is turned a quarter turn about X, its Y becoming Z. Matching ignores case and surrounding spaces.",
      "enum": [
        "z",
        "y"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "anyOf": [
    {
      "properties": {
        "matrix": {
          "type": "null"
        }
      }
    },
    {
      "properties": {
        "tolerance": {
          "anyOf": [
            {
              "$ref": "#/$defs/MatrixTolerance"
            },
            {
              "type": "null"
            }
          ],
          "description": "With `matrix` only: the largest accepted |RᵀR − I| per entry, above 0 and at most 0.001.\nDefault: 1e-9. Read nowhere else, and `matrix::rigid` is the one that refuses both."
        }
      }
    }
  ],
  "description": "Insert a STEP, IGES, FreeCAD, Rhino or Creo file into the design as an Import base feature, in a new component named after the file and placed in the active component. An assembly's products become nested components held as one rigid group until `component.unlock`, and a part the file places more than once becomes one component with an occurrence per placement. With `flatten`, every solid is a body of the import's own component instead, with no subcomponents or joints.",
  "properties": {
    "angle": {
      "anyOf": [
        {
          "$ref": "#/$defs/MoveAngle"
        },
        {
          "type": "null"
        }
      ],
      "description": "Importer placement, as component.insert_design accepts it."
    },
    "axis": {
      "anyOf": [
        {
          "$ref": "#/$defs/Direction3"
        },
        {
          "type": "null"
        }
      ],
      "description": "Importer placement, as component.insert_design accepts it."
    },
    "body_index": {
      "default": null,
      "description": "For a STEP file (`.step`, `.stp`) read by SolidCraft's own reader: import only the body\noccurrence with this zero-based index, in the reader's order. A body that cannot be read\nkeeps its index, and each placement of a repeated part has an index of its own. An index\npast the last, or a file or reader that cannot select, is refused. Default: every body.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "envelope": {
      "anyOf": [
        {
          "$ref": "#/$defs/EnvelopeParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "`box` also adds the import's envelope: a Bounding Solid around every body it placed (its\nsubcomponents' at any depth), in the import's component and axes, named `<component>\nEnvelope` and hidden. It moves with the import; `inspect.clearance` and\n`inspect.interference` check it instead of the parts with `envelopes: true`. Default: none."
    },
    "flatten": {
      "description": "true brings every solid in as a body of the import's own component: no components below\nit, no occurrences and no joints, a part the file places several times one body per\nplacement where the file places it. Each body's name is prefixed with the outermost named\npart holding it (`R63: Terminal`), a placeholder name (empty, a bare number, or an\nexporter's `… STEP translator …`) giving way to its nearest named product's. Default:\nfalse (the file's assembly structure is kept).",
      "type": [
        "boolean",
        "null"
      ]
    },
    "folder": {
      "description": "true puts an assembly's import (one with subcomponents) into a new history folder named\n`Group #N`.\nDefault: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "format": {
      "default": null,
      "description": "Importer id; applies only to files outside the built-in STEP family.",
      "type": [
        "string",
        "null"
      ]
    },
    "history": {
      "anyOf": [
        {
          "$ref": "#/$defs/HistoryParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "For a FreeCAD file: its sketches and features rebuilt as SolidCraft features (the\ndefault), or only its solids as one Import feature."
    },
    "link": {
      "description": "Keep a STEP source link for Update Links (default true). False keeps an independent\ncopy; without a disk path the web app keeps a copy.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "matrix": {
      "anyOf": [
        {
          "$ref": "#/$defs/MoveMatrixExprs"
        },
        {
          "type": "null"
        }
      ],
      "description": "Where the import goes in the active component, as a rigid move applied after `up`: a\nrow-major 3×4 (12 numbers) or 4×4 (16 numbers) matrix, flat or as rows, as\n`occurrence.move` takes it; its translation column may be length expressions that name\nparameters, which the import then follows (#8192). The reply gives the placement it\nmade as `transform`."
    },
    "name": {
      "default": null,
      "description": "The Import feature's name, and the new component's. Default (also when blank): the root\nproduct's name in the file, else the file's.",
      "type": [
        "string",
        "null"
      ]
    },
    "names": {
      "anyOf": [
        {
          "$ref": "#/$defs/NamesParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "What the file's bodies are named after: `auto` (the default), `solid`, `product` or\n`instance`."
    },
    "options": {
      "additionalProperties": true,
      "default": null,
      "description": "Options passed to the importer.",
      "type": [
        "object",
        "null"
      ]
    },
    "origin": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point3"
        },
        {
          "type": "null"
        }
      ],
      "description": "Importer placement, as component.insert_design accepts it."
    },
    "overwrite": {
      "description": "With `split_to_files`: replace an existing `.sc` at the same path. Default: false (refused).",
      "type": [
        "boolean",
        "null"
      ]
    },
    "parent": {
      "anyOf": [
        {
          "$ref": "#/$defs/ComponentRef"
        },
        {
          "type": "null"
        }
      ],
      "description": "Importer placement, as component.insert_design accepts it."
    },
    "path": {
      "description": "The file to insert: `.step`, `.stp`, `.stpz` or `.step.gz` (a packed STEP file), `.stpx`\n(STEP XML), `.igs`, `.iges`, `.fcstd` or `.3dm` (any case), not blank and fewer than 4096\nUTF-8 bytes; also accepts files an installed importer reads.",
      "maxLength": 4095,
      "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
      "type": "string"
    },
    "pmi": {
      "description": "For a STEP file read by SolidCraft's own reader: true brings its AP242 semantic PMI in as\nmodel annotations (datums and geometric tolerances on the imported faces and edges, on a\nnew annotation plane of each component whose bodies have some), as `file.export_step` with\n`pmi: true` writes it. Table records appear separately in the reply. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "reader": {
      "anyOf": [
        {
          "$ref": "#/$defs/ReaderParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "For a STEP (`.step`, `.stp`), IGES (`.igs`, `.iges`), FreeCAD or Rhino file (ignored for\nother files): which reader reads it, `solidcraft` (the default) or `cadmpeg`."
    },
    "split_folder": {
      "default": null,
      "description": "With `split_to_files`: folder for the written `.sc` files. Default: the STEP file's directory.",
      "type": [
        "string",
        "null"
      ]
    },
    "split_to_files": {
      "description": "On a STEP file (`.step` / `.stp`): true writes each leaf product once as a `.sc` and each\nassembly as a `.sc` that links its children, under `split_folder`, then inserts the top\nassembly. Mutually exclusive with `flatten`. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "structure": {
      "description": "With `split_to_files`: true (the default when splitting) keeps each linked assembly's\ncomponents, as `component.insert_design` with `structure: true`. False puts every body of\na linked assembly into that one component. Refused without `split_to_files`.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "tolerance": {
      "description": "With `matrix` only: the largest accepted |RᵀR − I| per entry, above 0 and at most 0.001.\nDefault: 1e-9. Read nowhere else, and `matrix::rigid` is the one that refuses both."
    },
    "translate": {
      "anyOf": [
        {
          "$ref": "#/$defs/Translation"
        },
        {
          "type": "null"
        }
      ],
      "description": "Translation in mm (`[x, y, z]` or `{\"x\", \"y\", \"z\"}`), applied after `up` as\n`component.insert_design` accepts it (also with `split_to_files`). Not with `matrix`."
    },
    "up": {
      "anyOf": [
        {
          "$ref": "#/$defs/UpParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "Which way is up in the file: `z` (its axes are kept, the default) or `y` (the file has Y\nup, so the import's component is turned a quarter turn about X and its Y becomes Z)."
    }
  },
  "required": [
    "path"
  ],
  "title": "InsertStepParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Built-in files return the STEP reply; importer files return Insert Design's reply.

- ` anyOf 1 ` — [` StepInserted `](#output-json-schema-type-stepinserted)
- ` anyOf 2 ` — [` InsertDesignResult `](#output-json-schema-type-insertdesignresult)

### Referenced types

#### Output JSON Schema type InsertDesignResult

` object ` \| ` object `

What \`component.insert\_design\` returns.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` angle_note ` | ` string \| null ` | No | When \`angle\` was a plain number: that it was read as radians, the turn in degrees, and how to give degrees instead. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


#### Output JSON Schema type PmiRead

` object `

What \`file.insert\_step\` with \`pmi: true\` brought in of the file's semantic PMI.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` datums ` | ` integer ` | Yes | Datums added, each on its datum feature's faces or edges. | minimum: ` 0 `; format: ` "uint" ` |
| ` tolerances ` | ` integer ` | Yes | Feature control frames added. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` not_read ` | ` array ` of (` string `) | No | Each datum, tolerance or dimension of the file not brought in, with why. |  |
| ` plane ` | ` integer \| null ` | No | The annotation plane they were put on, on the component of the bodies they are on (the first of \`planes\` when several components have some); none when nothing came in. | minimum: ` 0 `; format: ` "uint64" ` |
| ` planes ` | ` array ` of (` integer `) | No | Every annotation plane made, one on each component that has some. Only when there are several. |  |
| ` table_sources ` | ` array ` of ([` PmiTableSource `](#output-json-schema-type-pmitablesource)) | No | Source records of STEP tables, without applying defaults or adding annotations. |  |


#### Output JSON Schema type PmiTableLink

` object `

One link. A target outside the table records may name a dimension, unit, view or shape.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` role ` | ` string ` | Yes | Role within its owner, such as row, cell, dimension or range. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` problem ` | ` string \| null ` | No | Why this reference is unresolved. |  |
| ` target ` | ` integer \| null ` | No | File instance number when the slot contains a reference. | minimum: ` 0 `; format: ` "uint64" ` |


#### Output JSON Schema type PmiTableMeasure

` object `

A measure in the original file, with its own unit.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` quantity ` | ` string ` | Yes | Type of the measure. |  |
| ` unit ` | ` string ` | Yes | Stated unit name or SI prefix and base. |  |
| ` unit_id ` | ` integer ` | Yes | Source record of the unit. | minimum: ` 0 `; format: ` "uint64" ` |
| ` value ` | ` number ` | Yes | Number before unit conversion. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PmiTableSource

` object `

One instance of the source file. IDs are local to this file, not model IDs.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes | STEP instance number. | minimum: ` 0 `; format: ` "uint64" ` |
| ` kind ` | ` string ` | Yes | Long STEP entity name. |  |
| ` links ` | ` array ` of ([` PmiTableLink `](#output-json-schema-type-pmitablelink)) | Yes | Outgoing references, preserving the slots of missing members. |  |
| ` referenced_by ` | ` array ` of (` integer `) | Yes | Source records here that explicitly refer to this one. Empty without a known association. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` measure ` | [` PmiTableMeasure `](#output-json-schema-type-pmitablemeasure) \| ` null ` | No | A value in its source unit, never an effective tolerance. |  |
| ` name ` | ` string \| null ` | No | Name of the item, representation or relationship. |  |
| ` ordered ` | ` boolean \| null ` | No | True for a list, false for a set. Absent when unknown or inapplicable. |  |
| ` problem ` | ` string \| null ` | No | Why the instance itself is incomplete or ambiguous. |  |
| ` text ` | ` string \| null ` | No | Description of a text item. |  |


#### Output JSON Schema type ProfileCategory

` object `

One category's share of the recorded self time.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` category ` | ` string ` | Yes | \`solidcore\` (the kernel's own calls), \`kernel\`, \`feature\`, \`doc\`, \`command\`, \`import\`, \`io\`. |  |
| ` self_ms ` | ` number ` | Yes |  | format: ` "double" ` |
| ` share ` | ` number ` | Yes | Of all recorded self time, 0–1. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ProfileReport

` object `

What the profiler recorded: the reply of \`diagnostics.profile\`, and an import's \`profile\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` by_category ` | ` array ` of ([` ProfileCategory `](#output-json-schema-type-profilecategory)) | Yes | Self time per category, the most first. |  |
| ` compiled ` | ` boolean ` | Yes | The profiler is compiled into this build (the apps' \`profile\` feature). |  |
| ` dropped ` | ` integer ` | Yes | Spans left out of the trace (past its cap); they are in the rows. | minimum: ` 0 `; format: ` "uint64" ` |
| ` enabled ` | ` boolean ` | Yes | It is recording (after this call's \`enabled\`). |  |
| ` rows ` | ` array ` of ([` ProfileRow `](#output-json-schema-type-profilerow)) | Yes | The span names with the most self time, the most first. |  |
| ` rows_total ` | ` integer ` | Yes | Span names recorded (rows lists \`top\` of them). | minimum: ` 0 `; format: ` "uint" ` |
| ` spans ` | ` integer ` | Yes | Spans recorded. | minimum: ` 0 `; format: ` "uint64" ` |
| ` wall_ms ` | ` number ` | Yes | Wall time the report covers. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` trace ` | ` string \| null ` | No | Where the Chrome trace was written, when \`trace\` asked for one. |  |


#### Output JSON Schema type ProfileRow

` object `

One span name's aggregate.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` category ` | ` string ` | Yes |  |  |
| ` count ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` max_ms ` | ` number ` | Yes | Its longest single run. | format: ` "double" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` self_ms ` | ` number ` | Yes | Its time less the time of the spans inside it. | format: ` "double" ` |
| ` total_ms ` | ` number ` | Yes | Its time, counting only its outermost occurrence on each thread's stack. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type RepresentationKind

` "exact" ` \| ` "tessellated" `

What a shape of a STEP file is made of.

- ` oneOf 1 ` — ` "exact" `: Exact solids or surfaces.
- ` oneOf 2 ` — ` "tessellated" `: Triangles only.

#### Output JSON Schema type RepresentationStatus

` "used" ` \| ` "left_out" `

Whether a shape of a STEP file came in.

- ` oneOf 1 ` — ` "used" `: The part's bodies were made of it.
- ` oneOf 2 ` — ` "left_out" `: It shows the same part once more, and is not in the design.

#### Output JSON Schema type StepImportHeader

` object `

The STEP header fields a split writes into the top-level \`.sc\` as \`step.import\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` authorization ` | ` string ` | Yes |  |  |
| ` authors ` | ` array ` of (` string `) | Yes |  |  |
| ` description ` | ` string ` | Yes |  |  |
| ` file_name ` | ` string ` | Yes |  |  |
| ` organizations ` | ` array ` of (` string `) | Yes |  |  |
| ` originating_system ` | ` string ` | Yes |  |  |
| ` preprocessor_version ` | ` string ` | Yes |  |  |
| ` schema ` | ` string ` | Yes |  |  |
| ` time_stamp ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type StepInserted

` object `

What \`file.insert\_step\` returns for built-in files.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of (` string `) | Yes | The bodies the import made, by name. |  |
| ` component ` | ` integer ` | Yes | The new component's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` component_name ` | ` string ` | Yes | The new component's name. |  |
| ` content_sha256 ` | ` string ` | Yes | The SHA-256 of the file's exact bytes, as lower-case hex. |  |
| ` created_bodies ` | ` array ` of (` string `) | Yes | The same names as \`bodies\`. |  |
| ` feature ` | ` integer ` | Yes | The Import feature's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes | The feature's name. |  |
| ` occurrence ` | ` integer \| null ` | Yes | The component's occurrence in the active component; null when it has none. | minimum: ` 0 `; format: ` "uint64" ` |
| ` path ` | ` string ` | Yes | The file, as given. |  |
| ` system ` | ` string ` | Yes | The program the file's header names as writing it. |  |
| ` warnings ` | ` array ` of (` string `) | Yes | What the file reader noticed and put right, then each part SMLib's check of the parts finds needs repair (when the session waits for that check). |  |
| ` envelope ` | ` string \| null ` | No | With \`envelope\`: the envelope body's name. |  |
| ` exporter ` | ` string \| null ` | No | The exporter the file names, and which way up its files are known to be (\`y\` or \`z\`). Only for a program whose files are known to need standing up. |  |
| ` exporter_up ` | ` string \| null ` | No |  |  |
| ` features_added ` | ` array \| null ` | No | FreeCAD, with \`history: features\` or \`sketches\`: the ids of the features the rebuild added (with \`sketches\`, the sketches). STEP XML with more than one part file: every Import feature. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` group ` | ` integer \| null ` | No | With \`folder: true\`: the history folder the import's feature went into. Only for an assembly's import. | minimum: ` 0 `; format: ` "uint64" ` |
| ` history ` | ` string \| null ` | No | A FreeCAD file only: \`"features"\` when its sketches and features were rebuilt; \`"sketches"\` when its solids came in as one Import feature with its sketches beside them; absent when its solids came in alone. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` pmi ` | [` PmiRead `](#output-json-schema-type-pmiread) \| ` null ` | No | With \`pmi: true\`: what of the file's semantic PMI came in. |  |
| ` profile ` | [` ProfileReport `](#output-json-schema-type-profilereport) \| ` null ` | No | While the profiler records: the import's share of what it recorded, as \`diagnostics.profile\` reports it. |  |
| ` representations ` | ` array ` of ([` StepRepresentation `](#output-json-schema-type-steprepresentation)) | No | For each part the file gives several shapes of, naming all but one as alternatives (a mesh \`LOD\_1\` beside the exact solid): every shape, and which one the part's bodies come from. Only for a STEP file that names alternatives. |  |
| ` rigid_members ` | ` integer \| null ` | No | How many occurrences its rigid group holds together. Only when \`subcomponents\` is given. | minimum: ` 0 `; format: ` "uint" ` |
| ` split_files ` | ` array \| null ` | No | With \`split\_to\_files\`: every \`.sc\` written, including \`split\_root\`. |  |
| ` split_root ` | ` string \| null ` | No | With \`split\_to\_files\`: the top assembly (or part) \`.sc\` that was written and inserted. |  |
| ` stand_up ` | ` integer \| null ` | No | With \`up: y\`: the occurrence that was turned. | minimum: ` 0 `; format: ` "uint64" ` |
| ` step_import ` | [` StepImportHeader `](#output-json-schema-type-stepimportheader) \| ` null ` | No | The STEP header the file gives, for \`split\_to\_files\` to write into the top-level \`.sc\` as \`step.import\`. Only for a STEP file read by SolidCraft's own reader. |  |
| ` step_tasks ` | ` array ` of ([` StepTask `](#output-json-schema-type-steptask)) | No | AP242 Edition 4 work instructions, as file-local records for inspection only. |  |
| ` subcomponents ` | ` integer \| null ` | No | How many components were made below it (an assembly's parts and sub-assemblies). Only when there are some. | minimum: ` 0 `; format: ` "uint" ` |
| ` surface_bodies ` | ` array ` of ([` SurfaceBody `](#output-json-schema-type-surfacebody)) | No | The bodies that came in as open surfaces of their faces because no closed solid could be made of them (they have no volume, so clearance and interference checks cannot see them), each with why. Only when there are some. |  |
| ` transform ` | ` array \| null ` | No | With \`matrix\` or \`translate\` (without \`split\_to\_files\`): the import's placement in the active component after the move, as the design stores a placement: 4 rows of 4 numbers, its translation in the last row. | minItems: ` 4 `; maxItems: ` 4 ` |


#### Output JSON Schema type StepRepresentation

` object `

One shape of a part a STEP file gives several shapes of.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` kind ` | [` RepresentationKind `](#output-json-schema-type-representationkind) | Yes | What the shape is made of. |  |
| ` part ` | ` string ` | Yes | The part's name in the file. |  |
| ` status ` | [` RepresentationStatus `](#output-json-schema-type-representationstatus) | Yes | Whether it came in. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` name ` | ` string \| null ` | No | The shape's own name in the file (\`LOD\_1\`); left out when it has none. |  |


#### Output JSON Schema type StepTask

` object `

A supplied task, relationship, condition or target. References never denote design objects.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes | Part 21 entity number within this file. | minimum: ` 0 `; format: ` "uint64" ` |
| ` issues ` | ` array ` of (` string `) | Yes | Missing and unsupported references or invalid records. Conditions are never evaluated. |  |
| ` kind ` | ` string ` | Yes | STEP entity type, including the distinction between concurrent and simultaneous groups. |  |
| ` references ` | ` object ` | Yes | Named references, each with one entity number or the members of a SET in id order. |  |
| ` text ` | ` object ` | Yes | Literal attributes, including relationship names and condition descriptions. |  |
| ` cycle ` | ` string \| null ` | No | For links in cycles: \`loop\_return\` leaving a loop element, or \`unmarked\` for a cycle without one. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` source_file ` | ` string \| null ` | No | For STEP XML, the selected part file relative to the assembly. All references stay in that file. |  |


#### Output JSON Schema type SurfaceBody

` object `

A body of a STEP file that came in as open surfaces instead of a closed solid.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes | The body's name, as the import names it (one of \`bodies\`, before the design numbers repeats). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` reason ` | ` string \| null ` | No | Why no solid could be made of it, as the import's warning says. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "InsertDesignResult": {
      "anyOf": [
        {
          "description": "With `reuse`, a link to the file existed: only a new placement of its component.",
          "properties": {
            "component": {
              "description": "The linked component, by id.",
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "joints": {
              "description": "The design's joints made here for the new occurrence, when it was asked for flexible\nand the design has any.",
              "format": "uint",
              "minimum": 0,
              "type": [
                "integer",
                "null"
              ]
            },
            "occurrence": {
              "description": "The new placement, by id.",
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "warnings": {
              "description": "What of the call the link did not take, and what did not come across.",
              "items": {
                "type": "string"
              },
              "type": "array"
            }
          },
          "required": [
            "occurrence",
            "component"
          ],
          "type": "object"
        },
        {
          "description": "A new component, linked to the file.",
          "properties": {
            "bodies": {
              "description": "The bodies the link brought in.",
              "items": {
                "type": "string"
              },
              "type": "array"
            },
            "component": {
              "description": "The new component, by id.",
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "created_bodies": {
              "description": "The same bodies, as the commands that make bodies report them.",
              "items": {
                "type": "string"
              },
              "type": "array"
            },
            "feature": {
              "description": "The Import feature that holds the bodies, by id.",
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "joints": {
              "description": "The design's joints made here, when the link is flexible and the design has any.",
              "format": "uint",
              "minimum": 0,
              "type": [
                "integer",
                "null"
              ]
            },
            "name": {
              "description": "The component's name.",
              "type": "string"
            },
            "occurrence": {
              "description": "Its placement, by id.",
              "format": "uint64",
              "minimum": 0,
              "type": [
                "integer",
                "null"
              ]
            },
            "path": {
              "description": "The file as the link stores it (relative to this design's folder when it is saved).\nEmpty when the design came from the session and has no file yet.",
              "type": "string"
            },
            "subcomponents": {
              "description": "The components made inside the new one for the design's own components, when it\nhas any.",
              "format": "uint",
              "minimum": 0,
              "type": [
                "integer",
                "null"
              ]
            },
            "warnings": {
              "description": "What the design file gave that did not come in (such as mesh bodies).",
              "items": {
                "type": "string"
              },
              "type": "array"
            }
          },
          "required": [
            "component",
            "occurrence",
            "name",
            "feature",
            "path",
            "bodies",
            "created_bodies",
            "warnings"
          ],
          "type": "object"
        }
      ],
      "description": "What `component.insert_design` returns.",
      "properties": {
        "angle_note": {
          "description": "When `angle` was a plain number: that it was read as radians, the turn in degrees, and\nhow to give degrees instead.",
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "param_warnings": {
          "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "type": "object"
    },
    "PmiRead": {
      "description": "What `file.insert_step` with `pmi: true` brought in of the file's semantic PMI.",
      "properties": {
        "datums": {
          "description": "Datums added, each on its datum feature's faces or edges.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "not_read": {
          "description": "Each datum, tolerance or dimension of the file not brought in, with why.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "plane": {
          "description": "The annotation plane they were put on, on the component of the bodies they are on (the first\nof `planes` when several components have some); none when nothing came in.",
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "planes": {
          "description": "Every annotation plane made, one on each component that has some. Only when there are several.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "table_sources": {
          "description": "Source records of STEP tables, without applying defaults or adding annotations.",
          "items": {
            "$ref": "#/$defs/PmiTableSource"
          },
          "type": "array"
        },
        "tolerances": {
          "description": "Feature control frames added.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "datums",
        "tolerances"
      ],
      "type": "object"
    },
    "PmiTableLink": {
      "description": "One link. A target outside the table records may name a dimension, unit, view or shape.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "problem": {
          "description": "Why this reference is unresolved.",
          "type": [
            "string",
            "null"
          ]
        },
        "role": {
          "description": "Role within its owner, such as row, cell, dimension or range.",
          "type": "string"
        },
        "target": {
          "description": "File instance number when the slot contains a reference.",
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        }
      },
      "required": [
        "role"
      ],
      "type": "object"
    },
    "PmiTableMeasure": {
      "description": "A measure in the original file, with its own unit.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "quantity": {
          "description": "Type of the measure.",
          "type": "string"
        },
        "unit": {
          "description": "Stated unit name or SI prefix and base.",
          "type": "string"
        },
        "unit_id": {
          "description": "Source record of the unit.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "value": {
          "description": "Number before unit conversion.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "quantity",
        "value",
        "unit_id",
        "unit"
      ],
      "type": "object"
    },
    "PmiTableSource": {
      "description": "One instance of the source file. IDs are local to this file, not model IDs.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "description": "STEP instance number.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "kind": {
          "description": "Long STEP entity name.",
          "type": "string"
        },
        "links": {
          "description": "Outgoing references, preserving the slots of missing members.",
          "items": {
            "$ref": "#/$defs/PmiTableLink"
          },
          "type": "array"
        },
        "measure": {
          "anyOf": [
            {
              "$ref": "#/$defs/PmiTableMeasure"
            },
            {
              "type": "null"
            }
          ],
          "description": "A value in its source unit, never an effective tolerance."
        },
        "name": {
          "description": "Name of the item, representation or relationship.",
          "type": [
            "string",
            "null"
          ]
        },
        "ordered": {
          "description": "True for a list, false for a set. Absent when unknown or inapplicable.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "problem": {
          "description": "Why the instance itself is incomplete or ambiguous.",
          "type": [
            "string",
            "null"
          ]
        },
        "referenced_by": {
          "description": "Source records here that explicitly refer to this one. Empty without a known association.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "text": {
          "description": "Description of a text item.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "id",
        "kind",
        "links",
        "referenced_by"
      ],
      "type": "object"
    },
    "ProfileCategory": {
      "description": "One category's share of the recorded self time.",
      "properties": {
        "category": {
          "description": "`solidcore` (the kernel's own calls), `kernel`, `feature`, `doc`, `command`, `import`, `io`.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "self_ms": {
          "format": "double",
          "type": "number"
        },
        "share": {
          "description": "Of all recorded self time, 0–1.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "category",
        "self_ms",
        "share"
      ],
      "type": "object"
    },
    "ProfileReport": {
      "description": "What the profiler recorded: the reply of `diagnostics.profile`, and an import's `profile`.",
      "properties": {
        "by_category": {
          "description": "Self time per category, the most first.",
          "items": {
            "$ref": "#/$defs/ProfileCategory"
          },
          "type": "array"
        },
        "compiled": {
          "description": "The profiler is compiled into this build (the apps' `profile` feature).",
          "type": "boolean"
        },
        "dropped": {
          "description": "Spans left out of the trace (past its cap); they are in the rows.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "enabled": {
          "description": "It is recording (after this call's `enabled`).",
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "rows": {
          "description": "The span names with the most self time, the most first.",
          "items": {
            "$ref": "#/$defs/ProfileRow"
          },
          "type": "array"
        },
        "rows_total": {
          "description": "Span names recorded (rows lists `top` of them).",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "spans": {
          "description": "Spans recorded.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "trace": {
          "description": "Where the Chrome trace was written, when `trace` asked for one.",
          "type": [
            "string",
            "null"
          ]
        },
        "wall_ms": {
          "description": "Wall time the report covers.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "compiled",
        "enabled",
        "wall_ms",
        "spans",
        "dropped",
        "by_category",
        "rows",
        "rows_total"
      ],
      "type": "object"
    },
    "ProfileRow": {
      "description": "One span name's aggregate.",
      "properties": {
        "category": {
          "type": "string"
        },
        "count": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "max_ms": {
          "description": "Its longest single run.",
          "format": "double",
          "type": "number"
        },
        "name": {
          "type": "string"
        },
        "self_ms": {
          "description": "Its time less the time of the spans inside it.",
          "format": "double",
          "type": "number"
        },
        "total_ms": {
          "description": "Its time, counting only its outermost occurrence on each thread's stack.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "category",
        "name",
        "count",
        "total_ms",
        "self_ms",
        "max_ms"
      ],
      "type": "object"
    },
    "RepresentationKind": {
      "description": "What a shape of a STEP file is made of.",
      "oneOf": [
        {
          "const": "exact",
          "description": "Exact solids or surfaces.",
          "type": "string"
        },
        {
          "const": "tessellated",
          "description": "Triangles only.",
          "type": "string"
        }
      ]
    },
    "RepresentationStatus": {
      "description": "Whether a shape of a STEP file came in.",
      "oneOf": [
        {
          "const": "used",
          "description": "The part's bodies were made of it.",
          "type": "string"
        },
        {
          "const": "left_out",
          "description": "It shows the same part once more, and is not in the design.",
          "type": "string"
        }
      ]
    },
    "StepImportHeader": {
      "description": "The STEP header fields a split writes into the top-level `.sc` as `step.import`.",
      "properties": {
        "authorization": {
          "type": "string"
        },
        "authors": {
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "description": {
          "type": "string"
        },
        "file_name": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "organizations": {
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "originating_system": {
          "type": "string"
        },
        "preprocessor_version": {
          "type": "string"
        },
        "schema": {
          "type": "string"
        },
        "time_stamp": {
          "type": "string"
        }
      },
      "required": [
        "file_name",
        "time_stamp",
        "authors",
        "organizations",
        "authorization",
        "schema",
        "originating_system",
        "preprocessor_version",
        "description"
      ],
      "type": "object"
    },
    "StepInserted": {
      "description": "What `file.insert_step` returns for built-in files.",
      "properties": {
        "bodies": {
          "description": "The bodies the import made, by name.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "component": {
          "description": "The new component's id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "component_name": {
          "description": "The new component's name.",
          "type": "string"
        },
        "content_sha256": {
          "description": "The SHA-256 of the file's exact bytes, as lower-case hex.",
          "type": "string"
        },
        "created_bodies": {
          "description": "The same names as `bodies`.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "envelope": {
          "description": "With `envelope`: the envelope body's name.",
          "type": [
            "string",
            "null"
          ]
        },
        "exporter": {
          "description": "The exporter the file names, and which way up its files are known to be (`y` or `z`). Only\nfor a program whose files are known to need standing up.",
          "type": [
            "string",
            "null"
          ]
        },
        "exporter_up": {
          "type": [
            "string",
            "null"
          ]
        },
        "feature": {
          "description": "The Import feature's id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "features_added": {
          "description": "FreeCAD, with `history: features` or `sketches`: the ids of the features the rebuild added\n(with `sketches`, the sketches). STEP XML with more than one part file: every Import feature.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": [
            "array",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "group": {
          "description": "With `folder: true`: the history folder the import's feature went into. Only for an\nassembly's import.",
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "history": {
          "description": "A FreeCAD file only: `\"features\"` when its sketches and features were rebuilt;\n`\"sketches\"` when its solids came in as one Import feature with its sketches beside them;\nabsent when its solids came in alone.",
          "type": [
            "string",
            "null"
          ]
        },
        "name": {
          "description": "The feature's name.",
          "type": "string"
        },
        "occurrence": {
          "description": "The component's occurrence in the active component; null when it has none.",
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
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
        "path": {
          "description": "The file, as given.",
          "type": "string"
        },
        "pmi": {
          "anyOf": [
            {
              "$ref": "#/$defs/PmiRead"
            },
            {
              "type": "null"
            }
          ],
          "description": "With `pmi: true`: what of the file's semantic PMI came in."
        },
        "profile": {
          "anyOf": [
            {
              "$ref": "#/$defs/ProfileReport"
            },
            {
              "type": "null"
            }
          ],
          "description": "While the profiler records: the import's share of what it recorded, as `diagnostics.profile`\nreports it."
        },
        "representations": {
          "description": "For each part the file gives several shapes of, naming all but one as alternatives (a mesh\n`LOD_1` beside the exact solid): every shape, and which one the part's bodies come from.\nOnly for a STEP file that names alternatives.",
          "items": {
            "$ref": "#/$defs/StepRepresentation"
          },
          "type": "array"
        },
        "rigid_members": {
          "description": "How many occurrences its rigid group holds together. Only when `subcomponents` is given.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "split_files": {
          "description": "With `split_to_files`: every `.sc` written, including `split_root`.",
          "items": {
            "type": "string"
          },
          "type": [
            "array",
            "null"
          ]
        },
        "split_root": {
          "description": "With `split_to_files`: the top assembly (or part) `.sc` that was written and inserted.",
          "type": [
            "string",
            "null"
          ]
        },
        "stand_up": {
          "description": "With `up: y`: the occurrence that was turned.",
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "step_import": {
          "anyOf": [
            {
              "$ref": "#/$defs/StepImportHeader"
            },
            {
              "type": "null"
            }
          ],
          "description": "The STEP header the file gives, for `split_to_files` to write into the top-level `.sc` as\n`step.import`. Only for a STEP file read by SolidCraft's own reader."
        },
        "step_tasks": {
          "description": "AP242 Edition 4 work instructions, as file-local records for inspection only.",
          "items": {
            "$ref": "#/$defs/StepTask"
          },
          "type": "array"
        },
        "subcomponents": {
          "description": "How many components were made below it (an assembly's parts and sub-assemblies). Only when\nthere are some.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "surface_bodies": {
          "description": "The bodies that came in as open surfaces of their faces because no closed solid could be made\nof them (they have no volume, so clearance and interference checks cannot see them), each with\nwhy. Only when there are some.",
          "items": {
            "$ref": "#/$defs/SurfaceBody"
          },
          "type": "array"
        },
        "system": {
          "description": "The program the file's header names as writing it.",
          "type": "string"
        },
        "transform": {
          "description": "With `matrix` or `translate` (without `split_to_files`): the import's placement in the\nactive component after the move, as the design stores a placement: 4 rows of 4 numbers, its\ntranslation in the last row.",
          "items": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 4,
            "minItems": 4,
            "type": "array"
          },
          "maxItems": 4,
          "minItems": 4,
          "type": [
            "array",
            "null"
          ]
        },
        "warnings": {
          "description": "What the file reader noticed and put right, then each part SMLib's check of the parts\nfinds needs repair (when the session waits for that check).",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "path",
        "feature",
        "name",
        "bodies",
        "created_bodies",
        "warnings",
        "system",
        "content_sha256",
        "component",
        "component_name",
        "occurrence"
      ],
      "type": "object"
    },
    "StepRepresentation": {
      "description": "One shape of a part a STEP file gives several shapes of.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "kind": {
          "$ref": "#/$defs/RepresentationKind",
          "description": "What the shape is made of."
        },
        "name": {
          "description": "The shape's own name in the file (`LOD_1`); left out when it has none.",
          "type": [
            "string",
            "null"
          ]
        },
        "part": {
          "description": "The part's name in the file.",
          "type": "string"
        },
        "status": {
          "$ref": "#/$defs/RepresentationStatus",
          "description": "Whether it came in."
        }
      },
      "required": [
        "part",
        "kind",
        "status"
      ],
      "type": "object"
    },
    "StepTask": {
      "description": "A supplied task, relationship, condition or target. References never denote design objects.",
      "properties": {
        "cycle": {
          "description": "For links in cycles: `loop_return` leaving a loop element, or `unmarked` for a cycle without one.",
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "description": "Part 21 entity number within this file.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "issues": {
          "description": "Missing and unsupported references or invalid records. Conditions are never evaluated.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "kind": {
          "description": "STEP entity type, including the distinction between concurrent and simultaneous groups.",
          "type": "string"
        },
        "references": {
          "additionalProperties": {
            "items": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          },
          "description": "Named references, each with one entity number or the members of a SET in id order.",
          "type": "object"
        },
        "source_file": {
          "description": "For STEP XML, the selected part file relative to the assembly. All references stay in that file.",
          "type": [
            "string",
            "null"
          ]
        },
        "text": {
          "additionalProperties": {
            "type": "string"
          },
          "description": "Literal attributes, including relationship names and condition descriptions.",
          "type": "object"
        }
      },
      "required": [
        "id",
        "kind",
        "text",
        "references",
        "issues"
      ],
      "type": "object"
    },
    "SurfaceBody": {
      "description": "A body of a STEP file that came in as open surfaces instead of a closed solid.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "description": "The body's name, as the import names it (one of `bodies`, before the design numbers repeats).",
          "type": "string"
        },
        "reason": {
          "description": "Why no solid could be made of it, as the import's warning says.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "name"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
    {
      "$ref": "#/$defs/StepInserted"
    },
    {
      "$ref": "#/$defs/InsertDesignResult"
    }
  ],
  "description": "Built-in files return the STEP reply; importer files return Insert Design's reply.",
  "title": "InsertPartResult"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path: STEP (.step/.stp, or packed: .stpZ or .step.gz, holding one STEP file), STEP XML .stpx (AP242 Edition 3: an assembly whose .stp/.step part files are read from its folder and below; one component per part, features_added: every Import feature, a part file that is missing or not read is a warning; no link is kept, and flatten, body_index, split_to_files and pmi do not apply), IGES, FreeCAD .FCStd, Rhino .3dm or Creo .prt/.asm file (also a versioned part.prt.3; an assembly's parts are read from its folder), or a file an installed, enabled importer plugin reads (routed to component.insert_design with format?, options?, name?, parent?, translate?, matrix?, tolerance?, axis?, angle?, origin?; importer files require a link and refuse STEP-only options). Built-in files (its bodies join the design as an Import base feature in a new component named after the file, placed in the active component; an assembly's products become nested components, a repeated part one component with an occurrence per placement, all held as one rigid group until component.unlock → path, feature: the Import feature's id, name: its name (a FreeCAD file with only sketches: feature is its first sketch's id, name is the component's name, and history is "sketches"), bodies: the bodies it made, by name (created_bodies: the same names), warnings: what the file reader noticed and put right, then each part SMLib's check of the parts finds needs repair (a script's, the CLI's or an agent's call waits for that check; a window's own insert does not), system: the program the file's header names, content_sha256: the SHA-256 of the file's exact bytes, exporter? and exporter_up?: the exporter and which way up its files are, only when the file's header names a program whose up direction is known (SolidCraft's own files: z), transform?: with `matrix` or `translate` and without `split_to_files`, the placement as the design stores it, step_tasks?: work instructions with file-local references (AP242 Edition 4 text files), step_import?: the STEP header (a STEP file read by SolidCraft's own reader), pmi?: with `pmi: true`, what of the file's semantic PMI came in and table_sources? (the file's table records and explicit links, without applying defaults), profile?: while the profiler records, component, component_name, occurrence, subcomponents?, rigid_members?: the occurrences its rigid group holds, group?: the folder, surface_bodies?: [{name, reason?}] the bodies that came in as open surfaces because no closed solid could be made of them (no volume, so clearance and interference checks cannot see them; the reason says why, and the warnings name any face left out; omitted when every body is a solid), representations?: [{part, name?, kind: exact|tessellated, status: used|left_out}] every shape of each part that a STEP file gives several shapes of, naming all but one as alternatives (the bodies come from one of them, exact geometry before a mesh; omitted when the file names none)); folder?: bool (default false; true: an assembly's import, which has subcomponents, goes into a new history folder named `Group #N`); flatten?: bool (default false; true: every solid comes in as a body of the import's own component, with no subcomponents, occurrences, joints or rigid group: a part placed several times is one body per placement where the file places it, and, as no component says which part a body belongs to, its name is prefixed with the outermost named part holding it (`R63: Terminal`), a placeholder name (empty, a bare number, or an exporter's `… STEP translator …`) giving way to its nearest named product's); refused with `split_to_files`); split_to_files?: bool (default false; a STEP `.step`/`.stp` file: true writes each leaf product once as a `.sc` and each assembly node as a `.sc` that links its children, under `split_folder`, then insert the top assembly; mutually exclusive with `flatten` → split_root, split_files); split_folder?: folder path (with `split_to_files`; default: the STEP file's directory); overwrite?: bool (with `split_to_files`; default false: refuse when a target `.sc` already exists); structure?: bool (with `split_to_files`; default true: each linked assembly keeps its components, as Insert Design's Keep its components; false: each linked assembly is one component holding all its bodies); refused without `split_to_files`); name? (the feature's and the component's); up?: z|y (default z: the file's axes are kept; y: the file has Y up, so the import's component is turned a quarter turn about X, Y becoming Z → stand_up: its occurrence); names?: auto|solid|product|instance (default auto: keep meaningful solid names, replace placeholders with the nearest named product, else instance; solid: the solid's own name; product: the part's name; instance: the occurrence's name, else the product's); history?: features|solids for a FreeCAD file (default features: its sketches and the Pad, Pocket, Revolution, Groove, Fillet, Chamfer and primitive features that use them are rebuilt as features in the new component, when every one can be and they build what the file holds → features_added, history: "features"; else, or with solids, the file's solids come in as an Import feature, and a warning says why the history was not rebuilt; with features, the file's sketches then come in beside the solids as editable sketches → features_added, history: "sketches"; a file with no solid or surface, only sketches, brings its sketches alone in the new component, with no bodies and a warning that it has no solids → features_added, history: "sketches"; with solids, such a file is refused, saying so); reader?: solidcraft|cadmpeg for a .step/.stp, .igs/.iges, FreeCAD or Rhino file (default solidcraft: SolidCraft's own STEP or IGES reader, which keeps the STEP text (an IGES file restated as STEP), a FreeCAD or Rhino file's solids restated as STEP by cadmpeg's STEP writer first; cadmpeg: cadmpeg's model read straight into B-rep records, with no STEP text in between, a STEP or IGES file decoded by cadmpeg's STEP or IGES decoder, to compare the two; `flatten` works with either); body_index?: zero-based STEP body occurrence in the reader's order, counting a body that cannot be read and each placement of a repeated part (.step/.stp, SolidCraft reader only); only that body is converted, with its placement and product names, and the design keeps the choice; an index past the last body, or a file or reader that cannot select, is refused; default: every body; translate?: [x, y, z] in mm (numeric, or {"x", "y", "z"}; moves the new component's occurrence in the active component, after `up`, as component.insert_design takes it, including with `split_to_files`; not with `matrix`); matrix?: [12 or 16 numbers] (where the new component's occurrence sits in the active component, after `up`: a rigid row-major 3x4 rotation-and-translation or 4x4 matrix, flat or as rows, as occurrence.move takes it, its translation column (entries 4, 8 and 12) numbers or length expressions: one that names a parameter is kept, and the import follows the parameter when it changes (a grounded one stays); a scale, shear or mirror is refused before the file is read); tolerance? (see occurrence.move); envelope?: "box" (also add the import's envelope, a hidden box around every body it placed, in its component, as solid.bounding_solid with `component` makes it → envelope: the body; inspect.clearance and inspect.interference check it instead of the parts with `envelopes: true`); link?: bool (default true: keep a STEP source link for Update Links; false keeps an independent copy; a packed STEP file always comes in as a copy; without a disk path the web app keeps a copy); 
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "import",
  "id": "file.insert_step",
  "label": "Insert STEP",
  "panel": "INSERT",
  "params": "path: STEP (.step/.stp, or packed: .stpZ or .step.gz, holding one STEP file), STEP XML .stpx (AP242 Edition 3: an assembly whose .stp/.step part files are read from its folder and below; one component per part, features_added: every Import feature, a part file that is missing or not read is a warning; no link is kept, and flatten, body_index, split_to_files and pmi do not apply), IGES, FreeCAD .FCStd, Rhino .3dm or Creo .prt/.asm file (also a versioned part.prt.3; an assembly's parts are read from its folder), or a file an installed, enabled importer plugin reads (routed to component.insert_design with format?, options?, name?, parent?, translate?, matrix?, tolerance?, axis?, angle?, origin?; importer files require a link and refuse STEP-only options). Built-in files (its bodies join the design as an Import base feature in a new component named after the file, placed in the active component; an assembly's products become nested components, a repeated part one component with an occurrence per placement, all held as one rigid group until component.unlock → path, feature: the Import feature's id, name: its name (a FreeCAD file with only sketches: feature is its first sketch's id, name is the component's name, and history is \"sketches\"), bodies: the bodies it made, by name (created_bodies: the same names), warnings: what the file reader noticed and put right, then each part SMLib's check of the parts finds needs repair (a script's, the CLI's or an agent's call waits for that check; a window's own insert does not), system: the program the file's header names, content_sha256: the SHA-256 of the file's exact bytes, exporter? and exporter_up?: the exporter and which way up its files are, only when the file's header names a program whose up direction is known (SolidCraft's own files: z), transform?: with `matrix` or `translate` and without `split_to_files`, the placement as the design stores it, step_tasks?: work instructions with file-local references (AP242 Edition 4 text files), step_import?: the STEP header (a STEP file read by SolidCraft's own reader), pmi?: with `pmi: true`, what of the file's semantic PMI came in and table_sources? (the file's table records and explicit links, without applying defaults), profile?: while the profiler records, component, component_name, occurrence, subcomponents?, rigid_members?: the occurrences its rigid group holds, group?: the folder, surface_bodies?: [{name, reason?}] the bodies that came in as open surfaces because no closed solid could be made of them (no volume, so clearance and interference checks cannot see them; the reason says why, and the warnings name any face left out; omitted when every body is a solid), representations?: [{part, name?, kind: exact|tessellated, status: used|left_out}] every shape of each part that a STEP file gives several shapes of, naming all but one as alternatives (the bodies come from one of them, exact geometry before a mesh; omitted when the file names none)); folder?: bool (default false; true: an assembly's import, which has subcomponents, goes into a new history folder named `Group #N`); flatten?: bool (default false; true: every solid comes in as a body of the import's own component, with no subcomponents, occurrences, joints or rigid group: a part placed several times is one body per placement where the file places it, and, as no component says which part a body belongs to, its name is prefixed with the outermost named part holding it (`R63: Terminal`), a placeholder name (empty, a bare number, or an exporter's `… STEP translator …`) giving way to its nearest named product's); refused with `split_to_files`); split_to_files?: bool (default false; a STEP `.step`/`.stp` file: true writes each leaf product once as a `.sc` and each assembly node as a `.sc` that links its children, under `split_folder`, then insert the top assembly; mutually exclusive with `flatten` → split_root, split_files); split_folder?: folder path (with `split_to_files`; default: the STEP file's directory); overwrite?: bool (with `split_to_files`; default false: refuse when a target `.sc` already exists); structure?: bool (with `split_to_files`; default true: each linked assembly keeps its components, as Insert Design's Keep its components; false: each linked assembly is one component holding all its bodies); refused without `split_to_files`); name? (the feature's and the component's); up?: z|y (default z: the file's axes are kept; y: the file has Y up, so the import's component is turned a quarter turn about X, Y becoming Z → stand_up: its occurrence); names?: auto|solid|product|instance (default auto: keep meaningful solid names, replace placeholders with the nearest named product, else instance; solid: the solid's own name; product: the part's name; instance: the occurrence's name, else the product's); history?: features|solids for a FreeCAD file (default features: its sketches and the Pad, Pocket, Revolution, Groove, Fillet, Chamfer and primitive features that use them are rebuilt as features in the new component, when every one can be and they build what the file holds → features_added, history: \"features\"; else, or with solids, the file's solids come in as an Import feature, and a warning says why the history was not rebuilt; with features, the file's sketches then come in beside the solids as editable sketches → features_added, history: \"sketches\"; a file with no solid or surface, only sketches, brings its sketches alone in the new component, with no bodies and a warning that it has no solids → features_added, history: \"sketches\"; with solids, such a file is refused, saying so); reader?: solidcraft|cadmpeg for a .step/.stp, .igs/.iges, FreeCAD or Rhino file (default solidcraft: SolidCraft's own STEP or IGES reader, which keeps the STEP text (an IGES file restated as STEP), a FreeCAD or Rhino file's solids restated as STEP by cadmpeg's STEP writer first; cadmpeg: cadmpeg's model read straight into B-rep records, with no STEP text in between, a STEP or IGES file decoded by cadmpeg's STEP or IGES decoder, to compare the two; `flatten` works with either); body_index?: zero-based STEP body occurrence in the reader's order, counting a body that cannot be read and each placement of a repeated part (.step/.stp, SolidCraft reader only); only that body is converted, with its placement and product names, and the design keeps the choice; an index past the last body, or a file or reader that cannot select, is refused; default: every body; translate?: [x, y, z] in mm (numeric, or {\"x\", \"y\", \"z\"}; moves the new component's occurrence in the active component, after `up`, as component.insert_design takes it, including with `split_to_files`; not with `matrix`); matrix?: [12 or 16 numbers] (where the new component's occurrence sits in the active component, after `up`: a rigid row-major 3x4 rotation-and-translation or 4x4 matrix, flat or as rows, as occurrence.move takes it, its translation column (entries 4, 8 and 12) numbers or length expressions: one that names a parameter is kept, and the import follows the parameter when it changes (a grounded one stays); a scale, shear or mirror is refused before the file is read); tolerance? (see occurrence.move); envelope?: \"box\" (also add the import's envelope, a hidden box around every body it placed, in its component, as solid.bounding_solid with `component` makes it → envelope: the body; inspect.clearance and inspect.interference check it instead of the parts with `envelopes: true`); link?: bool (default true: keep a STEP source link for Update Links; false keeps an independent copy; a packed STEP file always comes in as a copy; without a disk path the web app keeps a copy); ",
  "ribbon": [
    {
      "group": "Files",
      "in_menu": false,
      "label": "Insert STEP",
      "tab": "Insert"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SOLID"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | metadata changed | input: modified, output: modified |
| 0.77.0 | unchanged | input: modified, output: modified |
| 0.76.0 | metadata changed | input: modified, output: modified |
| 0.75.0 | metadata changed | input: modified |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | input: modified, output: modified |
| 0.57.0 | metadata changed | input: modified |
| 0.56.0 | metadata changed | input: modified, output: modified |
| 0.54.1 | metadata changed | input: modified, output: modified |
| 0.53.0 | metadata changed | input: modified, output: modified |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | metadata changed | output: modified |
| 0.49.0 | metadata changed | input: modified |
| 0.48.1 | metadata changed | input: modified, output: modified |
| 0.45.0 | metadata changed | input: modified, output: modified |
| 0.43.0 | metadata changed | input: modified |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
