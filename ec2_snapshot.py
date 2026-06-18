import boto3

ec2 = boto3.client('ec2')

response = ec2.create_snapshot(
    VolumeId = 'vol-xxxx'
    description = 'snapshot'

)

print(response)