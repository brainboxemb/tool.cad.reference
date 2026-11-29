{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "assembly.bom — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-assembly.bom.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/assembly.bom.md)

[Current command](../commands/assembly.bom.md)

## Input: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |
| ` /properties/levels/description ` | `` "`flat` (the default): every part at any depth, counted through its subassemblies; `top`:\nthe component's direct children, subassemblies as one row each." `` | `` "`flat` (the default): every part at any depth, counted through its subassemblies; `top`:\nthe component's direct children, subassemblies as one row each; `all`: as top, each\nsubassembly's own rows listed after it, to any depth." `` |
| ` /properties/levels/enum ` | ` ["flat", "top", null] ` | ` ["flat", "top", "all", null] ` |
| ` /properties/mass ` | **Not present** | `` {"default": null, "description": "Measure each part: `mass_g` on its row, and `total_mass_g` (default false).", "type": ["boolean", "null"]} `` |
| ` /properties/show_purchased_contents ` | **Not present** | ` {"default": null, "description": "In all levels, a purchased part's contents listed under it too (default false).", "type": ["boolean", "null"]} ` |
| ` /properties/show_suppressed_parts ` | **Not present** | ` {"default": null, "description": "A part a configuration switches off (no bodies, a suppressed feature of its own) listed as\nplaced (default false: it counts nowhere).", "type": ["boolean", "null"]} ` |

#### Value pair 1: ` /description `

**0.43.0**

```json
"The bill of materials below a component: its parts, counted through subassemblies, by part\nnumber. Each component's bom type counts: a phantom has no row (what it holds counts where it\nis placed), a reference counts nowhere, and a purchased or inseparable component is one row."
```

**0.45.0**

```json
"The bill of materials below a component: its parts, counted through subassemblies, by part\nnumber. Each placement counts as its occurrence's bom type, else its component's: a phantom has\nno row (what it holds counts where it is placed), a reference counts nowhere, and a purchased or\ninseparable component is one row."
```

## Output: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /$defs/BomChild ` | See value pair 1 | See value pair 1 |
| ` /$defs/BomRow/properties/bom_type/description ` | `` "`normal`, `purchased` or `inseparable`." `` | `` "`normal`, `phantom`, `purchased` or `inseparable`." `` |
| ` /$defs/BomRow/properties/children/description ` | `` "With `group_children`: the parts placed inside it." `` | ` "The parts placed inside it, listed under it." ` |
| ` /$defs/BomRow/properties/children/items/$ref ` | ` "#/$defs/BomChild" ` | ` "#/$defs/BomRow" ` |
| ` /$defs/BomRow/properties/components/description ` | ` "The components' ids." ` | ` "At the top level: the components' ids." ` |
| ` /$defs/BomRow/properties/components/type ` | ` "array" ` | ` ["array", "null"] ` |
| ` /$defs/BomRow/properties/duplicate ` | **Not present** | ` {"description": "Another row at its level has its number.", "type": ["boolean", "null"]} ` |
| ` /$defs/BomRow/properties/each ` | **Not present** | ` {"description": "Under another row: how many are in one of that row's component.", "format": "uint64", "minimum": 0, "type": ["integer", "null"]} ` |
| ` /$defs/BomRow/properties/item/description ` | ` "Its number, from 1." ` | `` "Its number: from 1 at the top level, and as text such as `2.1` under another row." `` |
| ` /$defs/BomRow/properties/item/format ` | ` "uint" ` | **Not present** |
| ` /$defs/BomRow/properties/item/minimum ` | ` 0 ` | **Not present** |
| ` /$defs/BomRow/properties/item/type ` | ` "integer" ` | ` ["integer", "string"] ` |
| ` /$defs/BomRow/properties/locked ` | **Not present** | ` {"description": "A renumber keeps its number.", "type": ["boolean", "null"]} ` |
| ` /$defs/BomRow/properties/mass_g ` | **Not present** | `` {"description": "With `mass`: what one of the row's parts weighs, in grams; null when unknown.", "format": "double", "type": ["number", "null"]} `` |
| ` /$defs/BomRow/properties/material ` | **Not present** | `` {"description": "The physical materials of the definitions' own bodies, `; ` between them.", "type": "string"} `` |
| ` /$defs/BomRow/properties/properties/description ` | ` "Their free properties, by name." ` | ` "At the top level: their free properties, by name." ` |
| ` /$defs/BomRow/properties/properties/type ` | ` "object" ` | ` ["object", "null"] ` |
| ` /$defs/BomRow/properties/provisional ` | **Not present** | ` {"description": "In a numbered view, its number isn't saved yet.", "type": ["boolean", "null"]} ` |
| ` /$defs/BomRow/properties/quantity ` | **Not present** | `` {"description": "When its definitions have a `bom_quantity`: what its placements add up to; null with\n`quantity_unknown`.", "format": "double", "type": ["number", "null"]} `` |
| ` /$defs/BomRow/properties/quantity_unit ` | **Not present** | `` {"description": "`pieces` or `mm`.", "type": ["string", "null"]} `` |
| ` /$defs/BomRow/properties/quantity_unknown ` | **Not present** | `` {"description": "`mixed` (pieces and a length) or `invalid` (a quantity that no longer evaluates).", "type": ["string", "null"]} `` |
| ` /$defs/BomRow/properties/static ` | **Not present** | ` {"description": "The values typed in for the component, shown in place of the worked-out ones.", "items": {"type": "string"}, "type": ["array", "null"]} ` |
| ` /$defs/BomRow/required ` | ` ["item", "part_number", "description", "revision", "bom_type", "count", "definition", "components", "properties"] ` | ` ["item", "part_number", "description", "revision", "bom_type", "count", "definition", "material"] ` |
| ` /properties/levels/description ` | `` "`flat` or `top`." `` | `` "`flat`, `top` or `all`." `` |
| ` /properties/mass ` | **Not present** | ` {"type": "boolean"} ` |
| ` /properties/numbered ` | **Not present** | ` {"description": "Whether the view's item numbers are saved.", "type": "boolean"} ` |
| ` /properties/rows/description ` | ` "The rows, by part number; rows without one after them, by name." ` | ` "The rows, by part number; rows without one after them, by name. In a numbered view each\nlevel goes by item number; in all levels each row is followed by the rows under it." ` |
| ` /properties/show_purchased_contents ` | **Not present** | ` {"type": "boolean"} ` |
| ` /properties/show_suppressed_parts ` | **Not present** | ` {"type": "boolean"} ` |
| ` /properties/total_mass_g ` | **Not present** | `` {"description": "With `mass`: what the assembly weighs, in grams; null when unknown.", "format": "double", "type": ["number", "null"]} `` |
| ` /required ` | ` ["component", "levels", "group_by", "group_children", "rows", "total_occurrences"] ` | ` ["component", "levels", "group_by", "group_children", "show_purchased_contents", "show_suppressed_parts", "mass", "rows", "total_occurrences", "numbered"] ` |

#### Value pair 1: ` /$defs/BomChild `

**0.43.0**

```json
{
  "description": "A part placed inside a row's component, with `group_children`.",
  "properties": {
    "bom_type": {
      "type": "string"
    },
    "count": {
      "description": "How many in all.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "definition": {
      "type": "string"
    },
    "description": {
      "type": "string"
    },
    "each": {
      "description": "How many are in one of the row's component.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "item": {
      "description": "Its number under its row, such as `2.1`.",
      "type": "string"
    },
    "part_number": {
      "type": "string"
    },
    "revision": {
      "type": "string"
    }
  },
  "required": [
    "item",
    "part_number",
    "description",
    "revision",
    "bom_type",
    "each",
    "count",
    "definition"
  ],
  "type": "object"
}
```

**0.45.0**

Not present.

Native metadata comparison only; runtime compatibility is not verified.
