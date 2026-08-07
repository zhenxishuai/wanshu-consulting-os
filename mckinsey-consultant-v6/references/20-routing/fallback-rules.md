# Fallback Rules

## Purpose
These rules keep routing degradations explicit.
Do not silently change backend choice, chart type, or QA status.

## Template fallback
If template routing fails:
- fallback to `mck_ppt_adapter`
- set `fallback_code: template-fallback`
- add `template_fallback_used` to handoff notes

## Chart fallback
If the chosen chart path cannot support the requested chart:
- downgrade only through an explicit fallback rule
- set `fallback_code: chart-downgrade`
- preserve the original chart intent in handoff notes
- append a handoff note explaining the downgrade

## Warning rule
If a page passes with warnings:
- do not silently mark it `pass`
- preserve `pass_with_warnings`
- keep warnings visible in QA output and handoff notes

## Manual polish fallback
If rendering is usable but still not presentation-ready:
- set `fallback_code: manual-polish-required`
- append `prodeck_adapter` only when manual polish is truly needed

## Consistency rule
Fallback signaling should use the contract vocabulary:
- `fallback_code`
- `fallback_reason`
- QA handoff notes derived from the fallback signal
