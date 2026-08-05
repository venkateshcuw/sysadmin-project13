Project 13 Normal Tier
Venkatesh Avanigadda

This is my pipeline project for a small school helpdesk policy assistant.

Files:
bot/assistant.py - small RAG style assistant
docs/ - fixed policy text used as context
cases/grounding_cases.json - 9 fixed eval questions
checks/eval_gate.py - groundedness gate
checks/error_budget.py - simple error budget helper
checks/psi.py - drift helper from the starter idea
tests/ - unit tests
.github/workflows/ci.yml - GitHub Actions pipeline
settings.json - model pin and eval score
agent-log.txt - AI help and human checks
REPORT.docx - final report

The CI order is build/install, lint, unit tests, secret scan, and then eval gate.
The pinned model is gpt-4o-mini.
The minimum grounded score is 0.88.
