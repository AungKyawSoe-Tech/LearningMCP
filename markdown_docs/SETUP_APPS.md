# Setup Guide - Plane & BookStack

## Do I Need This?

**NO, if you already have:**
- ✅ Existing Plane instance (company/team deployment)
- ✅ Existing BookStack instance (company wiki)
- ✅ Cloud-hosted accounts (Plane Cloud, etc.)

**YES, if you want to:**
- 🧪 Test locally without existing instances
- 🚀 Run your own Plane/BookStack for production

## Prerequisites (Only for Local Testing)

**Install Docker Desktop for Windows:**
- Download from https://www.docker.com/products/docker-desktop/
- Install and start Docker Desktop
- Ensure WSL2 integration is enabled

## Quick Start (Local Testing)

### Option 1: Start Plane

```powershell
cd c:\CoPilot_Cli\LearningMCP\plane_mcp_server
docker-compose up -d
```

**Access Plane:**
- Web UI: http://localhost:3001
- API: http://localhost:3000
- Default credentials: Create account on first visit

**Get API Key:**
1. Open http://localhost:3001
2. Sign up / Log in
3. Go to Settings → API Tokens
4. Create new token
5. Copy to `.env` file

### Option 2: Start BookStack

```powershell
cd c:\CoPilot_Cli\LearningMCP\bookstack_mcp_server
docker-compose up -d
```

**Access BookStack:**
- Web UI: http://localhost:6875
- Default login: `admin@admin.com` / `password`

**Get API Credentials:**
1. Open http://localhost:6875
2. Log in with default credentials
3. Go to Settings → Users → Your Profile
4. Scroll to "API Tokens"
5. Create new token (Token ID + Secret)
6. Copy both to `.env` file

## Configuration

### Plane MCP Server

Create `plane_mcp_server/.env`:
```env
PLANE_API_URL=http://localhost:3000/api
PLANE_API_KEY=your_api_key_from_plane_ui
PORT=9002
```

### BookStack MCP Server

Create `bookstack_mcp_server/.env`:
```env
BOOKSTACK_URL=http://localhost:6875
BOOKSTACK_TOKEN_ID=your_token_id
BOOKSTACK_TOKEN_SECRET=your_token_secret
PORT=9003
```

## Testing the Full Stack

### 1. Start Applications
```powershell
# Terminal 1: Start Plane
cd plane_mcp_server
docker-compose up -d

# Terminal 2: Start BookStack
cd bookstack_mcp_server
docker-compose up -d
```

### 2. Configure API Credentials
- Get Plane API key from web UI
- Get BookStack API tokens from web UI
- Create `.env` files as shown above

### 3. Start MCP Servers
```powershell
# Terminal 3: Start Plane MCP
cd plane_mcp_server
.\start_server.ps1

# Terminal 4: Start BookStack MCP
cd bookstack_mcp_server
.\start_server.ps1
```

### 4. Start Gateway
```powershell
# Terminal 5: Start Gateway (WSL)
wsl bash -c "cd /mnt/c/CoPilot_Cli/LearningMCP && ./build/mcp_server"
```

### 5. Test End-to-End

**Test Plane via Gateway:**
```powershell
curl -X POST http://localhost:8080/mcp/plane/projects/list `
  -H "Content-Type: application/json" `
  -d '{"workspace_slug":"default"}'
```

**Test BookStack via Gateway:**
```powershell
curl -X POST http://localhost:8080/mcp/bookstack/books/list
```

## Stopping Services

```powershell
# Stop Plane
cd plane_mcp_server
docker-compose down

# Stop BookStack
cd bookstack_mcp_server
docker-compose down

# Or stop all Docker containers
docker stop $(docker ps -aq)
```

## Troubleshooting

### Docker not running
- Start Docker Desktop
- Wait for it to fully initialize

### Port conflicts
- Plane uses: 3000 (API), 3001 (Web), 5432 (DB)
- BookStack uses: 6875 (Web)
- Check for conflicts: `netstat -ano | findstr "3000"`

### Database not ready
```powershell
# Check logs
docker-compose logs plane-db
docker-compose logs bookstack-db

# Restart if needed
docker-compose restart
```

### MCP Server can't connect
- Ensure `.env` files are configured
- Verify API credentials are correct
- Check applications are accessible via browser

## Alternative: WSL Installation

If you prefer not to use Docker, you can install natively in WSL:

**Plane (Complex):**
- Requires PostgreSQL, Redis, Node.js
- See: https://github.com/makeplane/plane

**BookStack (Easier):**
```bash
# In WSL
sudo apt update
sudo apt install php php-mysql php-mbstring php-xml mysql-server
git clone https://github.com/BookStackApp/BookStack.git
cd BookStack
composer install
# Configure .env and run migrations
php artisan serve --host=0.0.0.0 --port=6875
```

## Recommended Approach

**Use Docker** - It's much simpler and handles all dependencies automatically!
