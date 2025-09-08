# PostgreSQL Setup for DreamBees API

## Option 1: Install PostgreSQL with Administrator Rights (Recommended)

### Step 1: Run PowerShell as Administrator
1. Right-click on PowerShell in Start menu
2. Select "Run as Administrator"
3. Navigate to your project directory:
   ```powershell
   cd "C:\Users\media\OneDrive\Desktop\dreambeesapi"
   ```

### Step 2: Install PostgreSQL
```powershell
choco install postgresql --params '/Password:dreambees123' -y
```

### Step 3: Start PostgreSQL Service
```powershell
net start postgresql-x64-15
```

## Option 2: Use Docker (Alternative)

If you have Docker installed:
```bash
docker run --name dreambees-postgres -e POSTGRES_PASSWORD=dreambees123 -e POSTGRES_DB=dreambees -p 5432:5432 -d postgres:15
```

## Option 3: Download and Install Manually

1. Download PostgreSQL from: https://www.postgresql.org/download/windows/
2. Install with password: `dreambees123`
3. Remember the port (default: 5432)

## Database Configuration

### Default Settings:
- **Host**: localhost
- **Port**: 5432
- **Database**: dreambees
- **Username**: postgres
- **Password**: dreambees123

## Next Steps

After installing PostgreSQL, run the setup script:
```bash
cd api
python setup_postgres.py
```

This will:
1. Create the database
2. Configure Django settings
3. Run migrations
4. Test the connection
