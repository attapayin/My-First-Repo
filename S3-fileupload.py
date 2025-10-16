import boto3
s3 = boto3.client('s3')
respone = s3.upload_file('/home/mugabe/pipeline/AWSupload.mxf', 'payin-upload', 'AWSUpload.mxf')
print(f'Upload file response: {respone}')