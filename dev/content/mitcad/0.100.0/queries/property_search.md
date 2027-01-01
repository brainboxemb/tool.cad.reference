{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "property_search",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/property_search.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/property_search.json)

Properties

## Upstream example (not replay-verified)

```json
{
  "query": "property_search",
  "text": "Mass > 10 kg"
}
```

## Native reference text

Properties

| Query | Fields | Result |
|---|---|---|
| `property_search` | `text`: `Key` or `Set/Key`, with a comparison `=`, `!=`, `<`, `<=`, `>`, `>=` (numbers and dates in order, quantities in units: `Mass > 10 kg`) or `~` (contains), or without one (the key is there) | `matches`: every component, occurrence (with its inherited values) and body at the marker with a matching property, in that order: `level`, `owner`, `name`, `component`, `set`, `key`, `text`, `inherited`. Computed values only when the search names one; a value that refers to other values is compared as it is filled in |

### Properties > Values that refer to other values

- **Stored as written** (`set_property`'s `value`), filled in wherever it
  is read: the `property_sets` answer's `text` (its `written` the value as
  stored), `property_search` (compared as filled in), the `parts_list`
  query's property columns (and so the Build tab's Bill of Materials with
  its CSV and PDF), a drawing's parts list columns and its `part_number`
  and `description` cells, title block fields (`{Weight}`), and a parts
  list row's `part_number` when the Part number refers.

- **A number written as one parameter**. A value of a
  number or quantity type (`number`, `length`, `area`, `volume`,
  `angle`, and own types based on them) may be exactly one parameter
  reference, `{param:Name}` and nothing else: stored as written (the
  file's value is the text; `PropertyValue::conform_stored`), it reads
  as the parameter's value would as a number typed in: with the
  property's own decimals (else the design's for an area or volume), in
  its type's unit, grouped while the Thousands separator is on
  (`{param:total_length1}` of 12345.6789 mm in a `length` with 3
  decimals: `12,345.679 mm`), wherever the property is shown, through
  `{Key}` on a drawing too; `property_search` compares the parameter's
  value. The parameter's unit must fit the type: a length for a
  `length`, an area for an `area`, a volume for a `volume`, an angle
  for an `angle`, a unitless number for a `number` (its label stays the
  property's); `set_property` refuses another in words (`the parameter
  is a length, not an area`, `the parameter is a text, not a length`),
  and a `mass` takes none (no parameter has a mass unit). A parameter
  the design lacks is accepted and shows as written with `missing` and
  the warning below; one whose unit changed since shows as written with
  a `warning` (`The parameter it refers to is a length, not an area;
  shown as written`). An own type with listed values checks the
  parameter's value when it is set. A component linked from the design
  takes the parameter's value as its number. A whole number, a yes/no
  and a date take no reference.

### Properties > Property value formats

**Where.** The own decimals and the separator apply wherever a stored or
computed property value is filled in: the `property_sets` query's `text`
(Property Sets; a mass, area or volume there takes the design's decimals
too), `{Key}` references in other values, `property_search`'s `text`,
the `parts_list` query's `properties` (the Build tab's bill of materials,
its CSV and PDF), a drawing's parts list columns, title block fields and
the title block's mass; the separator also the parameters in drawings'
notes and texts. One function writes them all:
`DocState::value_text` in `core/model/src/document/physical_decimals.rs`,
so the design's decimals of physical quantities reach the same places.

## Bills of Materials

All bodies of one kind give the component that kind; bodies of different
kinds give `Mixed`. A component without bodies of its own (a subassembly)
is an `Assembly`; a library or BUILD part without them keeps its own kind.
`Convert to Sheet Metal` makes an imported body sheet metal, so it is then
a `Sheet part`. Kind is usable wherever properties are: a `parts_list`
query's `properties` column (`Kind`), a drawing parts list's column
(`Kind`, sortable as any column), `property_search` (`Kind = Sheet part`).
The `parts_list` query gives each row its `kind` (a row of one body of a
component of several says that body's kind) and takes `kind`: kinds
(`["Sheet part", "Imported"]`, any case; `Sheet metal` reads as `Sheet
part`): only rows of these; every kind when empty or left out. A kind that
is none is refused (`there is no kind Gadget; the kinds are Sheet part,
...`). A filtered answer adds `kinds`, the filter as read.
