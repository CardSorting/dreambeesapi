# DreamBees Art Cloudflare Tunnel Setup

This guide will help you set up a Cloudflare Tunnel for your DreamBees API using the subdomain `api.dreambeesart.com`.

## Prerequisites

1. **Cloudflare Account**: You need a Cloudflare account with access to the `dreambeesart.com` domain
2. **Domain in Cloudflare**: The `dreambeesart.com` domain must be added to your Cloudflare account
3. **DreamBees API**: Your API should be running locally on `localhost:8000`

## Quick Setup (Automated)

Run the automated setup script:

```bash
.\setup_dreambeesart_tunnel.bat
```

This script will:
1. Install cloudflared (if not already installed)
2. Authenticate with Cloudflare
3. Create a tunnel named "dreambees-api"
4. Configure it for `api.dreambeesart.com`
5. Guide you through DNS setup
6. Test the tunnel

## Manual Setup (Step by Step)

### Step 1: Install Cloudflare Tunnel

```bash
.\install_cloudflared.bat
```

### Step 2: Authenticate with Cloudflare

```bash
cloudflared tunnel login
```

This will open your browser to log in to Cloudflare. Make sure you're logged into the account that has access to `dreambeesart.com`.

### Step 3: Create Tunnel

```bash
cloudflared tunnel create dreambees-api
```

### Step 4: Configure Tunnel for api.dreambeesart.com

Create a configuration file `config.yml`:

```yaml
tunnel: dreambees-api
credentials-file: %USERPROFILE%\.cloudflared\*.json

ingress:
  - hostname: api.dreambeesart.com
    service: http://localhost:8000
  - service: http_status:404
```

Or use the provided template:

```bash
copy config_dreambeesart.yml config.yml
```

### Step 5: Set Up DNS Record

1. Go to your [Cloudflare Dashboard](https://dash.cloudflare.com)
2. Select the `dreambeesart.com` domain
3. Go to **DNS** > **Records**
4. Click **Add record**
5. Configure the record:
   - **Type**: CNAME
   - **Name**: `api`
   - **Target**: `[your-tunnel-id].cfargotunnel.com`
   - **Proxy status**: ON (orange cloud)
6. Click **Save**

To get your tunnel ID:
```bash
cloudflared tunnel list
```

### Step 6: Test the Tunnel

```bash
cloudflared tunnel --config config.yml run dreambees-api
```

Your API will be accessible at: `https://api.dreambeesart.com`

## Starting Your API with Tunnel

### Option 1: Start Everything Together

```bash
.\start_api_with_tunnel.bat
```

### Option 2: Start Separately

1. Start your API services:
   ```bash
   cd api
   python manage.py runserver 0.0.0.0:8000
   ```

2. Start the tunnel:
   ```bash
   cloudflared tunnel --config config.yml run dreambees-api
   ```

## Testing Your Setup

1. **Check local API**:
   ```bash
   curl http://localhost:8000/api/v1/health/
   ```

2. **Check tunnel URL**:
   ```bash
   curl https://api.dreambeesart.com/api/v1/health/
   ```

3. **Test image generation**:
   ```bash
   curl -X POST https://api.dreambeesart.com/api/v1/generate/ \
     -H "Content-Type: application/json" \
     -d '{"prompt": "A beautiful sunset"}'
   ```

## API Endpoints

Your API will be accessible at:
- **Health Check**: `https://api.dreambeesart.com/api/v1/health/`
- **System Status**: `https://api.dreambeesart.com/api/v1/status/`
- **Generate Image**: `https://api.dreambeesart.com/api/v1/generate/`
- **Load Model**: `https://api.dreambeesart.com/api/v1/load-model/`
- **API Documentation**: `https://api.dreambeesart.com/api/docs/`

## Troubleshooting

### Common Issues

1. **"Domain not found in Cloudflare"**
   - Make sure `dreambeesart.com` is added to your Cloudflare account
   - Verify you're logged into the correct Cloudflare account

2. **"DNS record not found"**
   - Check that the CNAME record is correctly configured
   - Wait 1-2 minutes for DNS propagation
   - Ensure the proxy status is ON (orange cloud)

3. **"Connection refused"**
   - Make sure your Django API is running on localhost:8000
   - Check if Redis and Celery are running

4. **"Tunnel not found"**
   - Run `cloudflared tunnel list` to see available tunnels
   - Create a new tunnel if needed: `cloudflared tunnel create dreambees-api`

### Debug Commands

```bash
# List all tunnels
cloudflared tunnel list

# Check tunnel status
cloudflared tunnel info dreambees-api

# Run tunnel with debug logging
cloudflared tunnel --config config.yml run dreambees-api --loglevel debug

# Test DNS resolution
nslookup api.dreambeesart.com
```

## Security Considerations

1. **API Access**: Your API is now publicly accessible
2. **Authentication**: Consider adding API keys or authentication
3. **Rate Limiting**: Cloudflare provides DDoS protection
4. **HTTPS**: All traffic is encrypted through Cloudflare

## Performance

- **Latency**: Minimal impact (Cloudflare's global network)
- **Bandwidth**: No limits on Cloudflare's free tier
- **Reliability**: High availability through Cloudflare

## Cost

- **Cloudflare Tunnel**: Free
- **Cloudflare DNS**: Free
- **Custom Domain**: No additional cost (you own dreambeesart.com)

## Next Steps

1. **Test your setup** with the provided endpoints
2. **Configure authentication** for production use
3. **Set up monitoring** and logging
4. **Implement rate limiting** and API keys
5. **Consider SSL certificates** for additional security

## Support

If you encounter issues:
1. Check the troubleshooting section above
2. Review Cloudflare's documentation
3. Check the tunnel logs for errors
4. Verify your local API is working correctly

---

**Your DreamBees API is now accessible at https://api.dreambeesart.com!** 🚀
