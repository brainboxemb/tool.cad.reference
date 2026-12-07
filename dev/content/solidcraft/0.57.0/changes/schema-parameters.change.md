{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "parameters.change — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/schema-parameters.change.html"
}

**Changed** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Previous command](../../0.56.0/commands/parameters.change.md)

[Current command](../commands/parameters.change.md)

## Input: modified

| Field or JSON Pointer | 0.56.0 | 0.57.0 |
| --- | --- | --- |
| ` /properties/expression/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/expression/description `

**0.56.0**

```json
"The new value: a number, or an expression as text (`25 mm`, `W / 2`). A text\nparameter's expression is its text, quotes round it optional. `name = value` renames\nthe parameter to `name` and sets the value (or sets `name` when the value is just\n`name`). Needed unless `new_name`, `favorite` or `comment` is given."
```

**0.57.0**

```json
"The new value: a number, or an expression as text (`25 mm`, `W / 2`). A text\nparameter's expression is its text, quotes round it optional, or a words expression it is\nbuilt from (`'STRIP-' + number(k, 0)`). `name = value` renames\nthe parameter to `name` and sets the value (or sets `name` when the value is just\n`name`). Needed unless `new_name`, `favorite` or `comment` is given."
```

Native metadata comparison only; runtime compatibility is not verified.
