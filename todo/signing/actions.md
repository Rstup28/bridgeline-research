# Action items: Signing

See [todo/README.md](../README.md) for how this folder is organised.

## TD-0003 Update the PFA if WBD says its wording does not state a post-maturity rate

```yaml
owner: Tripp
status: open
for: [OQ-0012, BR-0011]
after: [TD-0002]
```

Pipkin's January redline suggested "not to exceed 18% per annum".

## TD-0014 Development: block county mutual policies at pricing

```yaml
owner: development
status: open
for: [BR-0071, LA-0051]
```

Rewritten 2026-12-14 (Tripp: agreed). BR-0071 replaces settled A1: we do not finance county mutual
policies, so no written authorizations, release-gate check or NOPFA addressing are needed. Build: a
county-mutual flag on `carriers` and a block at extraction or pricing when a matched carrier is a Texas
county mutual (LA-0051). OQ-0001 stays open; LA-0051 is provisional on it.

## TD-0023 Development: the day-30 void-and-reprice queue

```yaml
owner: development
status: open
for: [BR-0046, LA-0042]
```

PFAs not both signed and down-paid 30 days after being sent go to an approval queue; approving voids
through the existing path and sends the deal back to pricing. The warning points wait for the PFA
eligibility workstream (TD-0025).

## TD-0025 Tripp: the PFA eligibility workstream (signature and down-payment deadlines tied to the policy start date)

```yaml
owner: Tripp
status: open
for: [OQ-0020, BR-0047]
```

Separate workstream. Answers OQ-0020 and sets DEC-0012, DEC-0014 and DEC-0015.

## TD-0026 Development: block Texas Medical Liability JUA and Texas Automobile Insurance Plan policies at pricing

```yaml
owner: development
status: open
for: [BR-0041, LA-0044, BR-0056, LA-0045]
```

Flag the Texas Medical Liability Insurance Underwriting Association and the Texas Automobile Insurance
Plan Association in `carriers` and refuse a matched policy at pricing with a plain message to the agent.

## TD-0027 Development: print every PFA figure at 10 pt or larger and make the finance charge and APR stand out

```yaml
owner: development
status: open
for: [FORM-TX-PFA-LAYOUT, TX-Q-0038]
```

In `ipfa-pdf.service.ts`:
- **Figures.** Raise box A, B and C values (9 pt), the first payment date (8 pt) and the schedule of
  policies figures (7 pt) to at least 10 pt (651.153(c)).
- **Titles.** Print the FINANCE CHARGE and ANNUAL PERCENTAGE RATE box titles larger or heavier than the
  other two (651.153(b)).

No wording changes, so counsel's confirmation stands.

## TD-0028 Tripp: items for the next PFA revision with counsel

```yaml
owner: Tripp
status: open
for: [FORM-TX-PFA, BR-0020, BR-0036]
after: [TD-0002]
```

1. **NSF fee.** Drop the $30 NSF fee for Texas (BR-0020).
2. **Partner description.** A neutral description of a partner that is not a wholesale broker (an MGA).
3. **Post-maturity rate.** The post-maturity rate wording, if TD-0002 says so (TD-0003).
