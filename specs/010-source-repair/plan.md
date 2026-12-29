# M0-03 repair plan

- Snapshot the workspace and verify all existing tests on a separate development copy.
- Give Probe the actual implementation, examples of both input formats and the original requirement language. Capture the exact prompt before inference. Its only permitted operation is a proposed text substitution on a synthetic copy.
- Require the baseline to pass and the mutation to expose a failing assertion. Hand that evidence to Forge. Keep the replacement inert until source review.
- Pin the exact reviewed module and regression. Replay on the original and candidate and run the full development suite. Send both versions and evidence to Sentinel under a separate role with no earlier chat or model opinions.
- Retain human acceptance as a distinct decision. The printer, Guardian, runtime and deployment are outside scope.
