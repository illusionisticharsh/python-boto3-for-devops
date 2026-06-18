import boto3

s3 = boto3.client('s3')

response = s3.upload_file ('file.txt', 'my-bucket2604', 'file.txt')

print ("upload successful")

