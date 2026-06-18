import boto3

s3 = boto3.client('s3')

response = s3.create_bucket(Bucket = 'harsh-2604')

response1 = s3.list_buckets()

print (response1)

for item in response1['Buckets']:
    print (item['Name'])



