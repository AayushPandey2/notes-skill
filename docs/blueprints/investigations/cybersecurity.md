# Cybersecurity Investigation Profile

Inherits shared structure, YAML, navigation, shared-foundation A–G deduplication, and 3-attribute integrity rules from [experimental-lab.md](../../procedures/authoring/experimental-lab.md), and enforces [security-education.md](../../procedures/safety/security-education.md).

## Applicability & Shared Threat Boundary
Applies to security engineering, defensive controls, cryptography usage, and AI security. Define the protected asset, intended security property, trust boundary, and isolated training environment (*OWASP Juice Shop*, *PortSwigger Web Security Academy*, *OWASP WSTG*, or synthetic training examples—never real targets).

## Practical Realizations
1. **Bounded Mechanism Demonstration:** Synthetic, non-weaponized illustration of why the vulnerability occurs (e.g., unsafe query concatenation vs. structural binding).
2. **Defensive Implementation:** Implement the secure control (e.g., parameterized SQL, contextual output encoding, least-privilege IAM, constant-time check) and state what residual risks it does **not** fix.
3. **Authorized Validation Criteria:** Defensive test cases and assertions verifying the intended security property, boundary cases, and state transitions in an isolated environment.
4. **Detection, Remediation & Independent Practice:** Log/telemetry debugging signals detecting misuse or misconfiguration, safe remediation steps, and coverage-driven **Independent Exercises** (`> [!hint]-` / `> [!success]-`).

## Specialized Walkthrough & Verification
Honor requested stacks without unsolicited languages, distinguish **intended security properties, static review evidence, and actual runtime test criteria**—never claim static Markdown review proved runtime security. When safe offline code verification runs in an isolated temporary scratch directory (never attacking real hosts/networks), record `code_execution: verified_scratch`; otherwise apply **`Source and static review only; not compiled or executed here.`** from `experimental-lab.md`.

## Controlled Defensive Scenario Design
Map objectives to authorized isolated/offline environments, system behavior, architectural trust boundaries, protocol traces, log interpretation, secure configuration and defensive implementation as appropriate. Teach prerequisites/setup, expected behavior, investigation method and reasons for each defensive decision before commands. Use synthetic local fixtures or supplied evidence, diagnose failures, compare mitigation alternatives and security/usability trade-offs, and provide concrete verification criteria. No live-target activity or claims of observed security outcomes from static configuration review. Existing authorization and safety policies remain binding; disclose unavailable tools and untested mitigations.
