# Reusable AI Skills and Working Methods

## Summary

Alongside project work, I created reusable assistant skills that encode repeatable engineering workflows. These skills are not just prompt snippets. They define how an AI assistant should inspect context, plan tools, apply safety checks, validate outputs, and communicate results.

## Skill Areas

| Skill Area | Purpose |
|---|---|
| ChatGPT Apps | Scaffold and review MCP + widget-based app development |
| Enterprise MCP deployment | Move local MCP prototypes into cloud-ready connector structures |
| BigQuery guardrails | Generate and review safe, cost-aware GoogleSQL workflows |
| Commerce REST diagnostics | Investigate operational API questions through read-only diagnostics |

## Design Principles

- Start from current documentation and existing repo conventions.
- Prefer read-only operations unless mutation is explicitly requested.
- Keep credentials and environment details outside the repository.
- Use structured outputs whenever AI or downstream tools need reliability.
- Validate before presenting work as complete.
- Explain assumptions, blockers, and residual risk clearly.

## Why Skills Matter

Reusable skills make AI-assisted development more consistent. They reduce repeated decision-making, preserve good engineering habits, and make complex workflows easier to hand off or repeat.

```mermaid
flowchart LR
    Experience["Project Experience"] --> Pattern["Reusable Pattern"]
    Pattern --> Skill["Assistant Skill"]
    Skill --> Delivery["Faster and Safer Delivery"]
    Delivery --> Learning["Improved Process"]
    Learning --> Pattern
```

## Portfolio Value

These skills show how I think about AI engineering: not only using models, but designing the process around them so that results are safer, clearer, and more production-ready.

