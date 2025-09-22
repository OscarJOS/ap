import json
import uuid
import hashlib
from s3_utils import save_user, get_user, get_user_by_identifier

adjectives = ["Swift", "Brave", "Lucky", "Fast", "Clever", "Mighty", "Silent", "Wild"]
nouns = ["Packet", "Stream", "Rocket", "Cloud", "Falcon", "Tiger", "Photon", "Glider"]

def email_to_identifier(email):
    digest = hashlib.sha256(email.lower().encode()).hexdigest()
    adj_index = int(digest[:2], 16) % len(adjectives)
    noun_index = int(digest[2:4], 16) % len(nouns)
    number = int(digest[4:8], 16) % 1000
    return f"{adjectives[adj_index]}{nouns[noun_index]}{number:03d}"

def lambda_handler(event, context):
    http_method = event['httpMethod']
    path = event['path']

    if http_method == 'POST' and path == '/auth/signup':
        body = json.loads(event['body'])
        email = body['email']
        user_id = str(uuid.uuid4())
        identifier = email_to_identifier(email)
        save_user(user_id, email, identifier)
        return {
            'statusCode': 201,
            'body': json.dumps({'user_id': user_id, 'identifier': identifier})
        }

    elif http_method == 'GET' and path.startswith('/user/'):
        if path == '/user/me':
            # Assume user_id from Cognito claims
            user_id = event['requestContext']['authorizer']['claims']['sub']
            user = get_user(user_id)
            if user:
                return {
                    'statusCode': 200,
                    'body': json.dumps({'identifier': user['identifier'], 'stats': {}})  # Add stats later
                }
            return {'statusCode': 404, 'body': 'User not found'}
        else:
            identifier = path.split('/')[-1]
            user = get_user_by_identifier(identifier)
            if user:
                return {
                    'statusCode': 200,
                    'body': json.dumps({'identifier': user['identifier']})
                }
            return {'statusCode': 404, 'body': 'User not found'}

    return {'statusCode': 404, 'body': 'Not found'}