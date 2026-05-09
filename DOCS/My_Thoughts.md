<!-- PRESERVATION RULE: Never delete or replace content. Append or annotate only. -->

# My_Thoughts — Intelliprompt

## Decisions

- **Stdlib-only HTTP** avoids PyPI coupling and keeps SBOM trivial for a hobby utility.
- **Tkinter + uv** favors a predictable Windows path (`python.exe` bundles tk on official installers).
- **Plain JSON key storage** prioritizes simplicity; users who need stronger secrecy should use OS
  tooling or omit **Save key** and paste per session.

[AMENDED 2026-05-08]: Notes for release **0.1.0**.
