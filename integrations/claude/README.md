# Claude Integration

The canonical library is platform-neutral. This folder provides adaptation guidance, not a guarantee of compatibility with every Claude product or version.

1. Review current Claude Code and Skills documentation before deployment.
2. Map canonical Skill folders to the supported Skills location and validate frontmatter requirements.
3. Adapt Commands to the target project's supported conventions.
4. Implement Agent routing only through supported runtime mechanisms.
5. Keep platform-specific configuration outside canonical Skills wherever possible.
6. Test representative workflows, including handoffs, file access, permissions, and failure handling.

Keep `source_archive/` as the audit source. Do not overwrite canonical content with platform-specific variants. Revalidate after material runtime or repository changes.
