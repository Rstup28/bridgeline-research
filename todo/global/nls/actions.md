# Action items: Global: nls

See [todo/README.md](../../README.md) for how this folder is organised.

## TD-0035 Confirm NLS's interest rate equals the PFA's APR on every live loan

```yaml
owner: Claude
status: open
for: [BR-0078]
kind: research
```

BR-0062's calculation uses the PFA's APR, and NLS's schedule is built from the rate on the NLS loan. For each live
loan compare the signed proposal's APR (ipf-portal `pricing_proposals`) with the NLS loan's rate, and the PFA's
first due date and term with NLS's. Any difference is listed before the first return premium is posted.
