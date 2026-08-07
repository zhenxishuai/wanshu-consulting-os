import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from runtime.mck_ppt_chain import (
    bind_page_qa,
    build_render_request,
    materialize_page_spec,
    resolve_route,
)


class MckPptChainTests(unittest.TestCase):
    def make_page_spec(self, **overrides):
        spec = {
            "slide_id": "s-01",
            "section_id": "sec-01",
            "page_role": "body",
            "page_type": "single-chart",
            "title": "Market growth continues",
            "claim": "The category is still expanding",
            "so_what": "The business still has room to invest",
            "headline_pattern": "trend",
            "supporting_points": ["Growth remains above category average"],
            "comparison_type": "trend",
            "chart_candidate": "line-chart",
            "data_requirements": ["2019-2024 market size"],
            "source_requirements": ["industry report"],
            "footnotes": ["Source: analyst synthesis"],
            "renderer": "unassigned",
            "template_sensitive": False,
            "table_density": "low",
            "chart_complexity": "low",
            "manual_polish_needed": False,
            "dependency_type": "independent",
            "depends_on": [],
            "requires_doc": [],
            "ready_to_render": True,
            "qa_profile": "standard",
            "must_pass_checks": [],
            "expected_output": ["deck.pptx"],
        }
        spec.update(overrides)
        return spec

    def test_materialize_page_spec_derives_default_checks(self):
        spec = self.make_page_spec(must_pass_checks=[])

        materialized = materialize_page_spec(spec)

        self.assertEqual(
            materialized["must_pass_checks"],
            ["render-complete", "title-valid", "claim-present", "source-present"],
        )

    def test_resolve_route_defaults_to_mck_ppt_adapter(self):
        route = resolve_route(self.make_page_spec())

        self.assertEqual(route["primary_renderer"], "mck_ppt_adapter")
        self.assertEqual(route["pre_render_steps"], [])
        self.assertEqual(route["post_render_steps"], [])

    def test_resolve_route_materializes_checks_when_authoring_omits_them(self):
        route = resolve_route(self.make_page_spec(must_pass_checks=[]))

        self.assertEqual(
            route["must_pass_checks"],
            ["render-complete", "title-valid", "claim-present", "source-present"],
        )

    def test_resolve_route_adds_semantic_prepass_and_polish(self):
        route = resolve_route(
            self.make_page_spec(chart_complexity="high", manual_polish_needed=True)
        )

        self.assertEqual(route["primary_renderer"], "mck_ppt_adapter")
        self.assertEqual(route["pre_render_steps"], ["think_cell_semantics"])
        self.assertEqual(route["post_render_steps"], ["prodeck_adapter"])

    def test_resolve_route_prefers_template_layout_adapter(self):
        route = resolve_route(self.make_page_spec(template_sensitive=True))

        self.assertEqual(route["primary_renderer"], "template_layout_adapter")
        self.assertEqual(route["pre_render_steps"], [])

    def test_resolve_route_prefers_clean_slides_for_high_density_table(self):
        route = resolve_route(
            self.make_page_spec(page_type="dense-table", table_density="high")
        )

        self.assertEqual(route["primary_renderer"], "clean_slides_adapter")
        self.assertEqual(route["pre_render_steps"], [])

    def test_build_render_request_for_mck_ppt_chain(self):
        spec = materialize_page_spec(self.make_page_spec())
        route = resolve_route(spec)

        request = build_render_request(spec, route)

        self.assertEqual(request["slide_id"], "s-01")
        self.assertEqual(request["renderer"], "mck_ppt_adapter")
        self.assertEqual(request["expected_output_slots"], ["deck.pptx"])
        self.assertEqual(request["render_requests"][0]["expected_output_slot"], "deck.pptx")
        self.assertEqual(request["claim"], spec["claim"])

    def test_build_render_request_keeps_multiple_output_slots(self):
        spec = materialize_page_spec(
            self.make_page_spec(expected_output=["deck.pptx", "manual-polish-queue.md"])
        )
        route = resolve_route(spec)

        request = build_render_request(spec, route)

        self.assertEqual(
            request["expected_output_slots"],
            ["deck.pptx", "manual-polish-queue.md"],
        )
        self.assertEqual(len(request["render_requests"]), 2)

    def test_bind_page_qa_preserves_slide_level_traceability(self):
        spec = materialize_page_spec(self.make_page_spec())
        route = resolve_route(spec)
        render_result = {
            "render_results": [
                {
                    "slide_id": "s-01",
                    "renderer_used": "mck_ppt_adapter",
                    "expected_output_slot": "deck.pptx",
                    "artifact_kind": "deck-fragment",
                    "artifact_ref": {"path": "out/s-01.pptx", "format": "pptx"},
                    "rendered_page_state": {"status": "rendered"},
                    "warnings": [],
                    "fallback_used": False,
                    "fallback_code": "none",
                    "fallback_reason": "",
                }
            ]
        }
        qa_payload = {
            "slide_id": "s-01",
            "status": "pass",
            "issues": [],
            "handoff_notes": [],
            "checks": [
                {"id": "render-complete", "result": "pass", "message": "ok"},
                {"id": "title-valid", "result": "pass", "message": "ok"},
            ],
        }

        bound = bind_page_qa(spec, route, render_result, qa_payload)

        self.assertEqual(bound["slide_id"], "s-01")
        self.assertEqual(bound["renderer_used"], "mck_ppt_adapter")
        self.assertEqual(bound["qa_status"], "pass")
        self.assertEqual(bound["route"]["primary_renderer"], "mck_ppt_adapter")


if __name__ == "__main__":
    unittest.main()
