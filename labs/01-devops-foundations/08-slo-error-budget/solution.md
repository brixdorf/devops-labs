# Complete solution

```bash
cat > /home/user/slo.env <<'EOF'
SLO_PERCENT=99.9
WINDOW_DAYS=30
ERROR_BUDGET_MINUTES=43.2
POLICY=freeze-risky-releases-when-exhausted
EOF
```

Verify the resulting state before submitting.
