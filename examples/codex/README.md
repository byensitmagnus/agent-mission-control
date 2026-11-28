# Optional Codex profile

The example uses the current host model for the lead and leaves child model
selection to Codex. A project can set a supported model explicitly when a
specific job needs it. Named roles keep their role-specific effort and
permission settings. The example caps concurrent children at three.

| Role | Effort | Responsibility |
|---|---|---|
| Researcher | Medium | Read-only investigation of a bounded question |
| Worker | Medium | Changes inside an assigned workspace |
| Verifier | Low | Compare an identified candidate with its check output |
| Reviewer | High | Independently check the final result against each criterion |

For a pre-publication candidate, give `mission_verifier` the artifact identity,
claims and existing check output. Use `mission_reviewer` or another capable,
independent reviewer for the final candidate.
Map domain tasks to existing project skills first. See [specialists and
workflow triggers](../../skills/agent-mission-control/references/specialists.md)
for the work buddy and host-owned schedules. The example installs no jobs.

Apply only wanted settings in a trusted project after comparing with existing
`.codex/config.toml` and `.codex/agents/*.toml`. Preserve unrelated settings and
roles. Installing the plugin does not apply this example or modify `AGENTS.md`.
No active/global configuration is changed by the builder. Native tool-level
model/effort overrides were exercised previously; automatic project-role loading
and permission enforcement remain NOT VERIFIED. Inspect the actual selected
model and permissions on a necessary real task before claiming activation.
