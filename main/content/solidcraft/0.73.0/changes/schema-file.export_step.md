{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "file.export_step — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-file.export_step.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/file.export_step.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/StepEditionParam ` | **Not present** | ` {"description": "1 (ISO 10303-242:2014, the default), 3 (2022) or 4 (2025)", "enum": [1, 3, 4], "type": "integer"} ` |
| ` /$defs/StepStructureParam ` | See value pair 2 | See value pair 2 |
| ` /description ` | `` "Export bodies as a STEP file. With no `bodies`, a design with components exports as a STEP\nassembly, otherwise its bodies as placed. The file is STEP whatever the path's extension." `` | `` "Export bodies as a STEP file. By default a design with components and no `bodies` selection\nexports as an assembly, otherwise as one product. The file is STEP whatever the path's extension." `` |
| ` /properties/ap242_edition ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/StepEditionParam"}, {"type": "null"}], "description": "The edition of AP242 the file declares, for a receiver that asks for a later one. The model\nand PMI records are the same in each. Default: 1."} ` |
| ` /properties/instance_suffix ` | See value pair 5 | See value pair 5 |
| ` /properties/named_selections ` | **Not present** | ` {"default": null, "description": "Use the names of saved face-only selections as STEP face names in a flat export.\nDefault: false. A face cannot have two different names.", "type": ["boolean", "null"]} ` |
| ` /properties/persistent_face_names ` | **Not present** | `` {"default": null, "description": "Name every exported face that `face_names` leaves out by its persistent name, the one\n`model.faces` lists. Default: false.", "type": ["boolean", "null"]} `` |
| ` /properties/structure ` | See value pair 8 | See value pair 8 |
| ` /properties/visible_only ` | **Not present** | `` {"default": null, "description": "True writes only the bodies the view shows, leaving hidden bodies out. Refused with a\nnon-empty `bodies`, and when no body is visible. Default: false, every body.", "type": ["boolean", "null"]} `` |

#### Value pair 2: ` /$defs/StepStructureParam `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "How to group the bodies of a STEP export.",
  "oneOf": [
    {
      "const": "component",
      "description": "Use the sole, untransformed top-level occurrence as the root, keeping its assembly tree.",
      "type": "string"
    },
    {
      "const": "products",
      "description": "One product per placed body under a single assembly.",
      "type": "string"
    }
  ]
}
```

#### Value pair 5: ` /properties/instance_suffix `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "default": null,
  "description": "Keep the `:1`, `:2`, ... occurrence index suffix on exported STEP assembly occurrence names.\n`false` strips the trailing `:n` suffix to preserve clean base names (#31153). Default: true.",
  "type": [
    "boolean",
    "null"
  ]
}
```

#### Value pair 8: ` /properties/structure `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/StepStructureParam"
    },
    {
      "type": "null"
    }
  ],
  "description": "`products` writes each placed body as a separate product named after it under one assembly.\n`component` exports the only top-level occurrence as the root. It must have no rotation\nor translation, the design must have no root bodies, no bodies may be selected, and with\n`visible_only` no body may be hidden. Face names, named selections and PMI need a flat\nexport, so omit them with either choice.\n`instance_suffix: false` is refused with `products`."
}
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/PmiWritten/properties/not_written/description ` | ` "Each datum, frame or dimension not written, with why." ` | ` "Each datum, frame or dimension not written, with why, and one line with how many notes\nwere left out (notes are not written to STEP)." ` |
| ` /properties/ap242_edition ` | **Not present** | `` {"description": "STEP with `ap242_edition`: the edition the file declares.", "format": "uint8", "maximum": 255, "minimum": 0, "type": ["integer", "null"]} `` |
| ` /properties/modelled_threads ` | See value pair 3 | See value pair 3 |

#### Value pair 3: ` /properties/modelled_threads `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "`file.export` with `model_threads`: how many thread features were modelled in the copy the\nfile is written from, those on bodies `bodies` leaves out included (a thread does not always\nrecord its body).",
  "format": "uint",
  "minimum": 0,
  "type": [
    "integer",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
