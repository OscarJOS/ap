S3 Bucket Structure (fourkings bucket, cost-effective alternative to DynamoDB)

Users Folder: s3://fourkings/users/
- File: {user_id}.json
  - Content: {"user_id": "uuid", "email": "user@example.com", "identifier": "SwiftPacket123", "created_at": "ISO8601"}

Races Folder: s3://fourkings/races/
- File: {individual_race_id}/{user_id}.json (e.g., race-2025-09-22-01/user-uuid.json)
  - Content: {"individual_race_id": "string", "user_id": "uuid", "lambda_time": 1.23, "rank": 5, "points_awarded": 4, "created_at": "ISO8601"}

Leaderboard Folder: s3://fourkings/leaderboards/
- File: {date}.json (e.g., 2025-09-22.json)
  - Content: [{"user_id": "uuid", "identifier": "SwiftPacket123", "total_points": 50, "rank": 1}, ...] (aggregated daily)
