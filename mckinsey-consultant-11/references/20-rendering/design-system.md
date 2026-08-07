# Design System

## Ownership
- **Layer:** 20-rendering
- **Load when:** page design, page generation, and visual QA
- **Owns:** visual rules and rendering defaults
- **Does not own:** headline grammar, page archetypes, chart selection logic

## Core principle
Use restrained McKinsey-style business presentation rules. The slide should read as a decision document, not a decorative deck.

## Canonical visual rules

### Color
- `PRIMARY_BLUE` `#002960` for primary emphasis, table headers, key titles
- `SECONDARY_BLUE` `#0065BD` for secondary emphasis and chart highlights
- `LIGHT_BLUE` `#C9F0FF` for insight/background blocks
- `IKEA_YELLOW` `#FFDB00` only for selective emphasis
- `GRAY` for secondary information, captions, and sources
- `WHITE` for text on dark backgrounds

### Contrast
If the background is `PRIMARY_BLUE` or `SECONDARY_BLUE`, text must be white.

### Shape rules
- large text containers use straight rectangles
- small labels may use rounded shapes when they help distinction
- no unnecessary borders
- borders are exceptions for tables, insight boxes, or true visual separation

### Typography
- title: 18-20pt range
- body: about 11pt
- caption/footnote: 8-9pt
- do not drop below readability just to save space

### Density
- target high information density without collapse
- if density is too high, split the page or simplify the message
- do not keep compressing until the page becomes unreadable

### Layout defaults
- primary chart or structure should occupy the main visual area
- insight boxes should support the chart, not cover it
- footer and sources stay visually secondary

## QA handoff
For detailed mechanical QA and repair:
- `ppt-v4-specs.md`
- `ppt-v4-checklist.md`
- `troubleshooting.md`

## Important rule
If a visual rule is repeated elsewhere, this file wins.
