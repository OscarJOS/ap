Purpose
Define the scope, features, and constraints of the Cloud Latency League MVP.

Goals
Provide a fun, free-to-enter sweepstakes experience.
Ensure privacy-first user experience.
Keep infrastructure costs low.
Remain legally compliant (sweepstakes vs. gambling).

Scope
In scope (MVP):
Daily 10x10 race simulation using AWS Lambda latency.
User registration & anonymous identifier assignment.
Public leaderboard + race dashboard.
Private user profile with personalized stats.
Sponsor integration (basic banners or prize listings).

Out of scope (future releases):
Premium subscriptions.
Multi-region expansion (beyond initial 3 AWS regions).
Gamified avatars & social sharing.

Assumptions
MVP will support ~1,000 users total initially.
Single language (English) for launch.
Web-only (mobile web responsive, no native apps).
Daily races: 10 races/day, each with 10 individual races (100 individual races/day, ~400 Lambda invocations if using existing 4-Lambda chains).

Constraints
GDPR/CCPA compliance (anonymized IDs, no PII in public views).
Costs must remain under $20/month for infrastructure (using S3 for storage, no DynamoDB).
No autoscaling; fixed Lambda concurrency (e.g., 10) to control expenses.
Sweepstakes compliance requires "no purchase necessary" terms.