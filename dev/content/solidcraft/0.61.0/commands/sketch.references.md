{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "sketch.references",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/sketch.references.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/sketch.references.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/sketch.references.json)

## Input JSON Schema

List a sketch's references (projected, intersected and included geometry) with their source, the placement they read and their status. Read-only.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` sketch ` | [` SketchKey `](#input-json-schema-type-sketchkey) \| ` null ` | No | The sketch. Default: the sketch being edited, else every sketch with references. |  |


### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchKey `](#input-json-schema-type-sketchkey)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type SketchKey

` number \| string `

A sketch's feature id (a number) or its name.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "SketchKey": {
      "description": "A sketch's feature id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "List a sketch's references (projected, intersected and included geometry) with their\nsource, the placement they read and their status. Read-only.",
  "properties": {
    "sketch": {
      "anyOf": [
        {
          "$ref": "#/$defs/SketchKey"
        },
        {
          "type": "null"
        }
      ],
      "description": "The sketch. Default: the sketch being edited, else every sketch with references."
    }
  },
  "title": "ReferencesParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.references\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` references ` | ` array ` of ([` ReferenceEntry `](#output-json-schema-type-referenceentry)) | Yes |  |  |
| ` created ` | ` object ` | No | What the command added to its sketch: the ids the sketch has now and did not before. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` created `

- ` constraints ` — ` array ` of (` string `) (required in this object): Constraint ids, dimensions not among them.
    - ` Array item ` — ` string `
- ` curves ` — ` array ` of (` string `) (required in this object): Curve ids.
    - ` Array item ` — ` string `
- ` dimensions ` — ` array ` of (` string `) (required in this object): Dimension ids.
    - ` Array item ` — ` string `
- ` points ` — ` array ` of (` string `) (required in this object): Point ids.
    - ` Array item ` — ` string `
- ` wires ` — ` array ` of (` string `): The ids of 3D curves, when the command made any.
    - ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` references `

- ` Array item ` — [` ReferenceEntry `](#output-json-schema-type-referenceentry)

### Referenced types

#### Output JSON Schema type PlacementInfo

` object `

An occurrence placement path and its name ("A:2/B:1").

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes | The occurrences' names, joined by \`/\` ("the design" for the root). |  |
| ` path ` | ` array ` of (` integer `) | Yes | The occurrence ids, from the top of the design down. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ReferenceEntry

` object `

One reference of a sketch.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` author ` | [` PlacementInfo `](#output-json-schema-type-placementinfo) \| ` null ` | Yes | The placement of the sketch's component it was made in, for a reference to another component. |  |
| ` bodies ` | ` array ` of (` string `) | Yes | The bodies the source is on. |  |
| ` construction ` | ` boolean ` | Yes | All its curves are construction geometry. |  |
| ` curves ` | ` array ` of (` string `) | Yes | Its curves' ids. |  |
| ` frozen ` | ` boolean ` | Yes |  |  |
| ` hidden ` | ` boolean ` | Yes |  |  |
| ` kind ` | ` string ` | Yes | How the geometry was brought in: \`project\`, \`include\` or \`intersect\`. |  |
| ` link ` | ` string ` | Yes | The link's id. |  |
| ` lost ` | ` boolean ` | Yes | The reference was not found on the last recompute (it keeps its last geometry). |  |
| ` missing_edges ` | ` array ` of (` string `) | Yes | The source edges (persistent names) the link's curves were projected from that the source no longer has. Only a projected face's recorded edges, a lost edge's name, or, for a frozen projection whose source is gone, the name of that face, edge or vertex. |  |
| ` occurrence ` | [` PlacementInfo `](#output-json-schema-type-placementinfo) \| ` null ` | Yes | The exact occurrence placement it reads, for a reference to another component. |  |
| ` omitted ` | ` array ` of (` string `) | Yes | The source edges of deleted members, which stay out of it, by persistent name. |  |
| ` points ` | ` array ` of (` string `) | Yes | Its points' ids. |  |
| ` sketch ` | ` integer ` | Yes | The sketch's feature id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` sketch_name ` | ` string ` | Yes |  |  |
| ` source ` | ` string ` | Yes | The source, in words. |  |
| ` stale ` | ` boolean ` | Yes | What it stores is not what its source gives now: the model is ahead of the saved sketch (\`status\` \`stale\`), or a frozen projection's source has moved on or lost an edge. \`status\` says \`frozen\` first for a frozen one; this tells whether it needs reprojecting. |  |
| ` stale_curves ` | ` array ` of (` string `) | Yes | The ids of the link's curves whose source edge is missing, or that differ from what the source gives now (or that it no longer gives). \`sketch.update\_references\` with \`reproject\` brings them up to date. |  |
| ` status ` | ` string ` | Yes | \`current\`; \`stale\` (shown where the source is now, stored where it was); \`pending\` (a placement it reads has an uncaptured move); \`frozen\`; or \`lost\` (it keeps its last geometry). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` reason ` | ` string \| null ` | No | Why it is lost or stale. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "PlacementInfo": {
      "description": "An occurrence placement path and its name (\"A:2/B:1\").",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "description": "The occurrences' names, joined by `/` (\"the design\" for the root).",
          "type": "string"
        },
        "path": {
          "description": "The occurrence ids, from the top of the design down.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        }
      },
      "required": [
        "path",
        "name"
      ],
      "type": "object"
    },
    "ReferenceEntry": {
      "description": "One reference of a sketch.",
      "properties": {
        "author": {
          "anyOf": [
            {
              "$ref": "#/$defs/PlacementInfo"
            },
            {
              "type": "null"
            }
          ],
          "description": "The placement of the sketch's component it was made in, for a reference to another\ncomponent."
        },
        "bodies": {
          "description": "The bodies the source is on.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "construction": {
          "description": "All its curves are construction geometry.",
          "type": "boolean"
        },
        "curves": {
          "description": "Its curves' ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "frozen": {
          "type": "boolean"
        },
        "hidden": {
          "type": "boolean"
        },
        "kind": {
          "description": "How the geometry was brought in: `project`, `include` or `intersect`.",
          "type": "string"
        },
        "link": {
          "description": "The link's id.",
          "type": "string"
        },
        "lost": {
          "description": "The reference was not found on the last recompute (it keeps its last geometry).",
          "type": "boolean"
        },
        "missing_edges": {
          "description": "The source edges (persistent names) the link's curves were projected from that the source\nno longer has. Only a projected face's recorded edges, a lost edge's name, or, for a frozen\nprojection whose source is gone, the name of that face, edge or vertex.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "occurrence": {
          "anyOf": [
            {
              "$ref": "#/$defs/PlacementInfo"
            },
            {
              "type": "null"
            }
          ],
          "description": "The exact occurrence placement it reads, for a reference to another component."
        },
        "omitted": {
          "description": "The source edges of deleted members, which stay out of it, by persistent name.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "points": {
          "description": "Its points' ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "reason": {
          "description": "Why it is lost or stale.",
          "type": [
            "string",
            "null"
          ]
        },
        "sketch": {
          "description": "The sketch's feature id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "sketch_name": {
          "type": "string"
        },
        "source": {
          "description": "The source, in words.",
          "type": "string"
        },
        "stale": {
          "description": "What it stores is not what its source gives now: the model is ahead of the saved\nsketch (`status` `stale`), or a frozen projection's source has moved on or lost an edge.\n`status` says `frozen` first for a frozen one; this tells whether it needs reprojecting.",
          "type": "boolean"
        },
        "stale_curves": {
          "description": "The ids of the link's curves whose source edge is missing, or that differ from what the\nsource gives now (or that it no longer gives). `sketch.update_references` with\n`reproject` brings them up to date.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "status": {
          "description": "`current`; `stale` (shown where the source is now, stored where it was); `pending` (a\nplacement it reads has an uncaptured move); `frozen`; or `lost` (it keeps its last\ngeometry).",
          "type": "string"
        }
      },
      "required": [
        "sketch",
        "sketch_name",
        "link",
        "kind",
        "source",
        "bodies",
        "occurrence",
        "author",
        "status",
        "hidden",
        "frozen",
        "construction",
        "omitted",
        "curves",
        "points",
        "stale",
        "lost",
        "missing_edges",
        "stale_curves"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.references` returns.",
  "properties": {
    "created": {
      "description": "What the command added to its sketch: the ids the sketch has now and did not before.",
      "properties": {
        "constraints": {
          "description": "Constraint ids, dimensions not among them.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "curves": {
          "description": "Curve ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "dimensions": {
          "description": "Dimension ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "points": {
          "description": "Point ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "wires": {
          "description": "The ids of 3D curves, when the command made any.",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "points",
        "curves",
        "constraints",
        "dimensions"
      ],
      "type": "object"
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
    },
    "references": {
      "items": {
        "$ref": "#/$defs/ReferenceEntry"
      },
      "type": "array"
    }
  },
  "required": [
    "references"
  ],
  "title": "ReferencesResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
sketch?: id|name (default: the active sketch, else every sketch with links). Each link: its source, the occurrence placement it reads (path and name) and the placement of the sketch's component it was made in, its curves and points, hidden, frozen and status: current; stale (shown where the source is now, but stored where it was: editing the sketch or Update References stores it); pending (a placement it reads has an uncaptured move, which it follows once captured); frozen; lost (with the reason; it keeps its last geometry). Also: stale (what it stores differs from what its source gives now, a frozen projection too); lost; missing_edges (the source edges, by persistent name, its curves were projected from that are gone); stale_curves (its curves whose edge is gone or whose geometry differs from the source now: Update References with reproject brings them up to date)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "sketch.references",
  "label": "Sketch References",
  "panel": "",
  "params": "sketch?: id|name (default: the active sketch, else every sketch with links). Each link: its source, the occurrence placement it reads (path and name) and the placement of the sketch's component it was made in, its curves and points, hidden, frozen and status: current; stale (shown where the source is now, but stored where it was: editing the sketch or Update References stores it); pending (a placement it reads has an uncaptured move, which it follows once captured); frozen; lost (with the reason; it keeps its last geometry). Also: stale (what it stores differs from what its source gives now, a frozen projection too); lost; missing_edges (the source edges, by persistent name, its curves were projected from that are gone); stale_curves (its curves whose edge is gone or whose geometry differs from the source now: Update References with reproject brings them up to date)",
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
| 0.61.0 (current) | unchanged | output: modified |
| [0.57.0](../../0.57.0/commands/sketch.references.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/sketch.references.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/sketch.references.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/sketch.references.md) | metadata changed | output: modified |
| [0.52.0](../../0.52.0/commands/sketch.references.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/sketch.references.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
