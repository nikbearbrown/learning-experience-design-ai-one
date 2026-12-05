# Prototype both response routes

The designer replaces an image-only answer with a text route. A reviewer can reach it by keyboard. Good. The text says “tag unchecked” while the paper version says “tag missing.” The route is now reachable and the two tasks no longer match.

Make a low-fidelity prototype before building a platform. In our [mini-module](../module/README.md), the same case card is read from the screen or on paper. Both require open Route and Reason fields. The screen route uses a plain text editor with a local facilitator handoff, not a custom widget. The print route uses the same wording and two open fields. The design is testable without claiming any particular platform is accessible.

Compare four properties independently:

1. **Access:** Can the participant reach the full prompt and the answer mechanism using the specified interaction?
2. **Task integrity:** Do both routes present the same known facts in the same order, with the same reference and no extra hint?
3. **Recovery:** If Reason is blank, can the participant complete it without losing the existing route answer?
4. **Scoring:** If the two routes receive identical reasoning, does the same rubric yield the same decision?

Use procedural feedback such as “Reason is blank. State the rule condition you used.” Don't ask “Did you forget that the tag is missing?” That fixes the assessment answer, not the submission. If a correction changes what the learner could know about the task, mark the original attempt as noncomparable and offer a fresh equivalent case.

For a future web implementation, W3C distinguishes [keyboard operability](https://www.w3.org/WAI/WCAG22/Understanding/keyboard.html) from [identification of input errors in text](https://www.w3.org/WAI/WCAG22/Understanding/error-identification.html). These are specific checks within a broader standard, not a conformance ruling. A paper walkthrough can't test focus order, assistive technology, announcements, retained answers or actual submission state.

**Try:** Swap known tag status for unknown on just one route. Ask a peer to locate the discrepancy before solving the task. Then check whether making a particular case reachable also made it appropriately assessable.

[Next: Measure the pilot](04-measure-the-pilot.md)
