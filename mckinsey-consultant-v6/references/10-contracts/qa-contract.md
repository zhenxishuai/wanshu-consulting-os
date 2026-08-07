# QA Contract

Status semantics (exact block):
```yaml
status:
  pass | pass_with_warnings | fail
issues:
  - type:
    severity:
    location:
    message:
handoff_notes:
  - manual polish needed
  - template fallback used
  - chart downgraded
```

## QA role
QA validates content, data, rendering, and delivery readiness per `qa_profile` and `must_pass_checks` in page spec.

## Canonical page-level QA payload
```yaml
slide_id:
status:
issues:
  - type:
    severity:
    location:
    message:
handoff_notes:
  - manual polish needed
checks:
  - id:
    result: pass | warning | fail
    message:
```

## Canonical package-level QA payload
```yaml
package_status:
package_checks:
  - id:
    result: pass | warning | fail
    message:
package_handoff_notes:
  - delivery pack incomplete
```

## Allowed check ids
- `render-complete`
- `title-valid`
- `claim-present`
- `source-present`
- `template-fit`
- `chart-fit`
- `table-fit`
- `delivery-pack-ready`

## Status rule
- `pass` = no must-pass check failed
- `pass_with_warnings` = all must-pass checks passed, but at least one warning exists
- `fail` = at least one must-pass check failed
- every `checks[].id` must come from the allowed check-id list above
- `render-complete` fails when render state is `partial` or `deferred`
- `delivery-pack-ready` is a deck-level or package-level check, not a normal page-level default
- when render output carries a `fallback_code`, QA should preserve that signal and derive human-facing handoff notes from it instead of inventing a second fallback vocabulary

## Ownership boundary
- page-spec declares `qa_profile` and `must_pass_checks`
- QA contract declares the verdict and per-check results
- QA does not redefine page-spec fields; it reports against them
