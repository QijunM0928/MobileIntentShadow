# Mobile Intent-Shadow: Self-Evolving UI Affordance Engine

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.10%2B-green.svg)
![Agentic](https://img.shields.io/badge/Agent-Autonomous-orange.svg)

## 🚀 Overview

**Mobile Intent-Shadow** is a next-generation mobile perception engine designed to solve the "Semantic Collapse" problem in mobile automation. While traditional agents rely on Accessibility (A11y) Trees, this engine uses **Chain-of-Visual-Thought (CoV-CoT)** to discover interactive elements that are invisible to the OS but intuitive to humans.

It identifies "Shadow Affordances"—hidden interactive zones in custom UIs, games, and video streams—and evolves its understanding through a closed-loop **Action-Feedback-Reflection** cycle.

## ✨ Core Features

- **🔍 Chain-of-Visual-Thought (CoV-CoT)**: Instead of raw coordinate prediction, the agent analyzes visual physics (shadows, bevels, contrast) and UI semantics before inferring intent.
- **🌗 A11y-Vision Diffing**: A robust engine that cross-references standard A11y trees with VLM perceptions to isolate truly "hidden" interactive regions.
- **🔄 Self-Evolving Reflection Loop**: Automatically verifies click hypotheses by analyzing visual state changes and generating retrospective "Meta-Learning" reports.
- **📱 Pure Vision Mode**: Capable of full-scale navigation on closed systems (like iOS) where accessibility metadata is restricted or unavailable.

## 🛠️ Architecture

1.  **Perception**: High-fidelity screenshot analysis via Gemini 1.5 Pro.
2.  **Reasoning**: Logical deduction of UI physics and intent.
3.  **Discovery**: IoU-based diffing against system-provided metadata.
4.  **Validation**: Real-time visual change detection and self-correction.

## 📦 Installation

```bash
pip install opencv-python pillow google-generativeai
export GOOGLE_API_KEY='your_api_key_here'
```

## 🖥️ Usage

```python
from memory.agent_brain import IntentShadowAgent

# Initialize the agent with a screenshot
agent = IntentShadowAgent("screenshot.png", xml_content=None)

# Run discovery cycle
results = agent.run_discovery_cycle()

# View discovered "Shadow" affordances
print(results['shadows'])
```

## 📄 Token Plan Application Value

This project is a prime candidate for high-tier Token Plan applications:
- **High-Dimension Reasoning**: Requires deep visual analysis and logical step-through (Chain-of-Thought).
- **Long-Context Dependency**: The reflection loop benefits from long-term memory of previous UI states and outcomes.
- **Multi-Modal Complexity**: Seamlessly integrates Vision, Code generation, and Semantic analysis.

---
Designed for the next era of Human-AI Interaction.
