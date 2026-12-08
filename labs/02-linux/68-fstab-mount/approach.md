# Solution approach

1. Append `UUID=DATA-123 /data ext4 defaults,nofail 0 2` to the supplied fstab exactly once.
2. Create the simulated mount point `/home/user/sandbox-root/data`.
