# V6 Runtime

This directory holds the first half-executable runtime skeletons for V6.

## Current scope
Phase 2 currently includes the default main chain only:

```text
page-spec
→ render-router
→ mck_ppt_adapter
→ qa binding
```

## Current files
- `mck_ppt_chain.py` — runtime helpers for materializing page-spec, resolving route, building render requests, and binding QA results
- `mck_ppt_bridge.py` — bridge helpers that translate page-spec into Mck storyline payloads and normalize render output back into V6 contract shape
- `tests/test_mck_ppt_chain.py` — unit tests for the main chain skeleton
- `tests/test_mck_ppt_bridge.py` — unit tests for the Mck storyline bridge

## What this runtime is
- a bridge layer between V6 contracts and backend execution
- a place to make routing and QA assumptions executable
- a safe way to harden the default Mck path before integrating more backends

## What this runtime is not
- not the real vendored `Mck-ppt-design-skill` runtime
- not a full adapter framework yet
- not the final packaging layer

## Next likely expansions
- real `mck_ppt_adapter` handoff payloads
- package-level QA binding
- second runtime skeleton for `clean_slides_adapter`
