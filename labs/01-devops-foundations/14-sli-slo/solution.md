# Complete solution

```bash
cat > /home/user/reliability.yaml <<'EOF'
window: 30d
slis:
  availability:
    target: 99.9
  latency:
    percentile: p95
    target: 500ms
EOF
```
