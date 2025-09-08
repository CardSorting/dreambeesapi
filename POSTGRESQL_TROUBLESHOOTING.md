# PostgreSQL Troubleshooting Guide

## Issue: PostgreSQL Service Not Found

If you're getting "Connection refused" errors, here are the steps to resolve:

### Step 1: Verify PostgreSQL Installation

Check if PostgreSQL was actually installed:
```powershell
# Check if PostgreSQL is in Program Files
dir "C:\Program Files\PostgreSQL"
dir "C:\Program Files (x86)\PostgreSQL"

# Check if psql command is available
psql --version
```

### Step 2: Find PostgreSQL Service

The service name might be different. Try these commands:
```powershell
# List all services containing "postgres"
Get-Service | Where-Object {$_.Name -like "*postgres*"}

# Alternative service names to try:
net start postgresql
net start postgresql-x64-14
net start postgresql-x64-13
net start postgresql-x64-12
```

### Step 3: Manual PostgreSQL Installation

If PostgreSQL wasn't installed properly, try manual installation:

1. **Download PostgreSQL**: https://www.postgresql.org/download/windows/
2. **Install with these settings**:
   - Password: `63dc28340a274244a92ed6c148498adb`
   - Port: `5432`
   - Locale: `Default locale`

### Step 4: Alternative - Use Docker

If installation issues persist, use Docker:

```bash
# Stop any existing container
docker stop dreambees-postgres
docker rm dreambees-postgres

# Start PostgreSQL container
docker run --name dreambees-postgres \
    -e POSTGRES_PASSWORD=63dc28340a274244a92ed6c148498adb \
    -e POSTGRES_DB=dreambees \
    -p 5432:5432 \
    -d postgres:15
```

### Step 5: Verify Installation

After starting PostgreSQL, test the connection:
```bash
cd api
python test_postgres.py
```

## Common Issues and Solutions

### Issue 1: "Connection refused"
- **Solution**: PostgreSQL service is not running
- **Fix**: Start the PostgreSQL service

### Issue 2: "Authentication failed"
- **Solution**: Wrong password
- **Fix**: Use the correct password: `63dc28340a274244a92ed6c148498adb`

### Issue 3: "Database does not exist"
- **Solution**: Database not created yet
- **Fix**: Run the setup script: `python setup_postgres.py`

### Issue 4: "Permission denied"
- **Solution**: PostgreSQL not configured for local connections
- **Fix**: Check `pg_hba.conf` file

## Quick Fix Commands

```powershell
# Try to start PostgreSQL (try different service names)
net start postgresql
net start postgresql-x64-15
net start postgresql-x64-14

# Check if port 5432 is in use
netstat -an | findstr :5432

# Test connection with psql (if available)
psql -h localhost -U postgres -d postgres
```

## Next Steps

Once PostgreSQL is running:
1. Run: `python setup_postgres.py`
2. Run: `python test_postgres.py`
3. Start your API: `python manage.py runserver`
