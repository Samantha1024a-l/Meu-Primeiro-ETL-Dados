import boto3
import os
from dotenv import load_dotenv

# 1. Carregar as chaves do arquivo .env
load_dotenv()

# 2. Configurar o cliente do S3
s3 = boto3.client(
    's3',
    aws_access_key_id=os.getenv('AWS_ACCESS_KEY_ID'),
    aws_secret_access_key=os.getenv('AWS_SECRET_ACCESS_KEY'),
    region_name=os.getenv('AWS_REGION')
)

# 3. Criar o bucket de verdade
conquistando_dados_2026='meu-primeiro-etl-samantha-2026'
s3.create_bucket(Bucket=conquistando_dados_2026)
print(f"Sucesso!! o bucket {conquistando_dados_2026} foi criado.")