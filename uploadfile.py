import boto3

def upload_to_s3(local_file_path, bucket_name, s3_file_name=None):
    s3_client = boto3.client('s3')
    
    if s3_file_name is None:
        s3_file_name = local_file_path

    try:
        # ESTA línea es la que hace la subida real
        s3_client.upload_file(local_file_path, bucket_name, s3_file_name)
        print("¡Upload successful!")
        return True
        
    except FileNotFoundError:
        print("Error: The file was not found")
        return False
    except Exception as e:
        print(f"Error inesperado: {e}")
        return False

if __name__ == "__main__":
    BUCKET = "snowflake-unload-dany"
    LOCAL_FILE = "D:/wspython/Files/customers.json"
    S3_KEY = "uploads/customers.json"

    upload_to_s3(LOCAL_FILE, BUCKET, S3_KEY)