import google.generativeai as genai
from PIL import Image
import os
import json

def predict_affordances_advanced(image_path):
    """
    Advanced VLM predictor using Chain-of-Visual-Thought (CoV-CoT).
    Forces the model to reason about visual physics and UI semantics before outputting coordinates.
    """
    model = genai.GenerativeModel('gemini-1.5-pro')
    img = Image.open(image_path)
    width, height = img.size
    
    prompt = f"""
    [ROLE] You are a Senior UI Affordance Researcher & Computer Vision Expert.
    [TASK] Analyze the provided mobile screenshot ({width}x{height}) to discover HIDDEN interactive elements.
    
    [REASONING PROTOCOL] For each potential interactive area, you MUST follow these steps:
    1. Visual Physics: Analyze shadows, bevels, contrast, or spatial isolation that suggests a "pressable" surface.
    2. Semantic Context: Explain why this specific position makes sense as a button given the surrounding content.
    3. Hidden Cues: Identify non-standard cues (e.g., blank space in a list that implies a 'Next' action, or custom icons without text).
    
    [OUTPUT FORMAT] Return a JSON object with the following structure:
    {{
        "reasoning_summary": "Overall visual strategy of this UI",
        "discovered_affordances": [
            {{
                "visual_evidence": "Detailed description of visual cues observed",
                "semantic_intent": "What the user achieves by clicking here",
                "confidence_score": 0.95,
                "label": "Short name",
                "bounds": [x1, y1, x2, y2]
            }}
        ]
    }}
    
    Return ONLY the JSON. Be extremely pedantic and analytical.
    """
    
    response = model.generate_content([prompt, img])
    # Clean up response text to find JSON
    json_text = response.text.strip()
    if '```json' in json_text:
        json_text = json_text.split('```json')[1].split('```')[0].strip()
    elif '```' in json_text:
        json_text = json_text.split('```')[1].split('```')[0].strip()
    return json.loads(json_text)
