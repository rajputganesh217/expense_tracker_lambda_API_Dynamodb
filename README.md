
---

# AWS Serverless Expense Tracker

This is a **Serverless Expense Tracker** application built using **AWS Lambda**, **API Gateway**, and **DynamoDB**. The app allows users to record, manage, and retrieve expenses without managing any servers. Optionally, you can create a frontend using **React.js** or **Vue.js** to interact with the API.

## Features

* Add, update, delete, and retrieve expenses (**CRUD operations**)
* Store expense records in **DynamoDB**
* Serverless architecture: no server maintenance required
* Expose RESTful APIs via **API Gateway**
* Optional frontend to view and manage expenses
* Fully scalable and cost-efficient

## Architecture

* **Lambda Functions**:

  * `ExpenseHandler`: Handles all CRUD operations for expenses

* **DynamoDB**:

  * Table: `Expenses`
  * Primary Key: `expenses_id` (string)
  * Stores expense details like amount, category, and date

* **API Gateway**:

  * Exposes endpoints:

    * POST `/expense` → Add new expense
    * GET `/expense` → Retrieve expense by ID
    * PUT `/expense` → Update expense
    * DELETE `/expense` → Delete expense

* **Optional Frontend**:

  * Built using React.js or Vue.js
  * Fetches and displays data from the API Gateway endpoints

## Prerequisites

* **AWS CLI** configured with necessary permissions
* IAM permissions to manage Lambda, API Gateway, and DynamoDB
* Python 3.x or Node.js for Lambda function runtime

## Setup Instructions

1. **Create DynamoDB Table**

```text
Table Name: Expenses
Primary Key: expenses_id (String)
Capacity Mode: On-Demand (recommended)
```

2. **Create Lambda Function**

* Function Name: `ExpenseHandler`
* Runtime: Python 3.x or Node.js 18.x
* Execution Role: Lambda role with **DynamoDB Full Access** and **Basic Lambda execution role**

3. **Deploy Lambda Code**

```sh
zip lambda_function.zip lambda_function.py
aws lambda update-function-code --function-name ExpenseHandler --zip-file fileb://lambda_function.zip
```

4. **Set Up API Gateway**

* Create a **HTTP API** and connect it to the Lambda function
* Define routes:

```text
POST /expense      -> add expense
GET /expense       -> get expense
PUT /expense       -> update expense
DELETE /expense    -> delete expense
```

* Deploy the API and note the **Invoke URL**

5. **Test the API**

```sh
# Add expense
curl -X POST "https://<api-gateway-url>/expense" \
-H "Content-Type: application/json" \
-d '{"amount": 50, "category": "Food", "date": "2025-08-19"}'

# Get expense
curl -X GET "https://<api-gateway-url>/expense?expenses_id=<id>"

# Update expense
curl -X PUT "https://<api-gateway-url>/expense" \
-H "Content-Type: application/json" \
-d '{"expenses_id": "<id>", "amount": 100, "category": "Transport", "date": "2025-08-20"}'

# Delete expense
curl -X DELETE "https://<api-gateway-url>/expense?expenses_id=<id>"
```

6. **Optional Frontend**

* Build a React.js or Vue.js frontend to display and manage expenses
* Fetch data from API Gateway endpoints

## Common Errors & Fixes

### 1. **Decimal Not JSON Serializable**

* DynamoDB stores numbers as `Decimal`. Use a helper function in Lambda:

```python
from decimal import Decimal

def decimal_default(obj):
    if isinstance(obj, Decimal):
        return float(obj)
```

* Use it in `json.dumps(..., default=decimal_default)`

### 2. **Access Denied**

* Ensure Lambda execution role has **DynamoDB full access**:

```json
{
  "Effect": "Allow",
  "Action": [
    "dynamodb:PutItem",
    "dynamodb:GetItem",
    "dynamodb:UpdateItem",
    "dynamodb:DeleteItem"
  ],
  "Resource": "arn:aws:dynamodb:<region>:<account-id>:table/Expenses"
}
```

### 3. **Missing Key Error**

* Ensure you are using the exact **primary key name** `expenses_id` in Lambda and API requests.

### 4. **Incorrect API URL**

* Use the API Gateway invoke URL displayed after deployment
* Replace `<api-gateway-url>` in your requests or frontend code

## Conclusion

This serverless expense tracker provides a **scalable, low-maintenance solution** for managing personal or business expenses. With Lambda + API Gateway + DynamoDB:

* No server management is required
* CRUD operations are simple and fast
* Can be easily extended with authentication (Cognito), analytics (QuickSight), or a frontend UI

---


