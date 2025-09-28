import json
import boto3

def get_secret(secret_name="prod/flask/postgres", region_name="us-east-1"):
    """
    Fetch the secret from AWS Secrets Manager.
    Expects a JSON secret with keys:
    username, password, host, port, dbname
    """
    client = boto3.client("secretsmanager", region_name=region_name)
    response = client.get_secret_value(SecretId=secret_name)
    secret = json.loads(response["SecretString"])
    return secret

secret = get_secret()

class Config:
    SQLALCHEMY_DATABASE_URI = (
        f"postgresql+psycopg://{secret['username']}:{secret['password']}"
        f"@{secret['host']}:{secret['port']}/{secret['dbname']}"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = "supersecretkey"






