import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from runtime.mck_ppt_bridge import (
    build_storyline_slide,
    choose_mck_method,
    normalize_mck_render_result,
)


class MckPptBridgeTests(unittest.TestCase):
    def make_page_spec(self, **overrides):
        spec = {
            "slide_id": "s-10",
            "section_id": "01",
            "page_role": "body",
            "page_type": "single-chart",
            "title": "Growth remains strong",
            "claim": "The category still expands faster than the market",
            "so_what": "The business should keep investing in growth",
            "supporting_points": [
                "Growth has stayed above benchmark for three years",
                "Share gains continue in core segments",
            ],
            "comparison_type": "trend",
            "footnotes": ["Source: analyst synthesis"],
            "expected_output": ["deck.pptx"],
        }
        spec.update(overrides)
        return spec

    def test_choose_mck_method_for_cover_page(self):
        method = choose_mck_method(self.make_page_spec(page_role="cover"))
        self.assertEqual(method, "cover")

    def test_choose_mck_method_for_section_cover(self):
        method = choose_mck_method(self.make_page_spec(page_role="section-cover"))
        self.assertEqual(method, "section_divider")

    def test_choose_mck_method_for_roadmap_page(self):
        method = choose_mck_method(self.make_page_spec(page_type="roadmap"))
        self.assertEqual(method, "timeline")

    def test_build_storyline_slide_for_section_cover(self):
        slide = build_storyline_slide(self.make_page_spec(page_role="section-cover"))
        self.assertEqual(slide["type"], "section_divider")
        self.assertEqual(slide["data"]["section_label"], "01")
        self.assertEqual(slide["data"]["title"], "Growth remains strong")

    def test_build_storyline_slide_for_roadmap(self):
        slide = build_storyline_slide(
            self.make_page_spec(page_type="roadmap", supporting_points=["Phase 1", "Phase 2"])
        )
        self.assertEqual(slide["type"], "timeline")
        self.assertEqual(slide["data"]["milestones"], [("1", "Phase 1"), ("2", "Phase 2")])

    def test_build_storyline_slide_defaults_to_four_column(self):
        slide = build_storyline_slide(self.make_page_spec())
        self.assertEqual(slide["type"], "four_column")
        self.assertEqual(slide["data"]["items"][0][0], 1)
        self.assertEqual(slide["data"]["items"][0][1], "Point 1")

    def test_build_storyline_slide_preserves_claim_for_body_pages(self):
        slide = build_storyline_slide(self.make_page_spec())
        self.assertEqual(slide["data"]["claim"], "The category still expands faster than the market")

    def test_normalize_mck_render_result_keeps_all_output_slots(self):
        result = normalize_mck_render_result(
            slide_id="s-10",
            output_path="out/deck.pptx",
            expected_output_slots=["deck.pptx", "qa-report.md"],
        )
        self.assertEqual(len(result["render_results"]), 2)
        self.assertEqual(result["render_results"][0]["slide_id"], "s-10")
        self.assertEqual(result["render_results"][1]["expected_output_slot"], "qa-report.md")

    def test_normalize_mck_render_result_maps_non_deck_slot_to_matching_path_and_format(self):
        result = normalize_mck_render_result(
            slide_id="s-10",
            output_path="out/deck.pptx",
            expected_output_slots=["deck.pptx", "qa-report.md"],
        )
        second = result["render_results"][1]
        self.assertEqual(second["artifact_ref"]["path"], "out/qa-report.md")
        self.assertEqual(second["artifact_ref"]["format"], "md")

    def test_normalize_mck_render_result_preserves_partial_and_fallback(self):
        result = normalize_mck_render_result(
            slide_id="s-10",
            output_path="out/deck.pptx",
            expected_output_slots=["deck.pptx"],
            rendered_status="partial",
            warnings=[{"code": "chart-downgrade", "message": "fallback"}],
            fallback_used=True,
            fallback_code="chart-downgrade",
            fallback_reason="waterfall unsupported",
        )
        entry = result["render_results"][0]
        self.assertEqual(entry["rendered_page_state"]["status"], "partial")
        self.assertEqual(entry["fallback_used"], True)
        self.assertEqual(entry["fallback_code"], "chart-downgrade")
        self.assertEqual(entry["warnings"][0]["code"], "chart-downgrade")


if __name__ == "__main__":
    unittest.main()
