from pathlib import Path


def choose_mck_method(page_spec):
    if page_spec.get("page_role") == "cover":
        return "cover"
    if page_spec.get("page_role") == "section-cover":
        return "section_divider"
    if page_spec.get("page_type") == "roadmap":
        return "timeline"
    return "four_column"


def build_storyline_slide(page_spec):
    slide_type = choose_mck_method(page_spec)

    if slide_type == "cover":
        return {
            "type": "cover",
            "data": {
                "title": page_spec["title"],
                "subtitle": page_spec.get("so_what", ""),
            },
        }

    if slide_type == "section_divider":
        return {
            "type": "section_divider",
            "data": {
                "section_label": page_spec.get("section_id", ""),
                "title": page_spec["title"],
                "subtitle": page_spec.get("so_what", ""),
            },
        }

    if slide_type == "timeline":
        milestones = []
        for idx, point in enumerate(page_spec.get("supporting_points") or [], start=1):
            milestones.append((str(idx), point))
        return {
            "type": "timeline",
            "data": {
                "title": page_spec["title"],
                "milestones": milestones,
                "source": "; ".join(page_spec.get("footnotes") or []),
            },
        }

    items = []
    for idx, point in enumerate(page_spec.get("supporting_points") or [], start=1):
        items.append((idx, f"Point {idx}", point))
    return {
        "type": "four_column",
        "data": {
            "title": page_spec["title"],
            "claim": page_spec["claim"],
            "items": items,
            "source": "; ".join(page_spec.get("footnotes") or []),
        },
    }


def normalize_mck_render_result(
    slide_id,
    output_path,
    expected_output_slots,
    rendered_status="rendered",
    warnings=None,
    fallback_used=False,
    fallback_code="none",
    fallback_reason="",
):
    render_results = []
    base_path = Path(output_path)
    warnings = list(warnings or [])
    for slot in expected_output_slots:
        if slot == "deck.pptx":
            artifact_path = str(base_path)
            artifact_kind = "deck-fragment"
            artifact_format = base_path.suffix.lstrip(".") or "pptx"
        else:
            artifact_path = str(base_path.with_name(slot))
            artifact_kind = "metadata-only"
            artifact_format = Path(slot).suffix.lstrip(".") or "md"
        render_results.append(
            {
                "slide_id": slide_id,
                "renderer_used": "mck_ppt_adapter",
                "expected_output_slot": slot,
                "artifact_kind": artifact_kind,
                "artifact_ref": {"path": artifact_path, "format": artifact_format},
                "rendered_page_state": {"status": rendered_status},
                "warnings": list(warnings),
                "fallback_used": fallback_used,
                "fallback_code": fallback_code,
                "fallback_reason": fallback_reason,
            }
        )
    return {"render_results": render_results}
