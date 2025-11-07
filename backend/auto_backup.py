
import os
import subprocess
import boto3
from datetime import datetime
from dotenv import load_dotenv
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
BACKUP_DIR = os.getenv("BACKUP_DIR", "/backups")
os.makedirs(BACKUP_DIR, exist_ok=True)

def local_backup(outfile):
    cmd = ["pg_dump", DATABASE_URL, "-Fc", "-f", outfile]
    # Attempt to run pg_dump; if not available, write error
    try:
        subprocess.check_call(cmd)
        return True
    except Exception as e:
        print("pg_dump failed:", e)
        return False

def upload_s3(outfile, bucket, prefix=""):
    s3 = boto3.client("s3",
                      aws_access_key_id=os.getenv('AWS_ACCESS_KEY'),
                      aws_secret_access_key=os.getenv('AWS_SECRET_KEY'))
    key = (prefix.rstrip('/') + '/' if prefix else '') + os.path.basename(outfile)
    s3.upload_file(outfile, bucket, key)
    return True

def make_backup(destination="local", s3_bucket=None, s3_prefix=None):
    ts = datetime.utcnow().strftime('%Y%m%dT%H%M%SZ')
    fname = f"backup_{ts}.dump"
    outfile = os.path.join(BACKUP_DIR, fname)
    ok = local_backup(outfile)
    if not ok:
        return {"ok": False, "error": "local backup failed"}
    if destination == "s3" and s3_bucket:
        try:
            upload_s3(outfile, s3_bucket, s3_prefix)
            return {"ok": True, "s3_key": fname}
        except Exception as e:
            return {"ok": False, "error": str(e)}
    return {"ok": True, "file": outfile}

if __name__ == '__main__':
    print(make_backup())
