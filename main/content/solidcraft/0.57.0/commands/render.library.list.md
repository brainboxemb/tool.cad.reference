{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "render.library.list",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/render.library.list.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/render.library.list.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/render.library.list.json)

## Input JSON Schema

List a page of one catalog of the built-in render library: each resource's id and name, its family, its source's status, and what the app can do with it. Nothing is changed, read from a file or rendered.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` availability ` | ` string \| null ` | No | Which resources: \`all\`, \`usable\` (the app can use them now), \`specification\` (described, not usable) or \`blocked\`. Physical profiles take only \`all\`, \`usable\` or \`null\`; the other catalogs don't take \`null\`. Default: all. | default: ` null `; enum: ` ["all", "usable", "specification", "blocked", null] ` |
| ` kind ` | ` string ` | No | The catalog. Default: surfaces. | default: ` "surfaces" `; enum: ` ["capabilities", "environments", "hdr", "lighting", "materials", "native_scenes", "physical_profiles", "quality", "rigs", "scenes", "selene_appearances", "selene_shots", "surface_manifest", "surfaces"] ` |
| ` limit ` | ` integer ` | No | The most resources on the page: 1 to 128. Default: 48. | default: ` 48 `; minimum: ` 1 `; maximum: ` 128 `; format: ` "uint" ` |
| ` offset ` | ` integer ` | No | How many matching resources to skip: at most 4096. Default: 0. | default: ` 0 `; minimum: ` 0 `; maximum: ` 4096 `; format: ` "uint" ` |
| ` query ` | ` string ` | No | Text to look for, ignoring case: in a resource's id, name, family, description, domains, process, intended use and tags, or a physical profile's id, designation, family and material form. At most 256 bytes, without control characters. Default: every resource. | default: ` "" ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "anyOf": [
    {
      "properties": {
        "availability": {
          "enum": [
            "all",
            "usable",
            null
          ]
        },
        "kind": {
          "enum": [
            "physical_profiles"
          ]
        }
      },
      "required": [
        "kind"
      ]
    },
    {
      "properties": {
        "availability": {
          "enum": [
            "all",
            "usable",
            "specification",
            "blocked"
          ]
        },
        "kind": {
          "enum": [
            "capabilities",
            "environments",
            "hdr",
            "lighting",
            "materials",
            "native_scenes",
            "quality",
            "rigs",
            "scenes",
            "selene_appearances",
            "selene_shots",
            "surface_manifest",
            "surfaces"
          ]
        }
      }
    }
  ],
  "description": "List a page of one catalog of the built-in render library: each resource's id and name, its\nfamily, its source's status, and what the app can do with it. Nothing is changed, read from a\nfile or rendered.",
  "properties": {
    "availability": {
      "default": null,
      "description": "Which resources: `all`, `usable` (the app can use them now), `specification` (described,\nnot usable) or `blocked`. Physical profiles take only `all`, `usable` or `null`; the other\ncatalogs don't take `null`. Default: all.",
      "enum": [
        "all",
        "usable",
        "specification",
        "blocked",
        null
      ],
      "type": [
        "string",
        "null"
      ]
    },
    "kind": {
      "default": "surfaces",
      "description": "The catalog. Default: surfaces.",
      "enum": [
        "capabilities",
        "environments",
        "hdr",
        "lighting",
        "materials",
        "native_scenes",
        "physical_profiles",
        "quality",
        "rigs",
        "scenes",
        "selene_appearances",
        "selene_shots",
        "surface_manifest",
        "surfaces"
      ],
      "type": "string"
    },
    "limit": {
      "default": 48,
      "description": "The most resources on the page: 1 to 128. Default: 48.",
      "format": "uint",
      "maximum": 128,
      "minimum": 1,
      "type": "integer"
    },
    "offset": {
      "default": 0,
      "description": "How many matching resources to skip: at most 4096. Default: 0.",
      "format": "uint",
      "maximum": 4096,
      "minimum": 0,
      "type": "integer"
    },
    "query": {
      "default": "",
      "description": "Text to look for, ignoring case: in a resource's id, name, family, description, domains,\nprocess, intended use and tags, or a physical profile's id, designation, family and\nmaterial form. At most 256 bytes, without control characters. Default: every resource.",
      "type": "string"
    }
  },
  "title": "LibraryListParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`render.library.list\` returns: a page of one catalog.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` items ` | ` array ` of ([` LibraryItem `](#output-json-schema-type-libraryitem)) | Yes | The page's resources. A physical profile's has its own fields. |  |
| ` kind ` | ` string ` | Yes | The catalog listed. |  |
| ` next_offset ` | ` integer \| null ` | Yes | The \`offset\` of the next page; \`null\` on the last page. | minimum: ` 0 `; format: ` "uint" ` |
| ` offset ` | ` integer ` | Yes | How many matching resources come before this page. | minimum: ` 0 `; format: ` "uint" ` |
| ` total ` | ` integer ` | Yes | How many resources match, on all pages together. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` items `

- ` Array item ` — [` LibraryItem `](#output-json-schema-type-libraryitem)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type LibraryItem

[` ResourceSummary `](#output-json-schema-type-resourcesummary) \| [` ProfileSummary `](#output-json-schema-type-profilesummary)

A resource on a page: of a catalog, or a physical profile.

- ` anyOf 1 ` — [` ResourceSummary `](#output-json-schema-type-resourcesummary)
- ` anyOf 2 ` — [` ProfileSummary `](#output-json-schema-type-profilesummary)

#### Output JSON Schema type ProfileSummary

` object `

A physical profile, as a page lists it: a reference material's measured properties to choose from. It is never assigned to a body by itself.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` family ` | ` string ` | Yes |  |  |
| ` id ` | ` string ` | Yes |  |  |
| ` name ` | ` string ` | Yes | Its designation. |  |
| ` projection ` | ` object ` | Yes | What the app can do with the resource: its \`status\`, and the forms it can take or why it can't. |  |
| ` property_count ` | ` integer ` | Yes | How many properties it gives. | minimum: ` 0 `; format: ` "uint" ` |
| ` source_status ` | ` string ` | Yes | Always \`reference\_selection\_required\`: someone has to choose it. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ResourceSummary

` object `

A resource of a catalog, as a page lists it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` domains ` | ` array \| null ` | Yes | The kinds of product it suits; \`null\` when its catalog gives none. |  |
| ` family ` | ` string \| null ` | Yes | Its family; \`null\` when its catalog gives none. |  |
| ` id ` | ` string ` | Yes |  |  |
| ` name ` | ` string ` | Yes |  |  |
| ` projection ` | ` object ` | Yes | What the app can do with the resource: its \`status\`, and the forms it can take or why it can't. |  |
| ` source_status ` | ` string \| null ` | Yes | The status its source gives it; \`null\` when the source gives none. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "LibraryItem": {
      "anyOf": [
        {
          "$ref": "#/$defs/ResourceSummary"
        },
        {
          "$ref": "#/$defs/ProfileSummary"
        }
      ],
      "description": "A resource on a page: of a catalog, or a physical profile."
    },
    "ProfileSummary": {
      "description": "A physical profile, as a page lists it: a reference material's measured properties to choose\nfrom. It is never assigned to a body by itself.",
      "properties": {
        "family": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "type": "string"
        },
        "name": {
          "description": "Its designation.",
          "type": "string"
        },
        "projection": {
          "description": "What the app can do with the resource: its `status`, and the forms it can take or why it can't.",
          "properties": {
            "omitted": {
              "description": "What the app leaves out of it.",
              "items": {
                "type": "string"
              },
              "type": "array"
            },
            "reason": {
              "description": "Why it is blocked or only a specification.",
              "type": "string"
            },
            "status": {
              "description": "`implemented_pending_batch_validation`: the app can use it. `native_composition`: a studio scene the app builds. `blocked`: not in this build, or not usable as authored. `specification_only`: described, not usable. `reference_only`: a physical profile, read but never assigned.",
              "enum": [
                "implemented_pending_batch_validation",
                "native_composition",
                "blocked",
                "specification_only",
                "reference_only"
              ],
              "type": "string"
            },
            "variants": {
              "description": "The forms it can be used in.",
              "items": {
                "type": "string"
              },
              "type": "array"
            }
          },
          "required": [
            "status"
          ],
          "type": "object"
        },
        "property_count": {
          "description": "How many properties it gives.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "source_status": {
          "description": "Always `reference_selection_required`: someone has to choose it.",
          "type": "string"
        }
      },
      "required": [
        "id",
        "name",
        "family",
        "source_status",
        "projection",
        "property_count"
      ],
      "type": "object"
    },
    "ResourceSummary": {
      "description": "A resource of a catalog, as a page lists it.",
      "properties": {
        "domains": {
          "description": "The kinds of product it suits; `null` when its catalog gives none.",
          "items": {
            "type": "string"
          },
          "type": [
            "array",
            "null"
          ]
        },
        "family": {
          "description": "Its family; `null` when its catalog gives none.",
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
          "type": "string"
        },
        "name": {
          "type": "string"
        },
        "projection": {
          "description": "What the app can do with the resource: its `status`, and the forms it can take or why it can't.",
          "properties": {
            "omitted": {
              "description": "What the app leaves out of it.",
              "items": {
                "type": "string"
              },
              "type": "array"
            },
            "reason": {
              "description": "Why it is blocked or only a specification.",
              "type": "string"
            },
            "status": {
              "description": "`implemented_pending_batch_validation`: the app can use it. `native_composition`: a studio scene the app builds. `blocked`: not in this build, or not usable as authored. `specification_only`: described, not usable. `reference_only`: a physical profile, read but never assigned.",
              "enum": [
                "implemented_pending_batch_validation",
                "native_composition",
                "blocked",
                "specification_only",
                "reference_only"
              ],
              "type": "string"
            },
            "variants": {
              "description": "The forms it can be used in.",
              "items": {
                "type": "string"
              },
              "type": "array"
            }
          },
          "required": [
            "status"
          ],
          "type": "object"
        },
        "source_status": {
          "description": "The status its source gives it; `null` when the source gives none.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "id",
        "name",
        "domains",
        "family",
        "source_status",
        "projection"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `render.library.list` returns: a page of one catalog.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "items": {
      "description": "The page's resources. A physical profile's has its own fields.",
      "items": {
        "$ref": "#/$defs/LibraryItem"
      },
      "type": "array"
    },
    "kind": {
      "description": "The catalog listed.",
      "type": "string"
    },
    "next_offset": {
      "description": "The `offset` of the next page; `null` on the last page.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "offset": {
      "description": "How many matching resources come before this page.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "total": {
      "description": "How many resources match, on all pages together.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "kind",
    "total",
    "offset",
    "next_offset",
    "items"
  ],
  "title": "LibraryPage",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
kind?: surfaces, selene_appearances, hdr, rigs, scenes, materials, lighting, environments, quality, native_scenes, selene_shots or capabilities; query?: bounded search; availability?: all/usable/specification/blocked; offset?:0; limit?:48 (1..128). Returns source status and explicit implemented projections separately. No device, file IO or design change.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "render.library.list",
  "label": "Browse Render Library",
  "panel": "",
  "params": "kind?: surfaces, selene_appearances, hdr, rigs, scenes, materials, lighting, environments, quality, native_scenes, selene_shots or capabilities; query?: bounded search; availability?: all/usable/specification/blocked; offset?:0; limit?:48 (1..128). Returns source status and explicit implemented projections separately. No device, file IO or design change.",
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
| [0.61.0](../../0.61.0/commands/render.library.list.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/render.library.list.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/render.library.list.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/render.library.list.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/render.library.list.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/render.library.list.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/render.library.list.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/render.library.list.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/render.library.list.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/render.library.list.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/render.library.list.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
