# Solution approach

1. Create `/home/user/pipeline-gates.yaml`.
2. Define stages in this order: lint, unit-test, security-scan, build, deploy-staging, integration-test, approval, deploy-production.
3. Set `production_requires_approval: true`.
