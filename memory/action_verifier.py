import cv2
import numpy as np

class ActionVerifier:
    """
    Self-Correction Loop: Simulates a click and verifies if the UI state changed.
    This demonstrates the Agent's ability to validate its own hypotheses.
    """
    
    @staticmethod
    def calculate_visual_difference(before_img_path, after_img_path):
        """
        Calculates structural similarity or simple pixel diff between two states.
        In a real scenario, this would detect if a new page opened or a menu popped up.
        """
        img1 = cv2.imread(before_img_path)
        img2 = cv2.imread(after_img_path)
        
        # Resize if necessary
        if img1.shape != img2.shape:
            img2 = cv2.resize(img2, (img1.shape[1], img1.shape[0]))
            
        diff = cv2.absdiff(img1, img2)
        non_zero_count = np.count_nonzero(diff)
        total_pixels = img1.shape[0] * img1.shape[1] * img1.shape[2]
        
        change_ratio = non_zero_count / total_pixels
        return change_ratio

    @staticmethod
    def generate_reflection_report(affordance, change_ratio):
        """
        Agent generates a retrospective report on whether its prediction was correct.
        """
        status = "SUCCESS" if change_ratio > 0.01 else "FAILURE/GHOST_CLICK"
        report = {
            "target": affordance['label'],
            "predicted_intent": affordance['semantic_intent'],
            "actual_outcome": status,
            "change_magnitude": f"{change_ratio:.2%}",
            "meta_learning": f"Agent verified that visual cue '{affordance['visual_evidence']}' was {'reliable' if status == 'SUCCESS' else 'a false positive'}."
        }
        return report
