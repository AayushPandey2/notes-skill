# Subject Theory Blueprint: Computer Networking

## Purpose

Teach Computer Networking as **layered protocol responsibilities, transport-specific state models, encapsulation, addressing, and diagnostic reasoning** rather than isolated acronym lists or generalizing TCP to every transport.

## Core Theory Obligations

1. **Layered Encapsulation & Addressing:** Trace how application payloads are framed through transport, network (IPv4/IPv6, CIDR, longest-prefix routing, NAT), and link (MAC/ARP/switching, wireless CSMA/CA & interference differences) layers, distinguishing port, IP, and link-layer addresses.
2. **Protocol-Specific Transport Guarantees:** Contrast **TCP** (byte-stream, connection state, seq/ack, sliding window, loss/congestion control), **UDP** (unreliable datagrams, minimal framing, application-level reliability), and **QUIC** (UDP-based multiplexed streams without TCP head-of-line blocking, integrated TLS 1.3)—never generalizing one protocol's behavior across all transports.
3. **Latency, Bandwidth & Path Dynamics:** Distinguish propagation delay, transmission delay, queueing delay, bandwidth-delay product, and packet loss.
4. **Application & Security Protocols:** Explain DNS resolution/caching/TTL, HTTP/1.1 vs. HTTP/2 vs. HTTP/3, and TLS handshake trust/certificate/encryption guarantees.
5. **Layered Failure & Diagnosis:** Trace packet loss, reordering, duplicate ACKs, asymmetric routing, MTU fragmentation, wireless drops, and DNS/TLS failures systematically across layers.
6. **Beginner Progression, Visuals & Practice:** Follow [programming.md](programming.md) domain adaptability (no fixed code-to-theory percentage): close binary/bitmask/socket prerequisites before calculations, introduce protocol header/CIDR notation and diagnostic command syntax (`ping`, `traceroute`, `tcpdump`/`ss`) cleanly before multi-step troubleshooting, open protocol mechanics with a concrete end-to-end packet journey, include inline misconception contrasts and 5-part troubleshooting errors, pair encapsulation, handshakes, and congestion windows with concise native Obsidian `mermaid` sequence/flow diagrams, supplied raster figures, or verified web-sourced raster protocol diagrams (`PNG`/`JPEG`/`WebP`) per [representations.md](../../procedures/authoring/representations.md) or step-by-step sequence tables, and work one complete numerical or packet-trace example (CIDR subnetting, BDP, or seq/ack recovery) before an independent fault-diagnosis prompt.
