import boto3 
import dotenv

envs=dotenv.dotenv_values('.env')
client=boto3.client('s3',aws_access_key_id=envs['AWS_ACCESS_KEY_ID'],aws_secret_access_key=envs['AWS_SECRET_ACCESS_KEY'])
print(client.list_buckets())