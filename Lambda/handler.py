import json
import boto3

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table("Users")

def handler(event, context):

    body = json.loads(event["body"])

    table.put_item(Item={
        "id": body["id"],
        "name": body["name"]
    })

    return {
        "statusCode": 200,
        "body": json.dumps({"message": "saved"})
    }
