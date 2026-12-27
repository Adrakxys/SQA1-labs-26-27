Release 1.0 - 27/12/2026
Currently the application is not ready for release, however is very close to being ready as the number of issues is very minimal. In order to be ready for release, current tests must be expanded to successfully report any open issues. These open issues then need to be closed, and a new round of mutation, formatting, and security checks must be run.

Evidence:
Mutation score: 100%
Tests: 100%
Scans: Grade A
CI Gate: Passing

Blocking Evidence:
Open issues #1 - Number of places display goes down by 1 regardless of party size in booking, #2 - Users can have multiple bookings of the same event, #3 - Users can book events in the past

Residual risks:
Open issues do not compromise app security, however allow invalid bookings that can prevent users signing up for events, or allow them to sign up for past/full events.

Limits of evidence: Tests at 100% while there is open issues shows clear gaps.