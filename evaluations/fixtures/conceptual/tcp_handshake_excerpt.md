# Source Excerpt: TCP Three-Way Handshake and Flow Control

A TCP connection initializes bidirectional sequence numbers through a three-way handshake: (1) the client sends `SYN` with initial sequence number `ISN_c`, (2) the server replies `SYN-ACK` acknowledging `ISN_c + 1` and advertising `ISN_s`, and (3) the client sends `ACK` for `ISN_s + 1`.

Each segment carries a `Window` field advertising the receiver's available buffer space in bytes (`rwnd`), preventing a fast sender from overflowing the receiver buffer.
