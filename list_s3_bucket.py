import boto3

s3 = boto3.client('s3')

response = s3.list_buckets()

print(response, "\n")

for item in response['Buckets']:
    print (item['Name'])