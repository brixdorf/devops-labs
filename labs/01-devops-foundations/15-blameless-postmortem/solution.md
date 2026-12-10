# Complete solution

```bash
cat > /home/user/postmortem.md <<'EOF'
# Impact
API unavailable for 12 minutes.
# Timeline
Deployment at 10:00; recovery at 10:12.
# Root Cause
An incompatible configuration reached production.
# Contributing Factors
The pipeline lacked configuration validation.
# Resolution
The previous configuration was restored.
# Action Items
- [ ] platform: add configuration validation
- [ ] service-team: add rollback smoke test
EOF
```
