{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "inspect.tolerance_stack",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/inspect.tolerance_stack.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/inspect.tolerance_stack.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/inspect.tolerance_stack.json)

## Input JSON Schema

\`inspect.tolerance\_stack\`: 1D worst-case, RSS and Monte Carlo fit/clearance stackup analysis.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` contributors ` | ` array ` of ([` StackContributorInput `](#input-json-schema-type-stackcontributorinput)) | Yes | Ordered list of 1 to 256 dimensional contributors forming the 1D chain. |  |
| ` min_clearance ` | ` number \| null ` | No | Minimum required clearance in mm below which a build is counted as binding/interfering (default \`0.0\`). | default: ` null `; format: ` "double" ` |
| ` rss_sigma ` | ` number \| null ` | No | Sigma multiplier for the RSS interval \`mean ± rss\_sigma · std\_dev\` (default \`3.0\`, range \`(0, 12\]\`). | default: ` null `; maximum: ` 12 `; exclusiveMinimum: ` 0 ` |
| ` seed ` | ` integer \| null ` | No | Deterministic PRNG seed for the Monte Carlo simulation (default \`42\`). | default: ` null `; minimum: ` 0 `; format: ` "uint64" ` |
| ` trials ` | ` integer \| null ` | No | Number of deterministic Monte Carlo trials (1 to 500000, default \`10000\`). | default: ` null `; minimum: ` 1 `; maximum: ` 500000 `; format: ` "uint64" ` |


### Structure: ` contributors `

- ` Array item ` — [` StackContributorInput `](#input-json-schema-type-stackcontributorinput)

### Referenced types

#### Input JSON Schema type CoatingEffect

` "reduce_clearance" ` \| ` "add_to_dimension" `

How surface coating buildup shifts the 1D stackup clearance.

- ` oneOf 1 ` — ` "reduce_clearance" `: Coating adds material on every coated surface and always reduces mating clearance (shrinks internal bores/slots and enlarges external pins/tabs) by \`−\|sign\| · coating\_surfaces · coating\_thickness\`.
- ` oneOf 2 ` — ` "add_to_dimension" `: Coating increases this contributor's dimension by \`+coating\_surfaces · coating\_thickness\` before multiplying by \`sign\` (for spacers or shims whose coating opens a gap).

#### Input JSON Schema type DrawingDimensionId

` string `

A dimension's id: 13 characters of lowercase Crockford base32. pattern: ` "^[0-9a-hjkmnp-tv-z]{13}$" `


#### Input JSON Schema type DrawingDimensionReference

` object `

A live measurement in one saved drawing. IDs keep the source independent of the open view.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dimension ` | [` DrawingDimensionId `](#input-json-schema-type-drawingdimensionid) | Yes | The dimension's stable ID, as \`drawing.dimension.add\` reports it. |  |
| ` drawing ` | [` DrawingDimensionId `](#input-json-schema-type-drawingdimensionid) | Yes | The drawing's stable ID, as \`drawing.create\` or \`drawing.inspect\` reports it. |  |
| ` member ` | ` integer \| null ` | No | Zero-based member of a chain, baseline or ordinate dimension; required for those kinds. | minimum: ` 0 `; format: ` "uint" ` |


#### Input JSON Schema type StackContributorInput

` object `

One dimensional contributor in a 1D tolerance stackup chain.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` coating_effect ` | [` CoatingEffect `](#input-json-schema-type-coatingeffect) \| ` null ` | No | How coating buildup affects the stack clearance (default \`reduce\_clearance\`). | default: ` null ` |
| ` coating_surfaces ` | ` integer \| null ` | No | Number of coated surfaces on this contributor (0 to 16; defaults to \`1\` when \`coating\_thickness \> 0\`, else \`0\`; use \`2\` for a cylindrical diameter). | default: ` null `; minimum: ` 0 `; maximum: ` 16 `; format: ` "uint32" ` |
| ` coating_thickness ` | ` number \| null ` | No | Nominal coating buildup thickness per coated surface in mm (non-negative, default \`0.0\`; e.g. \`0.025\` mm for Type III hardcoat anodize buildup). | default: ` null `; minimum: ` 0.0 `; format: ` "double" ` |
| ` coating_tolerance ` | ` number \| null ` | No | Symmetric \`±\` tolerance on per-surface coating thickness in mm (non-negative, at most \`coating\_thickness\`, default \`0.0\`). | default: ` null `; minimum: ` 0.0 `; format: ` "double" ` |
| ` distribution ` | [` ToleranceDistribution `](#input-json-schema-type-tolerancedistribution) \| ` null ` | No | Statistical distribution across this contributor's tolerance band (default \`normal\`). | default: ` null ` |
| ` drawing_dimension ` | [` DrawingDimensionReference `](#input-json-schema-type-drawingdimensionreference) \| ` null ` | No | A drawing dimension resolved from its named geometry each time the stack is inspected. Reads the current measurement in model mm, never overridden text or a historical value. | default: ` null ` |
| ` minus ` | ` number \| null ` | No | Lower tolerance deviation in mm (e.g. \`-0.025\`, or positive for ISO interference fits). Must satisfy \`minus \<= plus\`. | default: ` null `; format: ` "double" ` |
| ` name ` | ` string \| null ` | No | Display name for this contributor (defaults to \`item\_\<index\>\`). | default: ` null ` |
| ` nominal ` | ` number \| null ` | No | Fixed nominal dimension in mm. Give exactly one of \`nominal\`, \`parameter\` or \`drawing\_dimension\`. | default: ` null `; format: ` "double" ` |
| ` parameter ` | ` string \| null ` | No | Name of a design length parameter, evaluated at full precision in mm. Unitless values retain their mm interpretation. | default: ` null ` |
| ` plus ` | ` number \| null ` | No | Upper tolerance deviation in mm (e.g. \`+0.025\`, or \`0.0\` / negative for ISO shaft fits). Must satisfy \`minus \<= plus\`. | default: ` null `; format: ` "double" ` |
| ` sigma_level ` | ` number \| null ` | No | Process sigma level spanning the tolerance half-width for \`normal\` contributors (e.g. \`3.0\` for \`±3σ\` / \`C\_p = 1.0\`, \`6.0\` for Six Sigma; default \`3.0\`, range \`(0, 12\]\`). | default: ` null `; maximum: ` 12 `; exclusiveMinimum: ` 0 ` |
| ` sign ` | ` number \| null ` | No | Sensitivity / direction coefficient in the stack equation \`G = Σ sign\_i · x\_i\` (default \`+1.0\`; use \`+1\` for gap-opening features like bores/slots and \`-1\` for gap-closing features like pins/tabs). Must be finite and non-zero. | default: ` null `; format: ` "double" ` |
| ` tolerance ` | ` number \| null ` | No | Symmetric bilateral tolerance \`±t\` in mm (non-negative). Cannot be combined with \`plus\` or \`minus\`. | default: ` null `; minimum: ` 0.0 `; format: ` "double" ` |


#### Input JSON Schema type ToleranceDistribution

` "normal" ` \| ` "uniform" ` \| ` "triangular" `

Statistical distribution assumed across a contributor's tolerance band.

- ` oneOf 1 ` — ` "normal" `: Gaussian distribution centred on the tolerance band midpoint with \`±sigma\_level·σ\` spanning the band (default: \`3σ\`, \`C\_p = 1.0\`).
- ` oneOf 2 ` — ` "uniform" `: Uniform distribution over \`\[midpoint − half\_band, midpoint + half\_band\]\`.
- ` oneOf 3 ` — ` "triangular" `: Symmetric triangular distribution over \`\[midpoint − half\_band, midpoint + half\_band\]\`.

### Exact Input JSON Schema

```json
{
  "$defs": {
    "CoatingEffect": {
      "description": "How surface coating buildup shifts the 1D stackup clearance.",
      "oneOf": [
        {
          "const": "reduce_clearance",
          "description": "Coating adds material on every coated surface and always reduces mating clearance\n(shrinks internal bores/slots and enlarges external pins/tabs) by\n`−|sign| · coating_surfaces · coating_thickness`.",
          "type": "string"
        },
        {
          "const": "add_to_dimension",
          "description": "Coating increases this contributor's dimension by `+coating_surfaces · coating_thickness`\nbefore multiplying by `sign` (for spacers or shims whose coating opens a gap).",
          "type": "string"
        }
      ]
    },
    "DrawingDimensionId": {
      "description": "A dimension's id: 13 characters of lowercase Crockford base32.",
      "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
      "type": "string"
    },
    "DrawingDimensionReference": {
      "additionalProperties": false,
      "description": "A live measurement in one saved drawing. IDs keep the source independent of the open view.",
      "properties": {
        "dimension": {
          "$ref": "#/$defs/DrawingDimensionId",
          "description": "The dimension's stable ID, as `drawing.dimension.add` reports it."
        },
        "drawing": {
          "$ref": "#/$defs/DrawingDimensionId",
          "description": "The drawing's stable ID, as `drawing.create` or `drawing.inspect` reports it."
        },
        "member": {
          "description": "Zero-based member of a chain, baseline or ordinate dimension; required for those kinds.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        }
      },
      "required": [
        "drawing",
        "dimension"
      ],
      "type": "object"
    },
    "StackContributorInput": {
      "additionalProperties": false,
      "description": "One dimensional contributor in a 1D tolerance stackup chain.",
      "properties": {
        "coating_effect": {
          "anyOf": [
            {
              "$ref": "#/$defs/CoatingEffect"
            },
            {
              "type": "null"
            }
          ],
          "default": null,
          "description": "How coating buildup affects the stack clearance (default `reduce_clearance`)."
        },
        "coating_surfaces": {
          "default": null,
          "description": "Number of coated surfaces on this contributor (0 to 16; defaults to `1` when\n`coating_thickness > 0`, else `0`; use `2` for a cylindrical diameter).",
          "format": "uint32",
          "maximum": 16,
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "coating_thickness": {
          "default": null,
          "description": "Nominal coating buildup thickness per coated surface in mm (non-negative, default `0.0`;\ne.g. `0.025` mm for Type III hardcoat anodize buildup).",
          "format": "double",
          "minimum": 0.0,
          "type": [
            "number",
            "null"
          ]
        },
        "coating_tolerance": {
          "default": null,
          "description": "Symmetric `±` tolerance on per-surface coating thickness in mm (non-negative, at most\n`coating_thickness`, default `0.0`).",
          "format": "double",
          "minimum": 0.0,
          "type": [
            "number",
            "null"
          ]
        },
        "distribution": {
          "anyOf": [
            {
              "$ref": "#/$defs/ToleranceDistribution"
            },
            {
              "type": "null"
            }
          ],
          "default": null,
          "description": "Statistical distribution across this contributor's tolerance band (default `normal`)."
        },
        "drawing_dimension": {
          "anyOf": [
            {
              "$ref": "#/$defs/DrawingDimensionReference"
            },
            {
              "type": "null"
            }
          ],
          "default": null,
          "description": "A drawing dimension resolved from its named geometry each time the stack is inspected.\nReads the current measurement in model mm, never overridden text or a historical value."
        },
        "minus": {
          "default": null,
          "description": "Lower tolerance deviation in mm (e.g. `-0.025`, or positive for ISO interference fits).\nMust satisfy `minus <= plus`.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "name": {
          "default": null,
          "description": "Display name for this contributor (defaults to `item_<index>`).",
          "type": [
            "string",
            "null"
          ]
        },
        "nominal": {
          "default": null,
          "description": "Fixed nominal dimension in mm. Give exactly one of `nominal`, `parameter` or `drawing_dimension`.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "parameter": {
          "default": null,
          "description": "Name of a design length parameter, evaluated at full precision in mm. Unitless values retain their mm interpretation.",
          "type": [
            "string",
            "null"
          ]
        },
        "plus": {
          "default": null,
          "description": "Upper tolerance deviation in mm (e.g. `+0.025`, or `0.0` / negative for ISO shaft fits).\nMust satisfy `minus <= plus`.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "sigma_level": {
          "default": null,
          "description": "Process sigma level spanning the tolerance half-width for `normal` contributors (e.g. `3.0`\nfor `±3σ` / `C_p = 1.0`, `6.0` for Six Sigma; default `3.0`, range `(0, 12]`).",
          "exclusiveMinimum": 0,
          "maximum": 12,
          "type": [
            "number",
            "null"
          ]
        },
        "sign": {
          "default": null,
          "description": "Sensitivity / direction coefficient in the stack equation `G = Σ sign_i · x_i` (default\n`+1.0`; use `+1` for gap-opening features like bores/slots and `-1` for gap-closing\nfeatures like pins/tabs). Must be finite and non-zero.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "tolerance": {
          "default": null,
          "description": "Symmetric bilateral tolerance `±t` in mm (non-negative). Cannot be combined with `plus` or\n`minus`.",
          "format": "double",
          "minimum": 0.0,
          "type": [
            "number",
            "null"
          ]
        }
      },
      "type": "object"
    },
    "ToleranceDistribution": {
      "description": "Statistical distribution assumed across a contributor's tolerance band.",
      "oneOf": [
        {
          "const": "normal",
          "description": "Gaussian distribution centred on the tolerance band midpoint with `±sigma_level·σ` spanning\nthe band (default: `3σ`, `C_p = 1.0`).",
          "type": "string"
        },
        {
          "const": "uniform",
          "description": "Uniform distribution over `[midpoint − half_band, midpoint + half_band]`.",
          "type": "string"
        },
        {
          "const": "triangular",
          "description": "Symmetric triangular distribution over `[midpoint − half_band, midpoint + half_band]`.",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`inspect.tolerance_stack`: 1D worst-case, RSS and Monte Carlo fit/clearance stackup analysis.",
  "properties": {
    "contributors": {
      "description": "Ordered list of 1 to 256 dimensional contributors forming the 1D chain.",
      "items": {
        "$ref": "#/$defs/StackContributorInput"
      },
      "type": "array"
    },
    "min_clearance": {
      "default": null,
      "description": "Minimum required clearance in mm below which a build is counted as binding/interfering\n(default `0.0`).",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "rss_sigma": {
      "default": null,
      "description": "Sigma multiplier for the RSS interval `mean ± rss_sigma · std_dev` (default `3.0`, range\n`(0, 12]`).",
      "exclusiveMinimum": 0,
      "maximum": 12,
      "type": [
        "number",
        "null"
      ]
    },
    "seed": {
      "default": null,
      "description": "Deterministic PRNG seed for the Monte Carlo simulation (default `42`).",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "trials": {
      "default": null,
      "description": "Number of deterministic Monte Carlo trials (1 to 500000, default `10000`).",
      "format": "uint64",
      "maximum": 500000,
      "minimum": 1,
      "type": [
        "integer",
        "null"
      ]
    }
  },
  "required": [
    "contributors"
  ],
  "title": "ToleranceStackParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

\`inspect.tolerance\_stack\`'s reply.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` coating_shift_total ` | ` number ` | Yes | Total clearance shift from surface coating buildup in mm. | format: ` "double" ` |
| ` contributors ` | ` array ` of ([` StackContributorReport `](#output-json-schema-type-stackcontributorreport)) | Yes | Per-contributor breakdown and variance sensitivity shares. |  |
| ` min_clearance ` | ` number ` | Yes | Clearance threshold below which a build is counted as binding/interfering in mm. | format: ` "double" ` |
| ` monte_carlo ` | [` MonteCarloSummary `](#output-json-schema-type-montecarlosummary) | Yes | Deterministic-seed Monte Carlo simulation results. |  |
| ` nominal ` | ` number ` | Yes | Nominal clearance in mm including surface coating buildup. | format: ` "double" ` |
| ` nominal_uncoated ` | ` number ` | Yes | Nominal clearance in mm before surface coating buildup. | format: ` "double" ` |
| ` rss ` | [` RssSummary `](#output-json-schema-type-rsssummary) | Yes | Root-sum-square statistical bounds and analytical normal-sum bind probability. |  |
| ` worst_case ` | [` WorstCaseSummary `](#output-json-schema-type-worstcasesummary) | Yes | Worst-case bounds and interference flag. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` contributors `

- ` Array item ` — [` StackContributorReport `](#output-json-schema-type-stackcontributorreport)

### Referenced types

#### Output JSON Schema type DrawingDimensionId

` string `

A dimension's id: 13 characters of lowercase Crockford base32. pattern: ` "^[0-9a-hjkmnp-tv-z]{13}$" `


#### Output JSON Schema type DrawingDimensionReference

` object `

A live measurement in one saved drawing. IDs keep the source independent of the open view.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dimension ` | [` DrawingDimensionId `](#output-json-schema-type-drawingdimensionid) | Yes | The dimension's stable ID, as \`drawing.dimension.add\` reports it. |  |
| ` drawing ` | [` DrawingDimensionId `](#output-json-schema-type-drawingdimensionid) | Yes | The drawing's stable ID, as \`drawing.create\` or \`drawing.inspect\` reports it. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` member ` | ` integer \| null ` | No | Zero-based member of a chain, baseline or ordinate dimension; required for those kinds. | minimum: ` 0 `; format: ` "uint" ` |


#### Output JSON Schema type MonteCarloSummary

` object `

Deterministic-seed Monte Carlo simulation summary.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bind_count ` | ` integer ` | Yes | Count of trials with \`clearance \< min\_clearance\`. | minimum: ` 0 `; format: ` "uint64" ` |
| ` max ` | ` number ` | Yes | Maximum observed clearance across all trials in mm. | format: ` "double" ` |
| ` mean ` | ` number ` | Yes | Sample mean clearance in mm. | format: ` "double" ` |
| ` min ` | ` number ` | Yes | Minimum observed clearance across all trials in mm. | format: ` "double" ` |
| ` p01 ` | ` number ` | Yes | 1st percentile clearance in mm. | format: ` "double" ` |
| ` p05 ` | ` number ` | Yes | 5th percentile clearance in mm. | format: ` "double" ` |
| ` p50 ` | ` number ` | Yes | 50th percentile (median) clearance in mm. | format: ` "double" ` |
| ` p95 ` | ` number ` | Yes | 95th percentile clearance in mm. | format: ` "double" ` |
| ` p99 ` | ` number ` | Yes | 99th percentile clearance in mm. | format: ` "double" ` |
| ` p_bind ` | ` number ` | Yes | Empirical bind probability \`bind\_count / trials\`. | format: ` "double" ` |
| ` seed ` | ` integer ` | Yes | PRNG seed used. | minimum: ` 0 `; format: ` "uint64" ` |
| ` std_dev ` | ` number ` | Yes | Sample standard deviation in mm. | format: ` "double" ` |
| ` trials ` | ` integer ` | Yes | Number of trials simulated. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type RssSummary

` object `

Root-sum-square (statistical) clearance summary.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` binds ` | ` boolean ` | Yes | Whether \`min \< min\_clearance\`. |  |
| ` max ` | ` number ` | Yes | Statistical upper bound \`mean + sigma\_multiplier · std\_dev\` in mm. | format: ` "double" ` |
| ` mean ` | ` number ` | Yes | Mean clearance in mm (using each contributor's tolerance-band midpoint and coating shift). | format: ` "double" ` |
| ` min ` | ` number ` | Yes | Statistical lower bound \`mean − sigma\_multiplier · std\_dev\` in mm. | format: ` "double" ` |
| ` p_bind_analytical ` | ` number ` | Yes | Normal-approximation probability \`P(clearance \< min\_clearance)\` (exact for all-normal chains). | format: ` "double" ` |
| ` sigma_multiplier ` | ` number ` | Yes | Sigma multiplier applied for \`min\` and \`max\`. | format: ` "double" ` |
| ` std_dev ` | ` number ` | Yes | Combined 1σ standard deviation in mm. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type StackContributorReport

` object `

Per-contributor breakdown in the stackup reply.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` coating_shift ` | ` number ` | Yes | Net shift applied to the stack clearance by surface coating buildup in mm. | format: ` "double" ` |
| ` distribution ` | [` ToleranceDistribution `](#output-json-schema-type-tolerancedistribution) | Yes | Distribution used for this contributor. |  |
| ` effective_mean ` | ` number ` | Yes | Mean contribution to the stack clearance (including coating shift) in mm. | format: ` "double" ` |
| ` minus ` | ` number ` | Yes | Lower tolerance deviation in mm. | format: ` "double" ` |
| ` name ` | ` string ` | Yes | Contributor name. |  |
| ` nominal ` | ` number ` | Yes | Nominal dimension in mm. | format: ` "double" ` |
| ` plus ` | ` number ` | Yes | Upper tolerance deviation in mm. | format: ` "double" ` |
| ` sign ` | ` number ` | Yes | Sensitivity / direction coefficient. | format: ` "double" ` |
| ` std_dev ` | ` number ` | Yes | 1σ standard deviation contributed to the stack clearance in mm. | format: ` "double" ` |
| ` variance_share_pct ` | ` number ` | Yes | Share of total stack variance (\`σ\_i² / σ\_total² × 100\`, or \`0\` if total variance is zero). | format: ` "double" ` |
| ` worst_case_half_band ` | ` number ` | Yes | Worst-case half-band contributed to the stack (dimension + coating) in mm. | format: ` "double" ` |
| ` drawing_dimension ` | [` DrawingDimensionReference `](#output-json-schema-type-drawingdimensionreference) \| ` null ` | No | The drawing measurement that supplies this contributor's current nominal. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` parameter ` | ` string \| null ` | No | Linked design parameter name when resolved from the open document. |  |


#### Output JSON Schema type ToleranceDistribution

` "normal" ` \| ` "uniform" ` \| ` "triangular" `

Statistical distribution assumed across a contributor's tolerance band.

- ` oneOf 1 ` — ` "normal" `: Gaussian distribution centred on the tolerance band midpoint with \`±sigma\_level·σ\` spanning the band (default: \`3σ\`, \`C\_p = 1.0\`).
- ` oneOf 2 ` — ` "uniform" `: Uniform distribution over \`\[midpoint − half\_band, midpoint + half\_band\]\`.
- ` oneOf 3 ` — ` "triangular" `: Symmetric triangular distribution over \`\[midpoint − half\_band, midpoint + half\_band\]\`.

#### Output JSON Schema type WorstCaseSummary

` object `

Worst-case clearance summary.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` binds ` | ` boolean ` | Yes | Whether \`min \< min\_clearance\` (worst-case bind or interference). |  |
| ` half_band ` | ` number ` | Yes | Half-width \`(max − min) / 2\` in mm. | format: ` "double" ` |
| ` max ` | ` number ` | Yes | Maximum possible clearance in mm. | format: ` "double" ` |
| ` min ` | ` number ` | Yes | Minimum possible clearance in mm. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "DrawingDimensionId": {
      "description": "A dimension's id: 13 characters of lowercase Crockford base32.",
      "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
      "type": "string"
    },
    "DrawingDimensionReference": {
      "additionalProperties": false,
      "description": "A live measurement in one saved drawing. IDs keep the source independent of the open view.",
      "properties": {
        "dimension": {
          "$ref": "#/$defs/DrawingDimensionId",
          "description": "The dimension's stable ID, as `drawing.dimension.add` reports it."
        },
        "drawing": {
          "$ref": "#/$defs/DrawingDimensionId",
          "description": "The drawing's stable ID, as `drawing.create` or `drawing.inspect` reports it."
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "member": {
          "description": "Zero-based member of a chain, baseline or ordinate dimension; required for those kinds.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        }
      },
      "required": [
        "drawing",
        "dimension"
      ],
      "type": "object"
    },
    "MonteCarloSummary": {
      "description": "Deterministic-seed Monte Carlo simulation summary.",
      "properties": {
        "bind_count": {
          "description": "Count of trials with `clearance < min_clearance`.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "max": {
          "description": "Maximum observed clearance across all trials in mm.",
          "format": "double",
          "type": "number"
        },
        "mean": {
          "description": "Sample mean clearance in mm.",
          "format": "double",
          "type": "number"
        },
        "min": {
          "description": "Minimum observed clearance across all trials in mm.",
          "format": "double",
          "type": "number"
        },
        "p01": {
          "description": "1st percentile clearance in mm.",
          "format": "double",
          "type": "number"
        },
        "p05": {
          "description": "5th percentile clearance in mm.",
          "format": "double",
          "type": "number"
        },
        "p50": {
          "description": "50th percentile (median) clearance in mm.",
          "format": "double",
          "type": "number"
        },
        "p95": {
          "description": "95th percentile clearance in mm.",
          "format": "double",
          "type": "number"
        },
        "p99": {
          "description": "99th percentile clearance in mm.",
          "format": "double",
          "type": "number"
        },
        "p_bind": {
          "description": "Empirical bind probability `bind_count / trials`.",
          "format": "double",
          "type": "number"
        },
        "seed": {
          "description": "PRNG seed used.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "std_dev": {
          "description": "Sample standard deviation in mm.",
          "format": "double",
          "type": "number"
        },
        "trials": {
          "description": "Number of trials simulated.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "trials",
        "seed",
        "mean",
        "std_dev",
        "min",
        "max",
        "p01",
        "p05",
        "p50",
        "p95",
        "p99",
        "bind_count",
        "p_bind"
      ],
      "type": "object"
    },
    "RssSummary": {
      "description": "Root-sum-square (statistical) clearance summary.",
      "properties": {
        "binds": {
          "description": "Whether `min < min_clearance`.",
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "max": {
          "description": "Statistical upper bound `mean + sigma_multiplier · std_dev` in mm.",
          "format": "double",
          "type": "number"
        },
        "mean": {
          "description": "Mean clearance in mm (using each contributor's tolerance-band midpoint and coating shift).",
          "format": "double",
          "type": "number"
        },
        "min": {
          "description": "Statistical lower bound `mean − sigma_multiplier · std_dev` in mm.",
          "format": "double",
          "type": "number"
        },
        "p_bind_analytical": {
          "description": "Normal-approximation probability `P(clearance < min_clearance)` (exact for all-normal\nchains).",
          "format": "double",
          "type": "number"
        },
        "sigma_multiplier": {
          "description": "Sigma multiplier applied for `min` and `max`.",
          "format": "double",
          "type": "number"
        },
        "std_dev": {
          "description": "Combined 1σ standard deviation in mm.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "mean",
        "std_dev",
        "sigma_multiplier",
        "min",
        "max",
        "p_bind_analytical",
        "binds"
      ],
      "type": "object"
    },
    "StackContributorReport": {
      "description": "Per-contributor breakdown in the stackup reply.",
      "properties": {
        "coating_shift": {
          "description": "Net shift applied to the stack clearance by surface coating buildup in mm.",
          "format": "double",
          "type": "number"
        },
        "distribution": {
          "$ref": "#/$defs/ToleranceDistribution",
          "description": "Distribution used for this contributor."
        },
        "drawing_dimension": {
          "anyOf": [
            {
              "$ref": "#/$defs/DrawingDimensionReference"
            },
            {
              "type": "null"
            }
          ],
          "description": "The drawing measurement that supplies this contributor's current nominal."
        },
        "effective_mean": {
          "description": "Mean contribution to the stack clearance (including coating shift) in mm.",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "minus": {
          "description": "Lower tolerance deviation in mm.",
          "format": "double",
          "type": "number"
        },
        "name": {
          "description": "Contributor name.",
          "type": "string"
        },
        "nominal": {
          "description": "Nominal dimension in mm.",
          "format": "double",
          "type": "number"
        },
        "parameter": {
          "description": "Linked design parameter name when resolved from the open document.",
          "type": [
            "string",
            "null"
          ]
        },
        "plus": {
          "description": "Upper tolerance deviation in mm.",
          "format": "double",
          "type": "number"
        },
        "sign": {
          "description": "Sensitivity / direction coefficient.",
          "format": "double",
          "type": "number"
        },
        "std_dev": {
          "description": "1σ standard deviation contributed to the stack clearance in mm.",
          "format": "double",
          "type": "number"
        },
        "variance_share_pct": {
          "description": "Share of total stack variance (`σ_i² / σ_total² × 100`, or `0` if total variance is zero).",
          "format": "double",
          "type": "number"
        },
        "worst_case_half_band": {
          "description": "Worst-case half-band contributed to the stack (dimension + coating) in mm.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "name",
        "nominal",
        "plus",
        "minus",
        "sign",
        "effective_mean",
        "worst_case_half_band",
        "coating_shift",
        "std_dev",
        "variance_share_pct",
        "distribution"
      ],
      "type": "object"
    },
    "ToleranceDistribution": {
      "description": "Statistical distribution assumed across a contributor's tolerance band.",
      "oneOf": [
        {
          "const": "normal",
          "description": "Gaussian distribution centred on the tolerance band midpoint with `±sigma_level·σ` spanning\nthe band (default: `3σ`, `C_p = 1.0`).",
          "type": "string"
        },
        {
          "const": "uniform",
          "description": "Uniform distribution over `[midpoint − half_band, midpoint + half_band]`.",
          "type": "string"
        },
        {
          "const": "triangular",
          "description": "Symmetric triangular distribution over `[midpoint − half_band, midpoint + half_band]`.",
          "type": "string"
        }
      ]
    },
    "WorstCaseSummary": {
      "description": "Worst-case clearance summary.",
      "properties": {
        "binds": {
          "description": "Whether `min < min_clearance` (worst-case bind or interference).",
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "half_band": {
          "description": "Half-width `(max − min) / 2` in mm.",
          "format": "double",
          "type": "number"
        },
        "max": {
          "description": "Maximum possible clearance in mm.",
          "format": "double",
          "type": "number"
        },
        "min": {
          "description": "Minimum possible clearance in mm.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "min",
        "max",
        "half_band",
        "binds"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "`inspect.tolerance_stack`'s reply.",
  "properties": {
    "coating_shift_total": {
      "description": "Total clearance shift from surface coating buildup in mm.",
      "format": "double",
      "type": "number"
    },
    "contributors": {
      "description": "Per-contributor breakdown and variance sensitivity shares.",
      "items": {
        "$ref": "#/$defs/StackContributorReport"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "min_clearance": {
      "description": "Clearance threshold below which a build is counted as binding/interfering in mm.",
      "format": "double",
      "type": "number"
    },
    "monte_carlo": {
      "$ref": "#/$defs/MonteCarloSummary",
      "description": "Deterministic-seed Monte Carlo simulation results."
    },
    "nominal": {
      "description": "Nominal clearance in mm including surface coating buildup.",
      "format": "double",
      "type": "number"
    },
    "nominal_uncoated": {
      "description": "Nominal clearance in mm before surface coating buildup.",
      "format": "double",
      "type": "number"
    },
    "rss": {
      "$ref": "#/$defs/RssSummary",
      "description": "Root-sum-square statistical bounds and analytical normal-sum bind probability."
    },
    "worst_case": {
      "$ref": "#/$defs/WorstCaseSummary",
      "description": "Worst-case bounds and interference flag."
    }
  },
  "required": [
    "nominal",
    "nominal_uncoated",
    "coating_shift_total",
    "min_clearance",
    "worst_case",
    "rss",
    "monte_carlo",
    "contributors"
  ],
  "title": "ToleranceStackReply",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
contributors: [{name?, nominal? (mm) | parameter? (design length parameter name) | drawing_dimension?: {drawing: id, dimension: id, member?: zero-based chain/set member}, tolerance? (±mm) | plus?/minus? (mm), sign?: +1|-1|number (default 1), coating_thickness?: mm (default 0), coating_tolerance?: ±mm (default 0), coating_surfaces?: 0..=16, coating_effect?: reduce_clearance|add_to_dimension, distribution?: normal|uniform|triangular, sigma_level?: (0, 12] (default 3)}], min_clearance?: mm (default 0), rss_sigma?: (0, 12] (default 3), trials?: 1..=500000 (default 10000), seed?: u64 (default 42). Sources are resolved afresh; drawing values use the saved view, never overridden text or last_good. Broken links name their contributor. → nominal, nominal_uncoated, coating_shift_total, min_clearance, worst_case: {min, max, half_band, binds}, rss: {mean, std_dev, sigma_multiplier, min, max, p_bind_analytical, binds}, monte_carlo: {trials, seed, mean, std_dev, min, max, p01, p05, p50, p95, p99, bind_count, p_bind}, contributors: [{...}]
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "measure",
  "id": "inspect.tolerance_stack",
  "label": "Tolerance Stackup",
  "panel": "",
  "params": "contributors: [{name?, nominal? (mm) | parameter? (design length parameter name) | drawing_dimension?: {drawing: id, dimension: id, member?: zero-based chain/set member}, tolerance? (±mm) | plus?/minus? (mm), sign?: +1|-1|number (default 1), coating_thickness?: mm (default 0), coating_tolerance?: ±mm (default 0), coating_surfaces?: 0..=16, coating_effect?: reduce_clearance|add_to_dimension, distribution?: normal|uniform|triangular, sigma_level?: (0, 12] (default 3)}], min_clearance?: mm (default 0), rss_sigma?: (0, 12] (default 3), trials?: 1..=500000 (default 10000), seed?: u64 (default 42). Sources are resolved afresh; drawing values use the saved view, never overridden text or last_good. Broken links name their contributor. → nominal, nominal_uncoated, coating_shift_total, min_clearance, worst_case: {min, max, half_band, binds}, rss: {mean, std_dev, sigma_multiplier, min, max, p_bind_analytical, binds}, monte_carlo: {trials, seed, mean, std_dev, min, max, p01, p05, p50, p95, p99, bind_count, p_bind}, contributors: [{...}]",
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
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | added | not compared |

Metadata changes are not a compatibility guarantee.
