from .affordance_vlm import predict_affordances_advanced
from .utils.a11y_parser import get_clickable_regions
from .discovery_engine import find_hidden_affordances
from .action_verifier import ActionVerifier
import json

class IntentShadowAgent:
    """
    The Orchestrator: Combines vision, a11y-diffing, and self-reflection.
    """
    def __init__(self, screenshot_path, xml_content=None):
        self.screenshot_path = screenshot_path
        self.xml_content = xml_content
        self.discovered_shadows = []
        self.reflections = []

    def run_discovery_cycle(self):
        # 1. High-level Vision Inference (CoV-CoT)
        print("[Agent] Initiating Chain-of-Visual-Thought Inference...")
        vlm_results = predict_affordances_advanced(self.screenshot_path)
        vlm_regions = vlm_results['discovered_affordances']
        
        # 2. A11y Diffing (if XML provided)
        if self.xml_content:
            print("[Agent] Cross-referencing with A11y Tree...")
            a11y_regions = get_clickable_regions(self.xml_content)
            self.discovered_shadows = find_hidden_affordances(a11y_regions, vlm_regions)
        else:
            print("[Agent] No A11y Tree provided. Operating in Pure Vision Mode.")
            self.discovered_shadows = vlm_regions

        return {
            "analysis": vlm_results['reasoning_summary'],
            "shadows": self.discovered_shadows
        }

    def simulate_and_reflect(self, shadow_index, dummy_after_img_path):
        """
        Simulates the verification of a discovered shadow.
        """
        shadow = self.discovered_shadows[shadow_index]
        print(f"[Agent] Verifying hypothesis: {shadow['label']}...")
        
        # In a real scenario, we would click and take a new screenshot
        # Here we simulate the verification logic
        change_ratio = ActionVerifier.calculate_visual_difference(self.screenshot_path, dummy_after_img_path)
        report = ActionVerifier.generate_reflection_report(shadow, change_ratio)
        self.reflections.append(report)
        return report

if __name__ == "__main__":
    # Example usage for Token Plan demo
    agent = IntentShadowAgent("path/to/screenshot.png")
    # ... logic to run cycle ...
