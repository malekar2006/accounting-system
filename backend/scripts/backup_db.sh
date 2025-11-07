
#!/bin/bash
# Simple backup script using pg_dump. Run inside environment where pg_dump is available and DATABASE_URL set.
# Example usage: ./backup_db.sh /backups/accounting_$(date +%F).sql
OUTFILE=$1
if [ -z "$OUTFILE" ]; then
  echo "Usage: $0 /path/to/output.sql"
  exit 1
fi
if [ -z "$DATABASE_URL" ]; then
  echo "Please set DATABASE_URL environment variable."
  exit 1
fi
pg_dump "$DATABASE_URL" -Fc -f "$OUTFILE"
echo "Backup written to $OUTFILE"
