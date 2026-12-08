# Complete solution

```bash
cat > /home/user/rollback.yaml <<'EOF'
triggers:
  - error-rate-above-5-percent
  - p95-latency-above-500ms
action: restore-previous-version
verification: smoke-test
EOF
```
