# Gemini Integration

The canonical library is platform-neutral. This folder documents an adaptation approach, not guaranteed compatibility with every Gemini product, CLI, or extension version.

1. Identify the exact Gemini runtime and version.
2. Review current documentation for supported extensions, Skills, tools, and command conventions.
3. Map canonical domains and workflows to supported structures.
4. Adapt invocation syntax and metadata without changing canonical methods.
5. Implement state, permissions, and agent coordination only where supported.
6. Test representative workflows and record limitations.

Original Gemini extension files are retained in `source_archive/`. Do not treat archived configuration as current without validation.
