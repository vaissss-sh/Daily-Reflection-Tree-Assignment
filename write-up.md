# Daily Reflection Tree Write-up

## Psychological Grounding & Scenario Curation

The Daily Reflection Tree is constructed entirely around three validated occupational and behavioral psychology concepts. The questions presented are highly operationalized rather than abstract ("A missed deadline", "Colleague asking for help outside KPIs") to minimize defense mechanisms and survey fatigue.

### Axis 1: Locus (Victim vs. Victor)
**Frameworks:** Rotter's Locus of Control & Dweck's Growth Mindset.
- **Internalizing (Victor):** The employee believes their actions heavily influence outcomes. They take extreme ownership ("I should have anticipated the dependency risk").
- **Externalizing (Victim):** The employee focuses on forces outside their control ("It's unfair", "It's their fault entirely"). 
- **Application:** When individuals systematically externalize work failures, they erode their own agency. The decision branches detect this and gently prompt reflections comparing the ego-preservation of blame against the powerlessness it reinforces.

### Axis 2: Orientation (Contribution vs. Entitlement)
**Frameworks:** Organizational Citizenship Behavior (OCB).
- **Contribution:** Willingness to engage in discretionary behaviors that promote the effective functioning of the organization, even if not explicitly compensated.
- **Entitlement:** The belief that the organization owes them, adopting a highly transactional mindset ("I haven't been promoted", "Not my job description").
- **Application:** The scenarios push the user on their unspoken organizational contracts—when an unassigned process breaks, do they assume someone else owns it or intervene? Reflections highlight that protecting boundaries prevents burnout, but entitlement stunts organizational mobility.

### Axis 3: Radius (Self vs. Others)
**Frameworks:** Maslow’s Theory of Self-Transcendence & Perspective-Taking.
- **Self Focus:** Priorities rooted in personal security, career optics, and status markers. Taking highly visible exhaustion-risk projects solely for career padding.
- **Others Focus (Altro-Centric):** Priorities rooted in mentoring, elevating the team, and broader mission impact. Seeking to build something of lasting value beyond personal ease.
- **Application:** The final branches separate individual contributors who win alone from potential leaders who multiply capital around them. The tree concludes by showing the user the extent of their radius.

## Branching Logic & Deterministic Engine

The tree enforces deterministic traversal, eliminating the risks inherent to LLM generation (hallucination, drift, or un-auditable logic paths).

* **Modular JSON Grammar:** Rather than hardcoding IF-statements in the Python agent, the behavior engine relies on a custom `reflection-tree.json` syntax. Every `question` node maps out multiple discrete text strings. A subsequent `decision` node routes the traversal based precisely on those choices.
* **Stateful Signals:** Instead of classifying at a macro level, each `decision` rule can append micro-signals (`axis1:internal`, `axis2:entitlement`, etc.) to the user’s continuous session state. 
* **Reflection Injection:** The decision logic conditionally routes through standalone `reflection` nodes. This creates a breathing space in the survey. It behaves less like an evaluation and more like a structured psychological mirror, adjusting the friction of the feedback contextually.

## Trade-offs

1. **Lack of Nuance vs Reliability:**
   * **Trade-off:** Because the tree has fixed options, it forces the user into somewhat reductionist "buckets", potentially stripping the rich context of *why* they chose an option.
   * **Justification:** Ensuring a completely deterministic, non-hallucinated system prevents diagnostic drift. A user taking this same tool six months apart receives identically scaled outputs.

2. **Self-Report Bias vs. Action Detection:**
   * **Trade-off:** We rely entirely on the employee's self-evaluation. Entitled employees rarely self-diagnose as entitled; they diagnose themselves as "practical" or "fair."
   * **Justification:** The questions are phrased to sound like internal monologues ("What is your *internal* response?", "Your very first thought"). We avoid obviously negative framing to decrease defensive distortion.

## Potential Improvements

1. **Timed Delays:** Tying the UI (or CLI) to longer intentional pauses before the prompt options appear to bypass instinctual defensive-answering and force genuine "System 2" reflective thinking. 
2. **Context-Injection:** Future iterations could load Jira/GitHub metrics into the user session at startup to procedurally generate the text for the questions (e.g., dynamically referring to "Project Phoenix" instead of "a recent project"). 
3. **Heatmap Output:** Replacing the terminal summary string with a visual radar chart generated via terminal plotting, showing the user’s exact coordinate in the *Locus-Orientation-Radius* volume.
