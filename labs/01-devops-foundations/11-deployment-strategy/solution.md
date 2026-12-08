# Complete solution

```bash
cat > /home/user/deployment.yaml <<'EOF'
strategy: blue-green
steps:
  - health-check
  - traffic-switch
  - rollback
EOF
```
