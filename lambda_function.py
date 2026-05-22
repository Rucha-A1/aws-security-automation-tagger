import boto3

def lambda_handler(event, context):
    # Initialize the EC2 tool
    ec2 = boto3.client('ec2')

    # 1. Pull the Instance ID and the User's name from the 'event'
    # EventBridge sends this data automatically
    try:
        instance_id = event['detail']['responseElements']['instancesSet']['items'][0]['instanceId']
        user_identity = event['detail']['userIdentity']['principalId']

        print(f"Detecting new instance: {instance_id} by {user_identity}")

        # 2. Use Boto3 to 'Tag' the instance
        ec2.create_tags(
            Resources=[instance_id],
            Tags=[
                {'Key': 'Owner', 'Value': user_identity},
                {'Key': 'AuditStatus', 'Value': 'Verified'}
            ]
        )
        return "Success: Instance Tagged"

    except Exception as e:
        print(f"Error: {e}")
        return "Failed to tag"
