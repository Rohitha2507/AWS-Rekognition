import json
import boto3

def lambda_handler(event, context):
    client = boto3.client("rekognition")
    s3 = boto3.client("s3")
    
    file_obj = s3.get_object(Bucket="edurekarekognitionbuc", Key="myimage1.jpeg")
    file_content = file_obj["Body"].read()
    
    response = client.detect_labels(
        Image={"S3Object": {"Bucket": "edurekarekognitionbuc", "Name": "myimage1.jpeg"}},
        MaxLabels=3
    )
    
    print(response)
    
    return {
        "statusCode": 200,
        "body": json.dumps("Hello from Lambda!")
    }
 Update Policy:
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "s3:GetObject",
        "s3:ListBucket"
      ],
      "Resource": [
        "arn:aws:s3:::edurekarekognitionbuc",
        "arn:aws:s3:::edurekarekognitionbuc/*"
      ]
    }
  ]
}
