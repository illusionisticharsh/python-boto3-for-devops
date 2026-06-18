import boto3

iam = boto3.client('iam')

response = iam.list_users()

for user in response['users']:
    print(user['userName'])