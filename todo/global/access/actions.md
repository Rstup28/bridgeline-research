# Action items: Global: access

See [todo/README.md](../../README.md) for how this folder is organised.

## TD-0030 Tripp: give Claude cloud sessions read-only access to NLS production

```yaml
owner: Tripp
status: open
for: [LA-0035, LA-0053, LA-0052]
```

The workflow maps and audits need each loan's NLS transaction and status history: the only record of
work posted by hand in NLS. The cloud environment holds NLS credentials, but the `nls-prod` skill's
scripts are not installed there, so nothing can read NLS production. Install the skill's scripts (or an
equivalent read-only client) in the environment, confirm the credentials are production's, and keep the
production client free of any write command. Production has limited seats: the client must release its
token when done. Until then, the daily NLS snapshots in Supabase (`nls_loan_history`) stand in.
