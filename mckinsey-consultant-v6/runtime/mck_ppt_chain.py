DEFAULT_CHECKS_BY_QA_PROFILE = {
    "standard": ["render-complete", "title-valid", "claim-present", "source-present"],
    "template-critical": [
        "render-complete",
        "title-valid",
        "claim-present",
        "source-present",
        "template-fit",
    ],
    "chart-critical": [
        "render-complete",
        "title-valid",
        "claim-present",
        "source-present",
        "chart-fit",
    ],
    "table-critical": [
        "render-complete",
        "title-valid",
        "claim-present",
        "source-present",
        "table-fit",
    ],
    "exec-summary": ["render-complete", "title-valid", "claim-present", "source-present"],
}


def materialize_page_spec(page_spec):
    materialized = dict(page_spec)
    checks = list(materialized.get("must_pass_checks") or [])
    if not checks:
        qa_profile = materialized.get("qa_profile", "standard")
        checks = list(DEFAULT_CHECKS_BY_QA_PROFILE[qa_profile])
    materialized["must_pass_checks"] = checks
    return materialized


def resolve_route(page_spec):
    primary_renderer = "mck_ppt_adapter"
    pre_render_steps = []
    post_render_steps = []
    qa_profile = page_spec.get("qa_profile", "standard")
    must_pass_checks = list(page_spec.get("must_pass_checks") or [])
    if not must_pass_checks:
        must_pass_checks = list(DEFAULT_CHECKS_BY_QA_PROFILE[qa_profile])

    if page_spec.get("template_sensitive"):
        primary_renderer = "template_layout_adapter"
    elif page_spec.get("table_density") == "high":
        primary_renderer = "clean_slides_adapter"
    elif page_spec.get("chart_complexity") == "high":
        pre_render_steps.append("think_cell_semantics")
        primary_renderer = "mck_ppt_adapter"

    if page_spec.get("manual_polish_needed"):
        post_render_steps.append("prodeck_adapter")

    return {
        "primary_renderer": primary_renderer,
        "pre_render_steps": pre_render_steps,
        "post_render_steps": post_render_steps,
        "qa_profile": qa_profile,
        "must_pass_checks": must_pass_checks,
    }


def build_render_request(page_spec, route):
    expected_output_slots = list(page_spec.get("expected_output") or ["deck.pptx"])
    render_requests = []
    for output_slot in expected_output_slots:
        render_requests.append(
            {
                "slide_id": page_spec["slide_id"],
                "renderer": route["primary_renderer"],
                "expected_output_slot": output_slot,
                "title": page_spec["title"],
                "claim": page_spec["claim"],
                "page_type": page_spec["page_type"],
                "comparison_type": page_spec["comparison_type"],
                "data_requirements": list(page_spec.get("data_requirements") or []),
                "source_requirements": list(page_spec.get("source_requirements") or []),
                "footnotes": list(page_spec.get("footnotes") or []),
                "template_sensitive": bool(page_spec.get("template_sensitive")),
                "manual_polish_needed": bool(page_spec.get("manual_polish_needed")),
                "must_pass_checks": list(route.get("must_pass_checks") or []),
                "pre_render_steps": list(route.get("pre_render_steps") or []),
                "post_render_steps": list(route.get("post_render_steps") or []),
            }
        )

    return {
        "slide_id": page_spec["slide_id"],
        "renderer": route["primary_renderer"],
        "expected_output_slots": expected_output_slots,
        "title": page_spec["title"],
        "claim": page_spec["claim"],
        "render_requests": render_requests,
    }


def bind_page_qa(page_spec, route, render_result, qa_payload):
    render_entries = [
        entry
        for entry in render_result["render_results"]
        if entry["slide_id"] == page_spec["slide_id"]
    ]
    if not render_entries:
        raise ValueError("render_result slide_id does not match page_spec slide_id")
    if qa_payload["slide_id"] != page_spec["slide_id"]:
        raise ValueError("qa_payload slide_id does not match page_spec slide_id")

    return {
        "slide_id": page_spec["slide_id"],
        "renderer_used": render_entries[0]["renderer_used"],
        "qa_status": qa_payload["status"],
        "route": route,
        "render_results": render_entries,
        "qa_payload": qa_payload,
    }
