# Lab Workflow

A Codex skill for academic lab assignments. It follows the handout, verifies the deliverables, and prepares a report grounded in the work that was completed.

[Русский](README.md) · [Installation](docs/installation.md) · [Examples (RU)](docs/examples.md) · [Changelog (RU)](CHANGELOG.md)

GPT-6.2 Sol High is recommended for the coordinator and used by a separate reviewer for full lab assignments. GPT-6.2 Sol Medium handles complex calculations and test design. [Model selection (RU)](skills/lab-workflow/references/model-routing.md)

## Quick start

```text
$lab-workflow Review the handout and the folder for lab 2. Complete my assigned variant in the specified application and prepare a report with screenshots.
```

## Workflow

| Stage | What the skill does |
| --- | --- |
| Handout | Identify the assigned variant, required operations, and deliverables. |
| Execution | Use the specified software or guide the user through the required steps. |
| Report | Check that claims and illustrations match the work performed. |
| Delivery | Verify the final files that will be handed in. |

The optional DOCX checker uses Python. The main workflow depends on the handout and the available course software.

## Package contents

- [Skill instructions (RU)](skills/lab-workflow/SKILL.md)
- [Guided work in an application (RU)](skills/lab-workflow/references/guided-app-work.md)
- [Implementation guidance (RU)](skills/lab-workflow/references/implementation.md)
- [Reporting and delivery (RU)](skills/lab-workflow/references/report-and-delivery.md)
- [Final checks (RU)](skills/lab-workflow/references/final-checks.md)
- [Structural DOCX checker (RU)](skills/lab-workflow/scripts/check_docx.py)
- [Package validation (RU)](docs/validation.md)
