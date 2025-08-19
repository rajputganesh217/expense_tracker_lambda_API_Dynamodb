import json
import boto3
import uuid

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('Expenses')  # Make sure table name matches exactly

def lambda_handler(event, context):
    print("Event Received:", json.dumps(event))  # Debug log
    try:
        method = event.get('requestContext', {}).get('http', {}).get('method') or event.get('httpMethod')
        
        if method == 'POST':  # Create Expense
            data = json.loads(event['body'])
            expenses_id = str(uuid.uuid4())  # Key name matches DynamoDB
            table.put_item(Item={"expenses_id": expenses_id, **data})
            return {"statusCode": 201, "body": json.dumps({"message": "Expense added", "id": expenses_id})}

        elif method == 'GET':  # Get Expense
            expenses_id = event.get('queryStringParameters', {}).get('expenses_id')
            if not expenses_id:
                return {"statusCode": 400, "body": json.dumps({"message": "Missing expenses_id"})}
            response = table.get_item(Key={"expenses_id": expenses_id})
            return {"statusCode": 200, "body": json.dumps(response.get("Item", {}))}

        elif method == 'PUT':  # Update Expense
            data = json.loads(event['body'])
            expenses_id = data['expenses_id']
            table.update_item(
                Key={"expenses_id": expenses_id},
                UpdateExpression="SET amount=:a, category=:c, date=:d",
                ExpressionAttributeValues={":a": data['amount'], ":c": data['category'], ":d": data['date']}
            )
            return {"statusCode": 200, "body": json.dumps({"message": "Expense updated"})}

        elif method == 'DELETE':  # Delete Expense
            expenses_id = event.get('queryStringParameters', {}).get('expenses_id')
            if not expenses_id:
                return {"statusCode": 400, "body": json.dumps({"message": "Missing expenses_id"})}
            table.delete_item(Key={"expenses_id": expenses_id})
            return {"statusCode": 200, "body": json.dumps({"message": "Expense deleted"})}

        else:
            return {"statusCode": 405, "body": json.dumps({"message": "Method Not Allowed"})}

    except Exception as e:
        print("Error:", str(e))  # Log for CloudWatch
        return {"statusCode": 500, "body": json.dumps({"message": str(e)})}
