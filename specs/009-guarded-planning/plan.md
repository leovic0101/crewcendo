# Release plan

1. Verify the installed 2.1.2 controller and preserve its workspace image. Build a fresh internal directory with isolated Python, read-only files and exact workspace fingerprints.
2. Use the existing guarded role selection and ForgeMind sources. Treat all model replies as advisory data. Save one package per invocation. Check source drift before publishing.
3. Run the VS Code task, compare the journal with output files and replay any observed defect against the corrected package generator.
4. Only after the planning task works, add a bounded verification path. Use immutable original evidence, no project writes and a separate review result. Keep rollback images.
