# pass_with_warnings

## Meaning
`pass_with_warnings` means:
- a usable output exists
- no must-pass check failed
- at least one warning still exists
- handoff notes are mandatory

## Do not do this
- do not silently upgrade `pass_with_warnings` to `pass`
- do not hide fallback or downgrade signals
- do not remove warnings just because the page is usable

## Typical triggers
- template fallback happened but output is still usable
- chart downgraded but claim still survives
- manual polish is still needed before presentation-grade delivery
