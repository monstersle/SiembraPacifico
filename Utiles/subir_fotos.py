# subir_fotos.py

from Utiles.bucket import get_s3_client, get_bucket_name, get_s3_region
from botocore.exceptions import ClientError

class S3Uploader:
    """
    Sube imagen a S3 y retorna su URL
    """
    def __init__(self, bucket_name=None):
        self.s3_client = get_s3_client()
        self.bucket = bucket_name if bucket_name else get_bucket_name()
        self.region = get_s3_region()

    def subir_foto(self, file_bytes, object_name, content_type):
        try:
            self.s3_client.put_object(
                Body=file_bytes,
                Bucket=self.bucket,
                Key=object_name,
                ContentType=content_type
            )
            url = f"https://{self.bucket}.s3.{self.region}.amazonaws.com/{object_name}"
            return url
        except ClientError as e:
            print(f"Error al subir a S3: {e}")
            return None