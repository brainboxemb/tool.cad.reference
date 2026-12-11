{
  "referenceBackend": "solidcraft",
  "referenceCategory": "document",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "document.inspect",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/document.inspect.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/document.inspect.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/document.inspect.json)

## Input JSON Schema

Read the design: its name, units, properties, parameters, timeline, bodies and sketches, the selection and the undo and redo depth. Read-only.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | [` BodiesDetail `](#input-json-schema-type-bodiesdetail) \| ` null ` | No | How much of each body to give: true (the default) as \`measure\` says; \`"names"\` only their names, nothing measured; false leaves \`bodies\` out. |  |
| ` measure ` | ` boolean \| null ` | No | Measure each body too (volume, area, centre of mass, box, counts, as \`inspect.measure\` does), in place of its feature. Default: false. | default: ` null ` |
| ` sketch_counts ` | ` boolean \| null ` | No | Give each sketch also its plane and its number of points and constraints. Default: false. | default: ` null ` |
| ` timeline ` | [` TimelineDetail `](#input-json-schema-type-timelinedetail) \| ` null ` | No | How much of the timeline to give: true (the default) each feature with its state and timing; \`"summary"\` each as its id, name and type, with \`error\`, \`warning\`, \`suppressed\` and \`rolled\_back\` only when it has them (a reply a large design keeps small). Both include \`timeline\_folders\`; false leaves out \`timeline\` and \`timeline\_folders\`. |  |


### Structure: ` bodies `

- ` anyOf 1 ` — [` BodiesDetail `](#input-json-schema-type-bodiesdetail)
- ` anyOf 2 ` — ` null `

### Structure: ` timeline `

- ` anyOf 1 ` — [` TimelineDetail `](#input-json-schema-type-timelinedetail)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type BodiesDetail

` boolean ` \| ` string `

true: each body as \`measure\` says; "names": only the body names, nothing measured; false: no bodies.

- ` anyOf 1 ` — ` boolean `
- ` anyOf 2 ` — ` string `: enum: ` ["names"] `

#### Input JSON Schema type TimelineDetail

` boolean ` \| ` string `

true: every feature with its state and timing; "summary": id, name and type, with error, warning, suppressed and rolled\_back only when set; false: no timeline.

- ` anyOf 1 ` — ` boolean `
- ` anyOf 2 ` — ` string `: enum: ` ["summary"] `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "BodiesDetail": {
      "anyOf": [
        {
          "type": "boolean"
        },
        {
          "enum": [
            "names"
          ],
          "type": "string"
        }
      ],
      "description": "true: each body as `measure` says; \"names\": only the body names, nothing measured; false: no bodies."
    },
    "TimelineDetail": {
      "anyOf": [
        {
          "type": "boolean"
        },
        {
          "enum": [
            "summary"
          ],
          "type": "string"
        }
      ],
      "description": "true: every feature with its state and timing; \"summary\": id, name and type, with error, warning, suppressed and rolled_back only when set; false: no timeline."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Read the design: its name, units, properties, parameters, timeline, bodies and sketches, the\nselection and the undo and redo depth. Read-only.",
  "properties": {
    "bodies": {
      "anyOf": [
        {
          "$ref": "#/$defs/BodiesDetail"
        },
        {
          "type": "null"
        }
      ],
      "description": "How much of each body to give: true (the default) as `measure` says; `\"names\"` only their\nnames, nothing measured; false leaves `bodies` out."
    },
    "measure": {
      "default": null,
      "description": "Measure each body too (volume, area, centre of mass, box, counts, as `inspect.measure`\ndoes), in place of its feature. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "sketch_counts": {
      "default": null,
      "description": "Give each sketch also its plane and its number of points and constraints. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "timeline": {
      "anyOf": [
        {
          "$ref": "#/$defs/TimelineDetail"
        },
        {
          "type": "null"
        }
      ],
      "description": "How much of the timeline to give: true (the default) each feature with its state and\ntiming; `\"summary\"` each as its id, name and type, with `error`, `warning`, `suppressed`\nand `rolled_back` only when it has them (a reply a large design keeps small). Both include\n`timeline_folders`; false leaves out `timeline` and `timeline_folders`."
    }
  },
  "title": "DocumentInspectParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`document.inspect\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` active_sketch ` | ` integer \| null ` | Yes | The sketch being edited, by feature id; \`null\` when none. | minimum: ` 0 `; format: ` "uint64" ` |
| ` dirty ` | ` boolean ` | Yes | Whether it has changes that are not saved. |  |
| ` hidden_origin ` | ` array ` of (` string `) | Yes | The parts of the origin that are hidden, by name. |  |
| ` marker ` | ` integer ` | Yes | The timeline marker: features from this index on are rolled back. | minimum: ` 0 `; format: ` "uint" ` |
| ` metadata ` | ` object ` | Yes | Its metadata object as saved, other tools' keys included. |  |
| ` name ` | ` string ` | Yes | The design's name. |  |
| ` params ` | ` array ` of ([` DocumentParam `](#output-json-schema-type-documentparam)) | Yes | The design's parameters. |  |
| ` path ` | ` string \| null ` | Yes | The file it is saved in; \`null\` when it has none. |  |
| ` redo ` | ` integer ` | Yes | How many redo steps there are. | minimum: ` 0 `; format: ` "uint" ` |
| ` revision ` | ` integer ` | Yes | How many times the session's design changed. | minimum: ` 0 `; format: ` "uint64" ` |
| ` selection ` | ` array ` of (` object `) | Yes | What is selected, each as the selection commands take it. |  |
| ` sketches ` | ` array ` of ([` DocumentSketch `](#output-json-schema-type-documentsketch)) | Yes | Its sketches. |  |
| ` undo ` | ` integer ` | Yes | How many undo steps there are. | minimum: ` 0 `; format: ` "uint" ` |
| ` units ` | ` string ` | Yes | Its length unit. |  |
| ` bodies ` | [` DocumentBodies `](#output-json-schema-type-documentbodies) \| ` null ` | No | Its bodies (only their names with \`bodies: "names"\`); left out with \`bodies: false\`. |  |
| ` defects ` | ` array ` of ([` GeometryDefect `](#output-json-schema-type-geometrydefect)) | No | What imports found wrong with the geometry of the parts they brought in, as the Browser marks it; left out when nothing is. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` timeline ` | ` array \| null ` | No | Its features, in timeline order (in short with \`timeline: "summary"\`); left out with \`timeline: false\`. |  |
| ` timeline_folders ` | ` array \| null ` | No | Its timeline folders, including empty folders. Left out with \`timeline: false\`. |  |


### Structure: ` bodies `

- ` anyOf 1 ` — [` DocumentBodies `](#output-json-schema-type-documentbodies)
- ` anyOf 2 ` — ` null `

### Structure: ` defects `

- ` Array item ` — [` GeometryDefect `](#output-json-schema-type-geometrydefect)

### Structure: ` hidden_origin `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` params `

- ` Array item ` — [` DocumentParam `](#output-json-schema-type-documentparam)

### Structure: ` selection `

- ` Array item ` — ` object `

### Structure: ` sketches `

- ` Array item ` — [` DocumentSketch `](#output-json-schema-type-documentsketch)

### Structure: ` timeline `

- ` Array item ` — [` TimelineRow `](#output-json-schema-type-timelinerow)

### Structure: ` timeline_folders `

- ` Array item ` — [` TimelineFolder `](#output-json-schema-type-timelinefolder)

### Referenced types

#### Output JSON Schema type BodyFailure

` object `

Why a body has no measurement.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` error ` | ` string ` | Yes |  |  |
| ` edges ` | ` integer \| null ` | No |  | format: ` "int64" ` |
| ` faces ` | ` integer \| null ` | No | The counts known of a body that could not be measured, where a reply has them (\`inspect.measure\` has none). | format: ` "int64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` vertices ` | ` integer \| null ` | No |  | format: ` "int64" ` |


#### Output JSON Schema type BodyFigures

` object `

The measurements of a body.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` area_mm2 ` | ` number ` | Yes | Its surface area (mm²). | format: ` "double" ` |
| ` bbox ` | [` BoundingBox `](#output-json-schema-type-boundingbox) | Yes |  |  |
| ` center_of_mass ` | ` array \| null ` | Yes | Its centre of mass at uniform density; \`null\` unless it is closed. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` closed ` | ` boolean ` | Yes | Whether it encloses a volume. |  |
| ` edges ` | ` integer ` | Yes |  | format: ` "int64" ` |
| ` face_types ` | ` object ` | Yes | The merged faces by kind of surface. |  |
| ` faces ` | ` integer ` | Yes | Faces, with split pieces of one analytic surface counted once. These, the edges and the vertices count the body's stored B-rep: a sheet metal body's perforation holes, which its volume, area and centre of mass leave out, are not in it and are not counted. | format: ` "int64" ` |
| ` kernel ` | [` KernelCounts `](#output-json-schema-type-kernelcounts) | Yes | The kernel's own counts, which split closed curves and surfaces. |  |
| ` measured_by ` | ` string ` | Yes | What volume, area and centre come from: \`smlib\` (exact) or \`mesh\` (a mesh body's own triangles). |  |
| ` notes ` | ` array ` of (` string `) | Yes | Anything the measurement says about itself. |  |
| ` vertices ` | ` integer ` | Yes |  | format: ` "int64" ` |
| ` volume_mm3 ` | ` number \| null ` | Yes | Its volume (mm³); \`null\` unless it is closed. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type BodyMeasurement

[` BodyFigures `](#output-json-schema-type-bodyfigures) \| [` BodyFailure `](#output-json-schema-type-bodyfailure)

One body measured: its name and the measurement or why there is none.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type BoundingBox

` object `

An axis-aligned box (mm).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` max ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` min ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type DocumentBodies

` array ` of ([` DocumentBody `](#output-json-schema-type-documentbody)) \| ` array ` of (` string `)

\`document.inspect\`'s bodies: each in full, or only their names with \`bodies: "names"\`.

- ` anyOf 1 ` — ` array ` of ([` DocumentBody `](#output-json-schema-type-documentbody))
    - ` Array item ` — [` DocumentBody `](#output-json-schema-type-documentbody)
- ` anyOf 2 ` — ` array ` of (` string `)
    - ` Array item ` — ` string `

#### Output JSON Schema type DocumentBody

` object ` \| [` BodyMeasurement `](#output-json-schema-type-bodymeasurement)

A body of the design: measured with \`measure\`, else with the feature that made it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` visible ` | ` boolean ` | Yes | Whether it is shown. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` removed_later ` | ` boolean \| null ` | No | Present, and true, when the timeline is rolled back and the body is deleted further on. |  |


#### Output JSON Schema type DocumentParam

` object `

A parameter of the design.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` comment ` | ` string ` | Yes |  |  |
| ` error ` | ` string \| null ` | Yes | Why the expression doesn't evaluate; \`null\` when it does. |  |
| ` expression ` | ` string ` | Yes | What it is defined as. |  |
| ` model ` | ` boolean ` | Yes | Whether a dimension or feature made it, not the user. |  |
| ` name ` | ` string ` | Yes |  |  |
| ` unit ` | ` string ` | Yes | \`mm\`, \`deg\` or empty (no unit). |  |
| ` value ` | ` number \| null ` | Yes | What the expression comes to; \`null\` when it doesn't evaluate. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type DocumentSketch

` object `

A sketch of the design, in short.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curves ` | ` integer ` | Yes | How many curves it has. | minimum: ` 0 `; format: ` "uint" ` |
| ` dof ` | ` integer ` | Yes | Its remaining degrees of freedom (0: fully constrained), its drawn 3D curves' included. | minimum: ` 0 `; format: ` "uint" ` |
| ` id ` | ` integer ` | Yes | Its feature id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` profiles ` | ` integer ` | Yes | How many profiles it closes. | minimum: ` 0 `; format: ` "uint" ` |
| ` status ` | [` SketchStatus `](#output-json-schema-type-sketchstatus) | Yes |  |  |
| ` visible ` | ` boolean ` | Yes | Whether it is shown. |  |
| ` wires_ok ` | ` boolean ` | Yes | Whether its 3D constraints hold (true when it has none, #10608). |  |
| ` constraints ` | ` integer \| null ` | No | With \`sketch\_counts\`: how many constraints it has. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` plane ` | ` object \| null ` | No | With \`sketch\_counts\`: where it lies. |  |
| ` points ` | ` integer \| null ` | No | With \`sketch\_counts\`: how many points it has. | minimum: ` 0 `; format: ` "uint" ` |


#### Output JSON Schema type ErrorCodeReply

` object `

A failed kernel call's stable code: equal for two failures of one kind at one place in the kernel, whatever the design, its numbers or its names, so failures are grouped by it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` call ` | ` string ` | Yes | The kernel call that failed, such as \`blend\`. |  |
| ` class ` | ` string ` | Yes | The kernel's class of the error: \`refusal\` (a fact of the geometry: change the input), \`defect\` (the kernel's fault), \`port\_failure\` (a part of the kernel not ported, or a preparation it needs), or \`unclassed\` (none of them, and every failure of kind 0). |  |
| ` kind ` | ` integer ` | Yes | The kernel's number for the kind of failure, never reused; 0 for one the kernel's operations library decided itself. | minimum: ` 0 `; maximum: ` 65535 `; format: ` "uint16" ` |
| ` operation ` | ` string ` | Yes | The kernel routine that failed (a module path), or for kind 0 the library's name of the error. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type GeometryDefect

` object `

What an import found wrong with a part's geometry: on the body made of the part, or, for a part that was not imported, on the component that would have held it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` detail ` | ` string ` | Yes | The import's note, in its own words. |  |
| ` kind ` | ` string ` | Yes | What kind of problem: \`imported\_as\_surfaces\`, \`face\_left\_out\`, \`open\_body\`, \`faces\_not\_shown\`, \`needs\_repair\`, \`repaired\`, \`not\_imported\` or \`refused\`. |  |
| ` body ` | ` string \| null ` | No | The body made of the part; absent for a part that was not imported. |  |
| ` component ` | ` integer \| null ` | No | The component (id) that holds a part that was not imported, or the nearest one above it that the import made. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type KernelCounts

` object `

A body's topology counts as the kernel has them.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` edges ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` faces ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` shells ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` vertices ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SketchStatus

` string `

Whether a sketch's constraints solved. enum: ` ["solved", "failed"] `


#### Output JSON Schema type TimelineEntry

` object `

A feature of the timeline.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` error ` | ` string \| null ` | Yes | Why it failed; \`null\` when it did not. |  |
| ` id ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` ms ` | ` number \| null ` | Yes | How long it took to evaluate (ms); \`null\` when it has no result. | format: ` "double" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` rolled_back ` | ` boolean ` | Yes | Whether the timeline marker has rolled it back. |  |
| ` suppressed ` | ` boolean ` | Yes |  |  |
| ` type ` | ` string ` | Yes | The feature's kind, such as \`Extrude\`. |  |
| ` warning ` | ` string \| null ` | Yes |  |  |
| ` error_code ` | [` ErrorCodeReply `](#output-json-schema-type-errorcodereply) \| ` null ` | No | The stable code of the kernel call it failed with; present only when it failed with one. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` note ` | ` string \| null ` | No | An informational message when a hole's start moved to the first face. |  |


#### Output JSON Schema type TimelineFolder

` object `

A folder in \`document.inspect\`'s timeline.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` features ` | ` array ` of (` integer `) | Yes | The feature ids directly in this folder. |  |
| ` id ` | ` integer ` | Yes | The folder id, as \`timeline.inspect \{group\}\` takes it. | minimum: ` 0 `; format: ` "uint64" ` |
| ` joints ` | ` array ` of (` integer `) | Yes | The joint ids directly in this folder. |  |
| ` name ` | ` string ` | Yes |  |  |
| ` parent ` | ` integer \| null ` | Yes | The parent folder id, or \`null\` at the top level. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type TimelineRow

[` TimelineEntry `](#output-json-schema-type-timelineentry) \| [` TimelineSummary `](#output-json-schema-type-timelinesummary)

A feature of \`document.inspect\`'s timeline: in full, or in short with \`timeline: "summary"\`.

- ` anyOf 1 ` — [` TimelineEntry `](#output-json-schema-type-timelineentry)
- ` anyOf 2 ` — [` TimelineSummary `](#output-json-schema-type-timelinesummary)

#### Output JSON Schema type TimelineSummary

` object `

A feature in short: what it is, and only the states it has.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` type ` | ` string ` | Yes | The feature's kind, such as \`Extrude\`. |  |
| ` error ` | ` string \| null ` | No | Why it failed; present only when it did. |  |
| ` error_code ` | [` ErrorCodeReply `](#output-json-schema-type-errorcodereply) \| ` null ` | No | The stable code of the kernel call it failed with; present only when it failed with one. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` note ` | ` string \| null ` | No | An informational message when a hole's start moved to the first face. |  |
| ` rolled_back ` | ` boolean \| null ` | No | Present, and true, only when the timeline marker has rolled it back. |  |
| ` suppressed ` | ` boolean \| null ` | No | Present, and true, only when it is suppressed. |  |
| ` warning ` | ` string \| null ` | No | Present only when it has one. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "BodyFailure": {
      "description": "Why a body has no measurement.",
      "properties": {
        "edges": {
          "format": "int64",
          "type": [
            "integer",
            "null"
          ]
        },
        "error": {
          "type": "string"
        },
        "faces": {
          "description": "The counts known of a body that could not be measured, where a reply has them\n(`inspect.measure` has none).",
          "format": "int64",
          "type": [
            "integer",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "vertices": {
          "format": "int64",
          "type": [
            "integer",
            "null"
          ]
        }
      },
      "required": [
        "error"
      ],
      "type": "object"
    },
    "BodyFigures": {
      "description": "The measurements of a body.",
      "properties": {
        "area_mm2": {
          "description": "Its surface area (mm²).",
          "format": "double",
          "type": "number"
        },
        "bbox": {
          "$ref": "#/$defs/BoundingBox"
        },
        "center_of_mass": {
          "description": "Its centre of mass at uniform density; `null` unless it is closed.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "closed": {
          "description": "Whether it encloses a volume.",
          "type": "boolean"
        },
        "edges": {
          "format": "int64",
          "type": "integer"
        },
        "face_types": {
          "additionalProperties": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "description": "The merged faces by kind of surface.",
          "type": "object"
        },
        "faces": {
          "description": "Faces, with split pieces of one analytic surface counted once. These, the edges and the\nvertices count the body's stored B-rep: a sheet metal body's perforation holes, which its\nvolume, area and centre of mass leave out, are not in it and are not counted.",
          "format": "int64",
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "kernel": {
          "$ref": "#/$defs/KernelCounts",
          "description": "The kernel's own counts, which split closed curves and surfaces."
        },
        "measured_by": {
          "description": "What volume, area and centre come from: `smlib` (exact) or `mesh` (a mesh body's own\ntriangles).",
          "type": "string"
        },
        "notes": {
          "description": "Anything the measurement says about itself.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "vertices": {
          "format": "int64",
          "type": "integer"
        },
        "volume_mm3": {
          "description": "Its volume (mm³); `null` unless it is closed.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        }
      },
      "required": [
        "closed",
        "volume_mm3",
        "area_mm2",
        "center_of_mass",
        "bbox",
        "faces",
        "edges",
        "vertices",
        "face_types",
        "kernel",
        "measured_by",
        "notes"
      ],
      "type": "object"
    },
    "BodyMeasurement": {
      "anyOf": [
        {
          "$ref": "#/$defs/BodyFigures"
        },
        {
          "$ref": "#/$defs/BodyFailure"
        }
      ],
      "description": "One body measured: its name and the measurement or why there is none.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "type": "string"
        }
      },
      "required": [
        "name"
      ],
      "type": "object"
    },
    "BoundingBox": {
      "description": "An axis-aligned box (mm).",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "max": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "min": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      },
      "required": [
        "min",
        "max"
      ],
      "type": "object"
    },
    "DocumentBodies": {
      "anyOf": [
        {
          "items": {
            "$ref": "#/$defs/DocumentBody"
          },
          "type": "array"
        },
        {
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      ],
      "description": "`document.inspect`'s bodies: each in full, or only their names with `bodies: \"names\"`."
    },
    "DocumentBody": {
      "anyOf": [
        {
          "description": "Without `measure`.",
          "properties": {
            "feature": {
              "description": "The feature that made it, by id.",
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "name": {
              "type": "string"
            }
          },
          "required": [
            "name",
            "feature"
          ],
          "type": "object"
        },
        {
          "$ref": "#/$defs/BodyMeasurement",
          "description": "With `measure`."
        }
      ],
      "description": "A body of the design: measured with `measure`, else with the feature that made it.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "removed_later": {
          "description": "Present, and true, when the timeline is rolled back and the body is deleted further on.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "visible": {
          "description": "Whether it is shown.",
          "type": "boolean"
        }
      },
      "required": [
        "visible"
      ],
      "type": "object"
    },
    "DocumentParam": {
      "description": "A parameter of the design.",
      "properties": {
        "comment": {
          "type": "string"
        },
        "error": {
          "description": "Why the expression doesn't evaluate; `null` when it does.",
          "type": [
            "string",
            "null"
          ]
        },
        "expression": {
          "description": "What it is defined as.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "model": {
          "description": "Whether a dimension or feature made it, not the user.",
          "type": "boolean"
        },
        "name": {
          "type": "string"
        },
        "unit": {
          "description": "`mm`, `deg` or empty (no unit).",
          "type": "string"
        },
        "value": {
          "description": "What the expression comes to; `null` when it doesn't evaluate.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        }
      },
      "required": [
        "name",
        "expression",
        "unit",
        "value",
        "model",
        "comment",
        "error"
      ],
      "type": "object"
    },
    "DocumentSketch": {
      "description": "A sketch of the design, in short.",
      "properties": {
        "constraints": {
          "description": "With `sketch_counts`: how many constraints it has.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "curves": {
          "description": "How many curves it has.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "dof": {
          "description": "Its remaining degrees of freedom (0: fully constrained), its drawn 3D curves' included.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "description": "Its feature id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "type": "string"
        },
        "plane": {
          "additionalProperties": true,
          "description": "With `sketch_counts`: where it lies.",
          "type": [
            "object",
            "null"
          ]
        },
        "points": {
          "description": "With `sketch_counts`: how many points it has.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "profiles": {
          "description": "How many profiles it closes.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "status": {
          "$ref": "#/$defs/SketchStatus"
        },
        "visible": {
          "description": "Whether it is shown.",
          "type": "boolean"
        },
        "wires_ok": {
          "description": "Whether its 3D constraints hold (true when it has none, #10608).",
          "type": "boolean"
        }
      },
      "required": [
        "id",
        "name",
        "dof",
        "status",
        "wires_ok",
        "curves",
        "profiles",
        "visible"
      ],
      "type": "object"
    },
    "ErrorCodeReply": {
      "description": "A failed kernel call's stable code: equal for two failures of one kind at one place in the\nkernel, whatever the design, its numbers or its names, so failures are grouped by it.",
      "properties": {
        "call": {
          "description": "The kernel call that failed, such as `blend`.",
          "type": "string"
        },
        "class": {
          "description": "The kernel's class of the error: `refusal` (a fact of the geometry: change the input),\n`defect` (the kernel's fault), `port_failure` (a part of the kernel not ported, or a\npreparation it needs), or `unclassed` (none of them, and every failure of kind 0).",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "kind": {
          "description": "The kernel's number for the kind of failure, never reused; 0 for one the kernel's\noperations library decided itself.",
          "format": "uint16",
          "maximum": 65535,
          "minimum": 0,
          "type": "integer"
        },
        "operation": {
          "description": "The kernel routine that failed (a module path), or for kind 0 the library's name of the\nerror.",
          "type": "string"
        }
      },
      "required": [
        "call",
        "kind",
        "operation",
        "class"
      ],
      "type": "object"
    },
    "GeometryDefect": {
      "description": "What an import found wrong with a part's geometry: on the body made of the part, or, for a\npart that was not imported, on the component that would have held it.",
      "properties": {
        "body": {
          "description": "The body made of the part; absent for a part that was not imported.",
          "type": [
            "string",
            "null"
          ]
        },
        "component": {
          "description": "The component (id) that holds a part that was not imported, or the nearest one above it\nthat the import made.",
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "detail": {
          "description": "The import's note, in its own words.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "kind": {
          "description": "What kind of problem: `imported_as_surfaces`, `face_left_out`, `open_body`,\n`faces_not_shown`, `needs_repair`, `repaired`, `not_imported` or `refused`.",
          "type": "string"
        }
      },
      "required": [
        "kind",
        "detail"
      ],
      "type": "object"
    },
    "KernelCounts": {
      "description": "A body's topology counts as the kernel has them.",
      "properties": {
        "edges": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "faces": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "shells": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "vertices": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "faces",
        "edges",
        "vertices",
        "shells"
      ],
      "type": "object"
    },
    "SketchStatus": {
      "description": "Whether a sketch's constraints solved.",
      "enum": [
        "solved",
        "failed"
      ],
      "type": "string"
    },
    "TimelineEntry": {
      "description": "A feature of the timeline.",
      "properties": {
        "error": {
          "description": "Why it failed; `null` when it did not.",
          "type": [
            "string",
            "null"
          ]
        },
        "error_code": {
          "anyOf": [
            {
              "$ref": "#/$defs/ErrorCodeReply"
            },
            {
              "type": "null"
            }
          ],
          "description": "The stable code of the kernel call it failed with; present only when it failed with one."
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "ms": {
          "description": "How long it took to evaluate (ms); `null` when it has no result.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "name": {
          "type": "string"
        },
        "note": {
          "description": "An informational message when a hole's start moved to the first face.",
          "type": [
            "string",
            "null"
          ]
        },
        "rolled_back": {
          "description": "Whether the timeline marker has rolled it back.",
          "type": "boolean"
        },
        "suppressed": {
          "type": "boolean"
        },
        "type": {
          "description": "The feature's kind, such as `Extrude`.",
          "type": "string"
        },
        "warning": {
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "id",
        "name",
        "type",
        "suppressed",
        "rolled_back",
        "error",
        "warning",
        "ms"
      ],
      "type": "object"
    },
    "TimelineFolder": {
      "description": "A folder in `document.inspect`'s timeline.",
      "properties": {
        "features": {
          "description": "The feature ids directly in this folder.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "description": "The folder id, as `timeline.inspect {group}` takes it.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "joints": {
          "description": "The joint ids directly in this folder.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "name": {
          "type": "string"
        },
        "parent": {
          "description": "The parent folder id, or `null` at the top level.",
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        }
      },
      "required": [
        "id",
        "name",
        "parent",
        "features",
        "joints"
      ],
      "type": "object"
    },
    "TimelineRow": {
      "anyOf": [
        {
          "$ref": "#/$defs/TimelineEntry"
        },
        {
          "$ref": "#/$defs/TimelineSummary"
        }
      ],
      "description": "A feature of `document.inspect`'s timeline: in full, or in short with `timeline: \"summary\"`."
    },
    "TimelineSummary": {
      "description": "A feature in short: what it is, and only the states it has.",
      "properties": {
        "error": {
          "description": "Why it failed; present only when it did.",
          "type": [
            "string",
            "null"
          ]
        },
        "error_code": {
          "anyOf": [
            {
              "$ref": "#/$defs/ErrorCodeReply"
            },
            {
              "type": "null"
            }
          ],
          "description": "The stable code of the kernel call it failed with; present only when it failed with one."
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "type": "string"
        },
        "note": {
          "description": "An informational message when a hole's start moved to the first face.",
          "type": [
            "string",
            "null"
          ]
        },
        "rolled_back": {
          "description": "Present, and true, only when the timeline marker has rolled it back.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "suppressed": {
          "description": "Present, and true, only when it is suppressed.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "type": {
          "description": "The feature's kind, such as `Extrude`.",
          "type": "string"
        },
        "warning": {
          "description": "Present only when it has one.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "id",
        "name",
        "type"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `document.inspect` returns.",
  "properties": {
    "active_sketch": {
      "description": "The sketch being edited, by feature id; `null` when none.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "bodies": {
      "anyOf": [
        {
          "$ref": "#/$defs/DocumentBodies"
        },
        {
          "type": "null"
        }
      ],
      "description": "Its bodies (only their names with `bodies: \"names\"`); left out with `bodies: false`."
    },
    "defects": {
      "description": "What imports found wrong with the geometry of the parts they brought in, as the Browser\nmarks it; left out when nothing is.",
      "items": {
        "$ref": "#/$defs/GeometryDefect"
      },
      "type": "array"
    },
    "dirty": {
      "description": "Whether it has changes that are not saved.",
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "hidden_origin": {
      "description": "The parts of the origin that are hidden, by name.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "marker": {
      "description": "The timeline marker: features from this index on are rolled back.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "metadata": {
      "additionalProperties": true,
      "description": "Its metadata object as saved, other tools' keys included.",
      "type": "object"
    },
    "name": {
      "description": "The design's name.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "params": {
      "description": "The design's parameters.",
      "items": {
        "$ref": "#/$defs/DocumentParam"
      },
      "type": "array"
    },
    "path": {
      "description": "The file it is saved in; `null` when it has none.",
      "type": [
        "string",
        "null"
      ]
    },
    "redo": {
      "description": "How many redo steps there are.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "revision": {
      "description": "How many times the session's design changed.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "selection": {
      "description": "What is selected, each as the selection commands take it.",
      "items": {
        "additionalProperties": true,
        "type": "object"
      },
      "type": "array"
    },
    "sketches": {
      "description": "Its sketches.",
      "items": {
        "$ref": "#/$defs/DocumentSketch"
      },
      "type": "array"
    },
    "timeline": {
      "description": "Its features, in timeline order (in short with `timeline: \"summary\"`); left out with\n`timeline: false`.",
      "items": {
        "$ref": "#/$defs/TimelineRow"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "timeline_folders": {
      "description": "Its timeline folders, including empty folders. Left out with `timeline: false`.",
      "items": {
        "$ref": "#/$defs/TimelineFolder"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "undo": {
      "description": "How many undo steps there are.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "units": {
      "description": "Its length unit.",
      "type": "string"
    }
  },
  "required": [
    "name",
    "units",
    "metadata",
    "path",
    "dirty",
    "revision",
    "active_sketch",
    "marker",
    "params",
    "sketches",
    "selection",
    "undo",
    "redo",
    "hidden_origin"
  ],
  "title": "DocumentInspectResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
measure?: bool (include body measurements); sketch_counts?: bool (each sketch also gives its plane and its number of points and constraints); timeline?: true (default) | "summary" (each feature as id, name, type, with error, warning, suppressed and rolled_back only when set) | false (left out); bodies?: true (default) | "names" (only the body names, nothing measured) | false (left out)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "document.inspect",
  "label": "Inspect Design",
  "panel": "",
  "params": "measure?: bool (include body measurements); sketch_counts?: bool (each sketch also gives its plane and its number of points and constraints); timeline?: true (default) | \"summary\" (each feature as id, name, type, with error, warning, suppressed and rolled_back only when set) | false (left out); bodies?: true (default) | \"names\" (only the body names, nothing measured) | false (left out)",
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
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/document.inspect.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/document.inspect.md) | unchanged | output: modified |
| [0.54.1](../../0.54.1/commands/document.inspect.md) | unchanged | input: modified, output: modified |
| [0.53.0](../../0.53.0/commands/document.inspect.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/document.inspect.md) | unchanged | output: modified |
| [0.50.0](../../0.50.0/commands/document.inspect.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/document.inspect.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/document.inspect.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/document.inspect.md) | unchanged | output: modified |
| [0.43.0](../../0.43.0/commands/document.inspect.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/document.inspect.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
