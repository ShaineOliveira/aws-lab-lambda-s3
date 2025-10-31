import json
import boto3

def lambda_handler(event, context):
    s3 = boto3.client('s3')
    print("Evento recebido:", json.dumps(event))

    for record in event['Records']:
        bucket = record['s3']['bucket']['name']
        key = record['s3']['object']['key']
        size = record['s3']['object']['size']

        print(f"Arquivo recebido: {key} ({size} bytes) no bucket {bucket}")

    return {
        'statusCode': 200,
        'body': json.dumps('Processamento concluído com sucesso!')
    }
