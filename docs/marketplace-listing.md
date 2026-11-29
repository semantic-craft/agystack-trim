# agystack-trim Marketplace Listing

This document defines the official catalog metadata, presentation copy, and developer guidance for the Antigravity Plugins Marketplace.

## Marketplace Card Overview

- **Plugin Name:** `agystack-trim`
- **Display Name:** `agystack-trim`
- **Version:** `0.17.0`
- **Category:** Developer Tools / Agentic Engineering
- **Upstream Author:** Joel Taroreh (`jtaroreh/agystack`, built on Lauren Tan's `pstack`)
- **Repository:** https://github.com/semantic-craft/agystack-trim
- **License:** MIT
- **Logo:** `assets/logo.png` (512x512 PNG from upstream pstack)

## Description

1x quota-saving fork of Joel Taroreh's agystack (built on Lauren Tan's pstack) for Google Antigravity: poteto-mode, playbooks, built-in 1x subagents, adversarial reviews, and cloud swarms.

## Suggested Prompts

1. `/agystack plan and implement this feature`
2. `/interrogate this implementation with multi-model adversarial reviews`
3. `/create-verification-skill for this project`

## Key Capabilities

- **Twenty-Three Rigorous Playbooks:** Structured procedural engines for bug fixes, performance investigations, refactoring, autonomous loops, and stacked shipping.
- **Twenty-Four Anti-Slop Principles:** Invariant rules that prevent speculative code, enforce domain data models, and mandate real-world runtime verification.
- **Subagent Context Isolation (1x Quota):** Guard coordinator chat context windows with Orchestrator-aware thresholds, delegating large (`> 200` lines) or multi-module changes to Antigravity's built-in 1x subagents (`TypeName: "self"` and `"research"`).
- **Google Cloud Run Swarms (`/cloud-swarm`):** Scale beyond local machine concurrency with serverless container fleets executing parallel parameter sweeps and candidate patches.
- **Multi-Model Adversarial Interrogation (`/interrogate`):** Dispatch concurrent reviewer panels across distinct model tiers to challenge diffs before merge.
- **Native Antigravity Artifacts:** Structured deliverables (`implementation_plan.md`, `walkthrough.md`, `<topic>_report.md`) rendered directly in the IDE canvas.

## Installation

### Via Antigravity CLI
```bash
agy plugin install agystack-trim
```

### Via Antigravity App
1. Open the left sidebar and navigate to **Customizations**.
2. Select the **Marketplace** tab.
3. Search for `agystack-trim` and click **Install**.

### Via Agent Prompt
```text
install this antigravity plugin for me: https://github.com/semantic-craft/agystack-trim
```

## Validation & Verification

Before publishing or upgrading the plugin bundle, verify strict compliance:

```bash
# Strict manifest and directory validation
agy plugin validate . --strict

# Automated test suite
pytest tests/
```
