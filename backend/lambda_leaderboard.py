import json
from datetime import datetime
from s3_utils import get_leaderboard, save_leaderboard, get_race_results, get_identifier

def aggregate_leaderboard(date):
    # Aggregate from all races on that date
    leaderboard = {}
    for race_num in range(1, 11):  # 10 races
        for ind_num in range(1, 11):  # 10 individual
            individual_race_id = f"race-{date}-{race_num:02d}-{ind_num:02d}"
            results = get_race_results(individual_race_id)
            for result in results:
                user_id = result['user_id']
                points = result['points_awarded']
                if user_id not in leaderboard:
                    leaderboard[user_id] = {'total_points': 0, 'identifier': ''}  # Need to get identifier
                leaderboard[user_id]['total_points'] += points
    # Sort and assign ranks
    sorted_lb = sorted(leaderboard.items(), key=lambda x: x[1]['total_points'], reverse=True)
    final_lb = []
    for rank, (user_id, data) in enumerate(sorted_lb, 1):
        identifier = get_identifier(user_id)
        final_lb.append({
            'user_id': user_id,
            'identifier': identifier,
            'total_points': data['total_points'],
            'rank': rank
        })
    save_leaderboard(date, final_lb)
    return final_lb

def lambda_handler(event, context):
    http_method = event['httpMethod']
    path = event['path']

    if http_method == 'GET':
        if path == '/leaderboard/daily':
            date = datetime.utcnow().strftime('%Y-%m-%d')
        elif path.startswith('/leaderboard/'):
            date = path.split('/')[-1]
        else:
            return {'statusCode': 404, 'body': 'Not found'}

        leaderboard = get_leaderboard(date)
        if not leaderboard:
            leaderboard = aggregate_leaderboard(date)
        return {
            'statusCode': 200,
            'body': json.dumps(leaderboard)
        }

    return {'statusCode': 404, 'body': 'Not found'}