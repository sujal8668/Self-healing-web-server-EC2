import boto3

ssm = boto3.client('ssm')

INSTANCE_ID = "i-095d6e0817531c139"

def lambda_handler(event, context):

    response = ssm.send_command(
        InstanceIds=[INSTANCE_ID],
        DocumentName="AWS-RunShellScript",
        Parameters={
            "commands": [
                "sudo systemctl restart nginx"
            ]
        }
    )

    return {
        "statusCode": 200
    }