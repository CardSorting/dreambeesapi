# Cloudflare Tunnel Setup for DreamBees API

This guide will help you set up Cloudflare Tunnel to make your DreamBees API publicly accessible, bypassing Google Fiber's firewall restrictions.

## What is Cloudflare Tunnel?

Cloudflare Tunnel creates a secure connection between your local API and Cloudflare's edge network, allowing external access without port forwarding or firewall configuration.

## Prerequisites

- A Cloudflare account (free)
- Your DreamBees API running locally
- Windows 10/11

## Quick Setup (Automated)

1. **Run the automated setup:**
   ```bash
   setup_cloudflare_tunnel.bat
   ```

2. **Follow the prompts:**
   - Authenticate with Cloudflare (opens browser)
   - Choose domain option (free subdomain or custom domain)
   - Configure tunnel settings

3. **Start your API with tunnel:**
   ```bash
   start_api_with_tunnel.bat
   ```

## Manual Setup (Step by Step)

### Step 1: Install Cloudflare Tunnel

```bash
install_cloudflared.bat
```

This will:
- Download cloudflared for Windows
- Install it to your system PATH
- Start authentication process

### Step 2: Authenticate with Cloudflare

The installer will automatically start authentication. You'll need to:
1. Log in to your Cloudflare account
2. Authorize the tunnel application
3. Choose a domain (or use a free subdomain)

### Step 3: Create Tunnel

```bash
create_tunnel.bat
```

This creates a tunnel named "dreambees-api" and saves the credentials.

### Step 4: Configure Tunnel

```bash
configure_tunnel.bat
```

Choose your domain option:
- **Free subdomain**: Use `*.trycloudflare.com` (e.g., `dreambees-api-abc123.trycloudflare.com`)
- **Custom domain**: Use your own domain (requires DNS configuration)

### Step 5: Start Tunnel

```bash
start_tunnel.bat
```

## Domain Options

### Option 1: Free Cloudflare Subdomain (Recommended for Testing)

- **Pros**: No setup required, works immediately
- **Cons**: Random subdomain, not professional
- **Example**: `https://dreambees-api-abc123.trycloudflare.com`

### Option 2: Custom Domain (Recommended for Production)

- **Pros**: Professional URL, full control
- **Cons**: Requires domain in Cloudflare, DNS setup
- **Example**: `https://api.yourdomain.com`

#### DNS Configuration for Custom Domain

1. Add your domain to Cloudflare
2. Add a CNAME record:
   - **Type**: CNAME
   - **Name**: `api` (or your subdomain)
   - **Target**: `[tunnel-id].cfargotunnel.com`
   - **Proxy status**: Proxied (orange cloud)

## Starting Your API

### Option 1: Start Everything Together

```bash
start_api_with_tunnel.bat
```

This will:
1. Start Redis
2. Start Celery worker
3. Start Django API server
4. Start Cloudflare tunnel

### Option 2: Start Separately

1. **Start your API services:**
   ```bash
   cd api
   python manage.py runserver 0.0.0.0:8000
   ```

2. **Start the tunnel:**
   ```bash
   start_tunnel.bat
   ```

## Testing Your Setup

1. **Check local API:**
   ```bash
   curl http://localhost:8000/api/v1/health/
   ```

2. **Check tunnel URL:**
   ```bash
   curl https://your-tunnel-url.trycloudflare.com/api/v1/health/
   ```

3. **Test image generation:**
   ```bash
   curl -X POST https://your-tunnel-url.trycloudflare.com/api/v1/generate/ \
     -H "Content-Type: application/json" \
     -d '{"prompt": "A beautiful sunset"}'
   ```

## API Endpoints

Your API will be accessible at:
- **Health Check**: `https://your-tunnel-url/api/v1/health/`
- **System Status**: `https://your-tunnel-url/api/v1/status/`
- **Generate Image**: `https://your-tunnel-url/api/v1/generate/`
- **Load Model**: `https://your-tunnel-url/api/v1/load-model/`
- **API Documentation**: `https://your-tunnel-url/api/docs/`

## Troubleshooting

### Common Issues

1. **"cloudflared not found"**
   - Run `install_cloudflared.bat` again
   - Check if cloudflared is in your PATH

2. **"Authentication failed"**
   - Make sure you're logged into Cloudflare
   - Try running `cloudflared tunnel login` manually

3. **"Tunnel not found"**
   - Run `create_tunnel.bat` to create a new tunnel
   - Check tunnel list with `cloudflared tunnel list`

4. **"Connection refused"**
   - Make sure your Django API is running on localhost:8000
   - Check if Redis and Celery are running

5. **"DNS not found"**
   - For custom domains, check DNS configuration
   - Wait 1-2 minutes for DNS propagation

### Debug Commands

```bash
# List all tunnels
cloudflared tunnel list

# Check tunnel status
cloudflared tunnel info dreambees-api

# Run tunnel with debug logging
cloudflared tunnel --config config.yml run dreambees-api --loglevel debug

# Test tunnel configuration
cloudflared tunnel --config config.yml run dreambees-api --loglevel debug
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
- **Custom Domain**: Depends on your domain registrar

## Next Steps

1. **Test your setup** with the provided endpoints
2. **Configure authentication** for production use
3. **Set up monitoring** and logging
4. **Consider SSL certificates** for custom domains
5. **Implement rate limiting** and API keys

## Support

If you encounter issues:
1. Check the troubleshooting section above
2. Review Cloudflare's documentation
3. Check the tunnel logs for errors
4. Verify your local API is working correctly

---

**Your DreamBees API is now accessible worldwide through Cloudflare Tunnel!** 🚀
