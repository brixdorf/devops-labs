# Schedule a Systemd Timer

## Scenario

linux

## Tasks

1. Create `cleanup.service` and `cleanup.timer` in the simulated systemd tree.
2. The service must run `/usr/local/bin/cleanup`.
3. The timer must use `OnCalendar=daily`, `Persistent=true`, and target `timers.target`.

## Expected outcome

All automated checks pass. Do not modify unrelated files.
