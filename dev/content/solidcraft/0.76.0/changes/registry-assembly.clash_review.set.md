{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "assembly.clash_review.set — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/registry-assembly.clash_review.set.html"
}

**Added** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

[Current command](../commands/assembly.clash_review.set.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "interference",
  "id": "assembly.clash_review.set",
  "label": "Decide on Clash",
  "panel": "",
  "params": "a, b: a body's name, or an occurrence's id or name (every body under it); state: \"accepted\" (meant to meet: the pair becomes an intended contact, as assembly.intended_contact.add saves it) | \"to_fix\" | \"open\" (not settled); reason?: why (at most 500 characters; needed to accept a pair; left out, a pair decided the same way before keeps its reason); clearance?: mm (gaps below this are saved with the decision; default the last saved check's, else 0) → decision {a, b: {body? | occurrence?, name, found}, state, reason?}, replaced (the pair had a decision before), removed? (a pair whose part is gone can only be set to open, which takes its decision out), findings (how many overlaps and gaps the two sides have now), count. The overlap or gap the pair has now is saved with the decision: inspect.clearance with review: true says \"changed\" once it is another one, until the pair is decided again. A decision for two bodies counts over one for an occurrence they are in. One undo step",
  "ribbon": [],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
