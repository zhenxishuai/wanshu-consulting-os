# Manual Polish Queue

## Purpose
This file defines when a page should be queued for post-render polish.

## A page enters manual polish when
- it is cover, closing, executive summary, or other high-visibility page
- automated rendering passed but the page still needs presentation finishing
- fallback or downgrade preserved correctness but hurt polish
- QA handoff notes explicitly call for human refinement

## Queue output
Each queued item should keep:
- `slide_id`
- reason for polish
- current renderer path
- fallback state if any
- priority: high / medium / low
