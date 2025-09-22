 [User Browser]
       |  (HTTPS)
       v
  [Frontend: React + Tailwind (AWS Amplify Hosting)]
       |
       | REST API calls
       v
  [Backend: AWS Lambda]
       |--- Run race simulations (latency-based)
       |--- Store results
       v
  [Storage: AWS S3 (JSON files for users, races, leaderboards)]
       |
       v
  [Leaderboard & Race Results API]
       |
       v
  [CloudWatch + Logging]


Frontend: React + Tailwind on Amplify.

Auth: AWS Cognito (OAuth2, email login).

Backend: AWS Lambdas simulate races and manage data in S3.

Storage: S3 buckets for cost-effective data storage (no DynamoDB to minimize expenses).

Monitoring: CloudWatch alarms. No autoscaling; fixed Lambda concurrency (e.g., 10) to control costs.