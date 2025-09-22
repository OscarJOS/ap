import boto3
import json
from datetime import datetime

S3_BUCKET = 'fourkings'

s3 = boto3.client('s3')

def save_user(user_id, email, identifier):
    data = {
        'user_id': user_id,
        'email': email,
        'identifier': identifier,
        'created_at': datetime.utcnow().isoformat()
    }
    s3.put_object(Bucket=S3_BUCKET, Key=f'users/{user_id}.json', Body=json.dumps(data))

def get_user(user_id):
    try:
        obj = s3.get_object(Bucket=S3_BUCKET, Key=f'users/{user_id}.json')
        return json.loads(obj['Body'].read())
    except s3.exceptions.NoSuchKey:
        return None

def get_user_by_identifier(identifier):
    # Scan users folder - inefficient for large scale, but ok for 1000 users
    paginator = s3.get_paginator('list_objects_v2')
    for page in paginator.paginate(Bucket=S3_BUCKET, Prefix='users/'):
        for obj in page.get('Contents', []):
            key = obj['Key']
            if key.endswith('.json'):
                user_data = json.loads(s3.get_object(Bucket=S3_BUCKET, Key=key)['Body'].read())
                if user_data['identifier'] == identifier:
                    return user_data
    return None

def save_race_result(individual_race_id, user_id, lambda_time, rank, points):
    data = {
        'individual_race_id': individual_race_id,
        'user_id': user_id,
        'lambda_time': lambda_time,
        'rank': rank,
        'points_awarded': points,
        'created_at': datetime.utcnow().isoformat()
    }
    s3.put_object(Bucket=S3_BUCKET, Key=f'races/{individual_race_id}/{user_id}.json', Body=json.dumps(data))

def get_race_results(individual_race_id):
    results = []
    paginator = s3.get_paginator('list_objects_v2')
    for page in paginator.paginate(Bucket=S3_BUCKET, Prefix=f'races/{individual_race_id}/'):
        for obj in page.get('Contents', []):
            key = obj['Key']
            if key.endswith('.json'):
                result = json.loads(s3.get_object(Bucket=S3_BUCKET, Key=key)['Body'].read())
                results.append(result)
    return sorted(results, key=lambda x: x['rank'])

def save_leaderboard(date, leaderboard):
    s3.put_object(Bucket=S3_BUCKET, Key=f'leaderboards/{date}.json', Body=json.dumps(leaderboard))

def get_leaderboard(date):
    try:
        obj = s3.get_object(Bucket=S3_BUCKET, Key=f'leaderboards/{date}.json')
        return json.loads(obj['Body'].read())
    except s3.exceptions.NoSuchKey:
        return []

def get_identifier(user_id):
    user = get_user(user_id)
    return user['identifier'] if user else f'User{user_id[:8]}'

def get_race_time(uuid):
    try:
        start_obj = s3.get_object(Bucket=S3_BUCKET, Key=f'N.VirginiaStart/{uuid}.json')
        start_data = json.loads(start_obj['Body'].read())
        start_time = datetime.fromisoformat(start_data['datetime'].replace('Z', '+00:00'))

        end_obj = s3.get_object(Bucket=S3_BUCKET, Key=f'N.VirginiaEnd/{uuid}.json')
        end_data = json.loads(end_obj['Body'].read())
        end_time = datetime.fromisoformat(end_data['datetime'].replace('Z', '+00:00'))

        return (end_time - start_time).total_seconds()
    except Exception as e:
        print(f"Error getting race time for {uuid}: {e}")
        return None

def get_hourly_races(date, hour):
    # Assume the new Lambda saves to hourly_races/{date}-{hour}.json with list of uuids
    try:
        obj = s3.get_object(Bucket=S3_BUCKET, Key=f'hourly_races/{date}-{hour}.json')
        uuids = json.loads(obj['Body'].read())
        # Convert to list of dicts
        return [{'uuid': uuid, 'individual_num': i+1} for i, uuid in enumerate(uuids)]
    except s3.exceptions.NoSuchKey:
        return []

def get_daily_races(date):
    # Get all hourly races for the day
    races = []
    for hour in range(15, 24):  # 15 to 23
        hourly = get_hourly_races(date, hour)
        for race in hourly:
            race['hour'] = hour
            races.append(race)
    return races