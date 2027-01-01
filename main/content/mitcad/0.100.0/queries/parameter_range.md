{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "parameter_range",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/parameter_range.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/parameter_range.json)

Parameter commands and queries \> A parameter's range tried on a copy

## Native reference text

Parameter commands and queries > A parameter's range tried on a copy

| Query | Fields | Result |
|---|---|---|
| `parameter_range` | `parameter` (name); optional `values` (1 to 50 numbers in mm, radians or plain numbers, as `set_parameter`'s `value`) or `steps` (2 to 50 values evenly from its min to its max, both included; 2 when neither is given), `time_limit_s` (1 to 600 seconds for all values together, default 30) | `parameter`; `current` (`value`, `text`, `body_count`, `bodies`, `failed_features`, `feature_warnings`); `values`, one per value: `value`, `text`, then `changed`, `body_count`, `body_count_change`, `bodies` (`uid`, `name`, `volume`, `bbox` {`min`, `max`}, and `volume_change` and `bbox_change` {`min`, `max`} against the same body at the current value, or `new`; `changed`), `removed_bodies` (`uid`, `name`), `failed_features` (`feature`, `name`, `error`, `new` when it does not fail at the current value), `new_warnings` (`feature`, `name`, `warning` as the feature gives it, `message` as a person reads it), `applied`, `applied_text` and `limited` when the limits held the parameter at another value; or `error` when `set_parameter` refused the value; or `timed_out`; `timing_ms` each; `timed_out`, `timing_ms` and `time_limit_s` of the whole query; changes nothing |

### Parameter commands and queries > A parameter's range tried on a copy

```json
{"query": "parameter_range", "parameter": "HoleOffset", "steps": 3}
```

Evaluates the design at values of one parameter, by default its min and
its max ([Parameter limits](#parameter-limits)), without changing the
document: each value is set with `set_parameter` on a copy of the
document that recomputes from its cached results, and the answer
compares the design there with the design at the current value. The
document, its undo history, its results and its revision stay as they
were. One parameter at a time.
