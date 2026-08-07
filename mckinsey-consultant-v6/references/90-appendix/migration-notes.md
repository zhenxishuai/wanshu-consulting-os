# Migration Notes

## Phase 1 position
- the current stable package remains `mckinsey-consultant-11`
- V6 is additive in Phase 1
- there is no router switch yet
- external runtime code is not vendored into the local library yet

## Migration intent
- first define contracts
- then define routing
- then define adapter boundaries
- only after that decide which runtime integrations should become executable

## What does not happen yet
- V6 does not replace the current stable package
- V6 does not become the default entrypoint yet
- V6 does not absorb external repos wholesale
