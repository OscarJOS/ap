Authentication

POST /auth/signup → Create new user (email/Google OAuth), generate identifier, store in S3.

POST /auth/login → Return JWT token.

User Profile

GET /user/me → Return identifier + daily stats (from S3).

GET /user/{identifier} → Search by public identifier (scan S3 users folder).

Race Management

POST /race/join → Assign user to a random available individual race from today's hourly races, store assignment in S3.

GET /race/{individual_race_id} → Return results of an individual race (rankings, times, identifiers from S3).

Leaderboard

GET /leaderboard/daily → Return today’s leaderboard (aggregated from S3 races/leaderboards).

GET /leaderboard/{date} → Return leaderboard for a given day (from S3).

Sponsor Integration

GET /sponsors → Return current sponsor banners & prize info (static or from S3).