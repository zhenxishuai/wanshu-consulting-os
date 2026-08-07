# QA Gate

## Purpose
This file defines the three-layer QA gate for V6.

## Layer 1: Rendering QA
Check whether the page is physically renderable:
- overflow
- overlap
- contrast
- label completeness
- template fill failure
- fallback signaling consistency

## Layer 2: Consulting Page QA
Check whether the page works as a consulting page:
- title is a conclusion sentence
- one page, one main judgment
- page type and chart type match
- management meaning is visible
- the page is readable in a short scan

## Layer 3: Delivery QA
Check whether the pack is actually handoff-ready:
- required outputs exist
- package-level QA payload exists
- source trace is preserved
- manual polish queue is explicit when needed
- delivery-pack-ready is evaluated after packaging

## Gate rule
- Rendering QA catches physical problems.
- Consulting Page QA catches reasoning/presentation problems.
- Delivery QA decides whether the final package is shippable.
