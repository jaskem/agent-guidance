# Delegation

Use this when authorized work could benefit from parallel execution or a separate review. A role supplies specialist criteria, a skill supplies a method, and an agent executes work; none implies a standing team.

## 1. Choose useful separation

Keep small or tightly coupled work with one agent. Delegate only a bounded task that can proceed independently or provide materially different verification. Keep the next blocking decision and final integration with the parent. Check host capability and active authorization; worker tools and permissions must not be assumed from the parent's access. Reuse existing authorization rather than asking again merely because work is delegated. A temporary worker does not authorize persistent agents, schedules or extra service access.

Finish with a concrete benefit and separable result, or continue without delegation. Risk and useful independence matter more than task size or a fixed reviewer count.

Choose early and reconsider when a blocker clears or scope changes. A single worker can provide a separate review. Use a swarm when several independent contributions can advance the same outcome and the benefit outweighs coordination and integration. With no worker support, follow dependencies locally and state any missing independent evidence.

### Multidisciplinary decisions

When a choice crosses disciplines, the lead names the decision owner, affected milestone and constraint that could change the choice. Use the product, technical and quality responsibilities in [project task decisions](work-cycle.md#project-task-decisions). Add only perspectives with a distinct risk, such as accessibility for an interaction, privacy for data retention or operations for recovery. The delivery lead checks dependencies and capacity. One person may cover several perspectives. Match assignments to actual skills, authority and availability.

Ask each contributor for a recommendation, evidence, the strongest objection to their own position and what would change it. Collect independent judgments before sharing conclusions. Send a disputed assumption to the affected specialists for a focused correction or alternative when that could change the decision. Do not manufacture disagreement or imply consultation that never happened.

The lead tests the competing claims against the same case. Record the choice, decisive evidence, material unresolved objection and trigger for reconsideration at the owning decision or ticket. Return the decision to affected contributors with the work or checks it changes. Escalate only a tradeoff outside delegated scope to its owner. Keep unrelated work moving.

### Bounded swarms

1. **Share the goal.** The lead identifies one remaining gap and the observation that will prove it closed. In the existing plan or working context, connect each contribution to its next user or decision, dependencies, owner and evidence. No separate board is needed.
2. **Distribute ready work.** Start the smallest useful set of independent contributions within available capacity and authority. Prioritize work that unblocks integration. Workers can propose a next item. They may take it directly only within their assigned scope and resource boundaries using an existing exclusive claim. Otherwise the lead assigns it before work starts. Leave spare capacity idle rather than duplicate work.
3. **Share decisive findings immediately.** Return the fact, source revision and affected dependency to the lead as soon as another contribution could change. The lead relays only relevant changes to affected workers. Keep blind reviews independent. On a finding, blocker, handoff or changed requirement, recheck readiness against the current source, stop superseded work and release newly ready work without waiting for unrelated results. Confirm a writer has stopped before reallocating its resource.
4. **Converge on the actual result.** Integrate compatible contributions as dependencies clear. Use [multidisciplinary decisions](#multidisciplinary-decisions) for disputed tradeoffs. Resolve factual differences against the current source and acceptance condition. Another round needs a specific unmet condition and a contribution that can change the outcome. Otherwise finish with combined evidence or identify the blocker and its owner. Apply the integration checks below even when all workers report success.

For example, if the reader shows that an export already lacks a field, stop a speculative display rewrite. Check the producer on the current revision, then verify the exported field through the real reader. Keep unrelated valid evidence.

## 2. Assign an explicit boundary

Give each worker the minimum relevant source material and a compact assignment:

- desired result and acceptance evidence;
- for project work, the parent gap, applicable decisions, intended use and stopping condition from [project task decisions](work-cycle.md#project-task-decisions) when available;
- exact baseline or source/object references, relevant instructions and decisions;
- scope, exclusions and allowed actions;
- owned files, branch/worktree or external object IDs, and whether access is read-only;
- dependencies, expected output and the condition for stopping or returning a blocker.

The parent can pass already verified context with its source, revision/version and observation time. Workers read missing or materially changed context; they need not repeat a whole workspace scan. Do not pass expected findings to an independent reviewer: provide raw requirements, source, diff and artifacts instead.

Assign one writer to a shared resource at a time. Files, branches, task records, document pages, browser tabs and desktops can all collide. Separate code worktrees when appropriate; a separate worktree does not isolate an external page or desktop. Prefer read-only work if ownership cannot be separated. Use existing claims/locks where supported; an assignment is not an enforced lock.

For visual work, assign one live-surface operator. Other agents can independently inspect the same captured evidence, requirements or source without competing for desktop/browser input. Pass the target build and evidence limits with captures; an image reviewer cannot infer unobserved interactions. Keep final external writes and status reconciliation with the designated integrating owner unless explicitly delegated.

Finish when the worker can identify what it may change, what it must preserve and what result to return. A worker may delegate further only if authorized, within the same scope and resource ownership; it reports the resulting task tree to its parent rather than expanding work silently.

## 3. Coordinate changes and interruptions

Continue independent parent work while workers run. Use bounded waits and meaningful progress reports rather than repeated polling. Re-scope or stop an affected worker when requirements, dependencies or shared state change. Verify that an interrupted writer has stopped before another writer takes ownership.

A stalled or failed worker returns established results, partial changes, uncertain operations and the first blocked step. Recover durable evidence before repeating work. For an uncertain write, inspect the exact target before retrying; use the existing interruption-recovery procedure when available. Do not infer failure from a missing final message or success from a worker's status alone.

Finish when every worker result is returned, deliberately stopped or explicitly unresolved. Do not conceal abandoned work behind a completed parent status.

## 4. Integrate and verify

Require a concise return: result, exact source/revision, changed objects, checks actually run, material findings and remaining uncertainty. The parent inspects relevant diffs or saved targets, resolves conflicting findings against the authoritative requirements, and checks the combined result at its current revision. Earlier tests or reviews do not cover later changes automatically.

Distinguish self-review, another agent with shared context, and a reviewer with fresh task-local context. Separate requirements and quality assessments when relevant; neither a different role name nor loading another skill proves independence.

For project work the lead checks the returned contribution against the parent gap on the integrated path. Reuse valid findings, redirect unrelated follow-ups and leave any unmet parent condition visible.

Choose one owner for final task status, integration actions and user-facing delivery. Verify uncertain saves, merges or publication at their actual destination. Report only observed completion, leaving unresolved worker effects explicit. A delegated report is evidence input; the parent remains accountable for final claims.
