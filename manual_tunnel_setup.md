# Manual Cloudflare Tunnel Setup for api.dreambeesart.com

Since the automated authentication is having issues, here's how to set up the tunnel manually through the Cloudflare dashboard:

## Step 1: Create Tunnel via Cloudflare Dashboard

1. Go to [Cloudflare Dashboard](https://dash.cloudflare.com)
2. Select your `dreambeesart.com` domain
3. Go to **Zero Trust** > **Access** > **Tunnels**
4. Click **Create a tunnel**
5. Name it: `dreambees-api`
6. Click **Save tunnel**

## Step 2: Configure the Tunnel

1. After creating the tunnel, click **Configure**
2. Add a **Public Hostname**:
   - **Subdomain**: `api`
   - **Domain**: `dreambeesart.com`
   - **Service**: `http://localhost:8000`
3. Click **Save hostname**

## Step 3: Download the Configuration

1. Click **Next** to get the connection details
2. Copy the **Tunnel Token** (starts with `eyJ...`)
3. Save this token - you'll need it to run the tunnel

## Step 4: Create Local Configuration

Create a file called `config.yml` with this content:

```yaml
tunnel: dreambees-api
credentials-file: %USERPROFILE%\.cloudflared\[tunnel-id].json

ingress:
  - hostname: api.dreambeesart.com
    service: http://localhost:8000
  - service: http_status:404
```

## Step 5: Run the Tunnel

Use the tunnel token to run the tunnel:

```bash
.\cloudflared tunnel run --token [your-tunnel-token]
```

## Alternative: Use Tunnel Token Directly

You can also run the tunnel directly with the token without a config file:

```bash
.\cloudflared tunnel run --token [your-tunnel-token]
```

## Testing

Once the tunnel is running, test it:

```bash
curl https://api.dreambeesart.com/api/v1/health/
```

## Starting Your API

Make sure your Django API is running:

```bash
cd api
python manage.py runserver 0.0.0.0:8000
```

Then start the tunnel in another terminal:

```bash
.\cloudflared tunnel run --token [your-tunnel-token]
```

Your API will be accessible at: `https://api.dreambeesart.com`
