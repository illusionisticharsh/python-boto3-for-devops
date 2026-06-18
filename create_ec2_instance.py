import boto3

ec2 = boto3.client('ec2')

response = ec2.run_instances(
    ImageId = 'ami- xxxxxx'
    instanceType = 't2.micro'
    MinCount = 1
    MaxCount =1

)

print (response) and print(response)