# Complete solution

```bash
cat > /home/user/value-stream.md <<'EOF'
Plan | unclear acceptance criteria
Code | review queue
Build | slow dependency downloads
Test | 45 minute regression queue
Release | manual approval wait
Deploy | change window delay
Operate | handoff delay
Monitor | alert triage delay
Bottleneck: Test
EOF
```

Verify the resulting state before submitting.
