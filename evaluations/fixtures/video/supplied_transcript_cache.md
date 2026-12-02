# Video Transcript Fixture: Virtual Memory Page Tables

- `[00:00]` Today we cover why programs use virtual addresses instead of raw physical RAM addresses.
- `[00:35]` Without virtual memory, two running processes could overwrite each other's memory or run out of contiguous physical RAM.
- `[01:10]` The OS splits virtual memory into fixed-size **pages** (e.g., 4 KB) and physical RAM into equal-size **frames**.
- `[01:45]` A per-process **page table** maps each virtual page number (VPN) to a physical frame number (PFN) plus permission bits (valid, read/write).
- `[02:15]` Note: the slides showed a multi-level page table diagram briefly at `[02:10]`, which is not further explained in this excerpt.
