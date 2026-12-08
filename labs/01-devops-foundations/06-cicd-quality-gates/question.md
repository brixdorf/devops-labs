# Design CI/CD Quality Gates

## Scenario

A service must not reach production unless automated checks and approval requirements are explicit.

## Tasks

1. Create `/home/user/pipeline-gates.yaml`.
2. Define stages in this order: lint, unit-test, security-scan, build, deploy-staging, integration-test, approval, deploy-production.
3. Set `production_requires_approval: true`.

## Expected outcome

All checks pass. Use standard Linux tools and preserve any unrelated files.
