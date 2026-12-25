# Check a changed method

Use raw tasks, inputs and outputs to exercise the method's intended result. Compare an unchanged baseline when it is important to know whether the new wording contributes anything. A plausible improvement is not demonstrated merely because the new run succeeds.

Include a normal request, a request outside the skill's scope and a missing-input or inaccessible-tool case. For selection changes, include nearby skills with similar names and a simple chat that needs no full workflow. Check whether existing consent, task ownership and product acceptance survive the route.

Reconcile the full active catalog with the canonical routing entries, actual packages and accepted invocation policies. Exercise content, phase and timing separately in composed requests, including standalone documents/data, a requested external mutation and actual future scheduling. A metadata/link check proves discoverability structure; inspect fresh task-local selections and loaded methods before claiming behavioral coverage. Keep raw requests separate from expected outcomes so evaluators cannot infer the intended route from the answer key.

For substantial changes, assign a fresh task-local agent the skill plus a realistic request and raw artifacts. Do not provide the intended answer, suspected defect or prior analysis. Distinguish a true fresh-context run from an agent inheriting the author's diagnosis. Observe the returned result and evidence; a worker saying “passed” is insufficient.

Check autonomous delegation without requiring a user to say “use subagents”: a useful independent task should receive a bounded assignment; a tightly coupled trivial task should not acquire a ceremonial team. Check missing agent capability and shared-object ownership as separate cases.

Use mechanical checks for catalog/package equality, complete local references and invocation metadata; use reasoning cases for behavior. Do not install a vendor's untested floor-check script as if it already enforced the project's requirements. Keep a concrete recurrence case at the existing feedback owner, not a new permanent audit process.

For the software acceptance decisions in agent-guidance, run the source repository's `python tools/check_behavior.py --live old/SKILL.md new/SKILL.md` when live model calls are authorized. The local client needs a working session. Alternatively supply each method and `tests/behavior/request.txt` separately to fresh agents, then run `python tools/check_behavior.py old.json new.json`. A failing candidate exits nonzero. The six cases measure decisions only. Exercise the real interface separately for action claims. The ordinary offline unit suite tests the scorer without making model calls.
