import boto3, json

def get_secret():
    client = boto3.client("secretsmanager", region_name="us-east-1")
    response = client.get_secret_value(SecretId="flask/postgres")
    secret = json.loads(response["SecretString"])
    return secret

print(get_secret())