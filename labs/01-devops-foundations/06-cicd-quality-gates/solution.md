# Complete solution

```bash
cat > /home/user/pipeline-gates.yaml <<'EOF'
stages:
  - lint
  - unit-test
  - security-scan
  - build
  - deploy-staging
  - integration-test
  - approval
  - deploy-production
production_requires_approval: true
EOF
```

Verify the resulting state before submitting.
