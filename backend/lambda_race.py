import json
import boto3
import random
import uuid
from datetime import datetime
from s3_utils import save_race_result, get_race_results, get_hourly_races, get_race_time

lambda_client = boto3.client('lambda')

def assign_user_to_race(user_id):
    date = datetime.utcnow().strftime('%Y-%m-%d')
    hour = datetime.utcnow().hour
    races = get_hourly_races(date, hour)
    if not races:
        # No races for current hour, try previous hours
        for h in range(hour-1, 14, -1):  # From current back to 15
            races = get_hourly_races(date, h)
            if races:
                hour = h
                break
        if not races:
            # Simulate
            individual_race_id = f"sim-{date}-{random.randint(1, 100)}"
            rank = random.randint(1, 10)
            points = {1:10, 2:8, 3:6, 4:5, 5:4, 6:3, 7:2, 8:1}.get(rank, 0)
            lambda_time = random.uniform(0.5, 5.0)
            save_race_result(individual_race_id, user_id, lambda_time, rank, points)
            return individual_race_id, rank, points

    # Pick random race from the hour
    race = random.choice(races)
    uuid = race['uuid']
    individual_race_id = f"race-{date}-{hour}-{race['individual_num']}"

    # Rank within the hour's races
    hourly_uuids = [r['uuid'] for r in races]
    times = [(u, get_race_time(u)) for u in hourly_uuids]
    times = [(u, t) for u, t in times if t is not None]
    times.sort(key=lambda x: x[1])  # Fastest first
    rank = next((i+1 for i, (u, _) in enumerate(times) if u == uuid), 11)
    points = {1:10, 2:8, 3:6, 4:5, 5:4, 6:3, 7:2, 8:1}.get(rank, 0)
    lambda_time = next((t for u, t in times if u == uuid), 0)
    save_race_result(individual_race_id, user_id, lambda_time, rank, points)
    return individual_race_id, rank, points

# start_race removed since automated by EventBridge

def lambda_handler(event, context):
    http_method = event['httpMethod']
    path = event['path']

    if http_method == 'POST' and path == '/race/join':
        user_id = event['requestContext']['authorizer']['claims']['sub']
        race_id, rank, points = assign_user_to_race(user_id)
        return {
            'statusCode': 200,
            'body': json.dumps({'individual_race_id': race_id, 'rank': rank, 'points': points})
        }

    # /race/start removed since automated

    elif http_method == 'GET' and path.startswith('/race/'):
        individual_race_id = path.split('/')[-1]
        results = get_race_results(individual_race_id)
        return {
            'statusCode': 200,
            'body': json.dumps(results)
        }

    return {'statusCode': 404, 'body': 'Not found'}