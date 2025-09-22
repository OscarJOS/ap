Cloud Latency League: Daily Scoring System

Overview

The "Cloud Latency League" runs 10 races per day. Each race consists of 10 individual races, where each individual race is an AWS Lambda loop (e.g., North Virginia → London → Tokyo → North Virginia), ranked by completion time (fastest to slowest). Participants are randomly assigned to one of the 10 individual races per daily race. Points are awarded based on the ranking of their assigned individual race. At the end of the race number 10, the participant with the highest points is declared the winner, and all points reset to 0 for the next day.

Scoring Rules

Daily Structure: 10 races/day, each with 10 individual races (100 total Lambda invocations/day).

Participant Assignment: Each participant is randomly assigned to one individual race per daily race (e.g., with 1,000 participants, ~100 per individual race).

Points per Individual Race:

1st (fastest): 10 points
2nd: 8 points
3rd: 6 points
4th: 5 points
5th: 4 points
6th: 3 points
7th: 2 points
8th: 1 point
9th: 0 points
10th (slowest): 0 points

Daily Points: Each participant can join all 10 daily races, earning points based on their assigned individual race’s ranking. Total daily points = sum of points from all races they participate in.

Winner: After the race number 10, daily, the participant with the highest total points is the winner. Ties are resolved by random draw (ensuring sweepstakes compliance).

Reset: At midnight, all points reset to 0, and a new competition begins.

Prizes: Winners receive sponsor-funded prizes (e.g., $50 gift card, tech gadgets). Prizes are disclosed upfront to comply with sweepstakes laws.

Example

Participants: 1,000 users.

Race 1: User A is randomly assigned to individual race #3, which finishes 1st (10 points). User B is assigned to individual race #7, which finishes 10th (0 points).

Race 2: User A is assigned to individual race #5, which finishes 4th (5 points). User B is assigned to individual race #1, which finishes 2nd (8 points).

End of Day: User A has 15 points (10 + 5); User B has 8 points (0 + 8). Repeat for all 10 races.

Winner: User with highest total points (e.g., User C with 85 points across 10 races) wins. Points reset to 0 next day.