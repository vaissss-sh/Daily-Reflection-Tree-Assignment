# Daily Reflection Tree

A deterministic cli-based reflection system designed to guide an employee through a structured, end-of-day conversation using decision trees grounded in occupational psychology.

The interactive CLI avoids typical survey fatigue by routing users dynamically and providing them with targeted reflections based on carefully aligned workplace scenarios. The system deliberately strictly enforces deterministic outcomes—no black-box AI logic at runtime.

## Psychological Framework

The tree directs the user sequentially through three core axes of their daily behavior:
1. **Locus (Victim vs. Victor)**: Based on Rotter's Locus of Control and Dweck's Growth Mindset. Identifies agency versus external attribution.
2. **Orientation (Contribution vs. Entitlement)**: Based on Organizational Citizenship Behavior (OCB). Identifies a giving mindset versus transactional expectations.
3. **Radius (Self vs. Others)**: Based on Maslow's Self-transcendence and perspective-taking principles. Differentiates a focus on personal safety/status versus larger organizational impact.

## Architecture

* **reflection-tree.json**: The 30+ node deterministic state machine governing user paths. No free-text input is allowed; the flow consists strictly of branching option paths routing through signals. Supported node types include `question`, `decision`, `reflection`, `bridge`, and `summary`.
* **agent.py**: Pure python CLI agent that handles loading, user interaction, signal tracking over the axes, and summarizing the profile without any runtime LLM logic dependency.

## Running the Agent

**Requirements:**
- Python 3.8+ (no external dependencies)

1. Clone or navigate to the repository directory.
2. Run the agent natively through Python:
```bash
python agent.py
```
3. Use your keyboard numbers `1`, `2`, `3`, etc., and press `Enter` to walk through your choices. Follow the reflection prompts to completion.

## Sample Personas

For testing or auditing, the repository contains mapped transcripts validating specific behavioral paths:
- `transcript1_victim_entitled_selffocused.txt`: Walkthrough of Axis 1 (External), Axis 2 (Entitlement), Axis 3 (Self).
- `transcript2_victor_contributor_othersfocused.txt`: Walkthrough of Axis 1 (Internal), Axis 2 (Contribution), Axis 3 (Altro).