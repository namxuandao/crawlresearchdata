# AGV3 Response Masking Rules

## 1) Purpose
Define safe output and logging behavior when handling potentially sensitive data in AGV3 workflows.

## 2) Data classes
### High sensitivity
- contact email addresses
- direct payout values tied to partner identity
- raw email bodies from missing-field communication
- internal marker values that reveal private review behavior

### Medium sensitivity
- advertiser links with tracking parameters
- risk and compliance notes containing partner-specific context

### Low sensitivity
- public tab names
- non-sensitive routing states
- aggregate metrics

## 3) Masking rules
- Email:
  - show as `u***@domain.com`
- URLs with query params:
  - keep host/path, mask query values
- Free-text responses from email parsing:
  - keep semantic summary, remove exact personal strings
- Internal IDs:
  - expose only required tracing id (`run_id`, `source_key`)

## 4) Logging policy
- Never log raw full email bodies.
- Never log sensitive fields in plain debug logs.
- Use structured log fields with masked values.
- Keep original sensitive payloads only in controlled secure storage.

## 5) API response policy
- Default: return sanitized fields only.
- Detailed sensitive payload requires explicit privileged scope.
- Add `masked=true` marker in response metadata when masking is applied.

## 6) Error handling policy
- Error responses must not leak raw payload fragments.
- Use reason codes and correlation ids instead of raw sensitive context.

## 7) Verification checklist
Before release:
1. sample logs checked for leakage
2. sample API responses checked for leakage
3. masking unit tests pass
4. privileged-path access control verified
