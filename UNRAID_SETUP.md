# 🚀 CODE QUEST - UNRAID Deployment Guide

Complete guide to deploy Code Quest on your UNRAID server.

---

## 📋 Prerequisites

- UNRAID server with Docker installed
- SSH access to your UNRAID server
- GitHub repository cloned (see below)
- Ports available:
  - **3031** (Frontend)
  - **8002** (Backend API)
  - **27018** (MongoDB)

---

## 🔧 Step 1: Clone Repository

SSH into your UNRAID server:

```bash
ssh root@YOUR_UNRAID_IP
```

Navigate to appdata and clone:

```bash
cd /mnt/user/appdata
git clone https://github.com/kghost310/code-quest.git
cd code-quest
```

---

## ⚙️ Step 2: Configure Environment Variables

### Backend Configuration

```bash
cd backend
cp .env.example .env
nano .env
```

Edit the file:

```env
# Change this to a random secret string
JWT_SECRET=your_super_secret_jwt_key_here_make_it_random

# MongoDB connection (leave as-is for Docker)
MONGO_URL=mongodb://mongodb:27017/codequest

# Your Emergent LLM key for AI hints
EMERGENT_LLM_KEY=sk-emergent-YOUR_KEY_HERE
```

**Where to get Emergent LLM Key:**
- Login to https://emergent.sh
- Go to Profile → Universal Key
- Copy your key

**Save and exit:** `CTRL+X`, then `Y`, then `ENTER`

### Frontend Configuration

```bash
cd ../frontend
cp .env.example .env
nano .env
```

Edit the file:

```env
# Replace YOUR_UNRAID_IP with your actual UNRAID server IP
REACT_APP_BACKEND_URL=http://YOUR_UNRAID_IP:8002
```

Example: `REACT_APP_BACKEND_URL=http://192.168.1.100:8002`

**Save and exit:** `CTRL+X`, then `Y`, then `ENTER`

---

## 🐳 Step 3: Start with Docker Compose

Navigate back to main directory:

```bash
cd /mnt/user/appdata/code-quest
```

Start all services:

```bash
docker-compose up -d
```

This will:
- ✅ Start MongoDB database
- ✅ Build and start backend API
- ✅ Build and start frontend

---

## 🔍 Step 4: Verify Services

Check if containers are running:

```bash
docker-compose ps
```

You should see:
- `codequest_mongodb` - running on port 27018
- `codequest_backend` - running on port 8002
- `codequest_frontend` - running on port 3031

Check logs if there are issues:

```bash
# Backend logs
docker logs codequest_backend

# Frontend logs
docker logs codequest_frontend

# MongoDB logs
docker logs codequest_mongodb
```

---

## 🌐 Step 5: Access the Application

Open your browser and go to:

```
http://YOUR_UNRAID_IP:3031
```

Example: `http://192.168.1.100:3031`

You should see the colorful Code Quest login page! 🎮

---

## 🎯 First Time Setup

1. Click **"Sign Up"**
2. Create account:
   - Username (for the kid)
   - Email
   - Password
   - Parent Email (optional, for progress tracking)
3. Click **"🎮 Create Account!"**
4. Start with Candy Kingdom! 🍭

---

## 🔄 Updating Code Quest

When updates are pushed to GitHub:

```bash
cd /mnt/user/appdata/code-quest

# Stop services
docker-compose down

# Pull latest changes
git pull origin main

# Rebuild and restart
docker-compose up -d --build
```

---

## 🛑 Managing Services

### Stop all services:
```bash
docker-compose down
```

### Restart services:
```bash
docker-compose restart
```

### View real-time logs:
```bash
docker-compose logs -f
```

### Remove everything (including database):
```bash
docker-compose down -v
```
**⚠️ Warning:** This deletes all user data!

---

## 🐛 Troubleshooting

### Port Already in Use

If you get port conflicts, edit `docker-compose.yml`:

```yaml
# Change these ports:
frontend:
  ports:
    - "3031:3000"  # Change 3031 to another port

backend:
  ports:
    - "8002:8002"  # Change 8002 to another port
```

Then restart:
```bash
docker-compose down
docker-compose up -d
```

### Backend Can't Connect to MongoDB

Check MongoDB is running:
```bash
docker logs codequest_mongodb
```

Verify MONGO_URL in `backend/.env`:
```
MONGO_URL=mongodb://mongodb:27017/codequest
```

### Frontend Can't Connect to Backend

1. Check backend is running: `docker logs codequest_backend`
2. Verify `frontend/.env` has correct UNRAID IP
3. Make sure port 8002 is accessible
4. Restart frontend: `docker-compose restart frontend`

### AI Hints Not Working

Check your Emergent LLM key in `backend/.env`:
```bash
cd /mnt/user/appdata/code-quest/backend
cat .env | grep EMERGENT_LLM_KEY
```

Key should look like: `sk-emergent-XXXXX`

---

## 📊 Parent Dashboard

Parents can track their child's progress via API:

```
http://YOUR_UNRAID_IP:8002/api/parent/children?parent_email=parent@example.com
```

Returns JSON with:
- Missions completed
- Current level and XP
- Achievements earned
- Last active time

---

## 🔐 Security Notes

1. **Change JWT_SECRET** - Use a random, unique string
2. **Firewall** - Consider restricting access to ports 8002 and 27018
3. **Backups** - Backup MongoDB data regularly:
   ```bash
   docker exec codequest_mongodb mongodump --out /backup
   ```

---

## 📁 File Structure

```
/mnt/user/appdata/code-quest/
├── backend/
│   ├── .env (your configuration)
│   ├── server.py
│   ├── missions.py
│   └── ...
├── frontend/
│   ├── .env (your configuration)
│   ├── src/
│   └── ...
├── docker-compose.yml
└── README.md
```

---

## 🎉 You're All Set!

Code Quest is now running on your UNRAID server!

**Access it at:** `http://YOUR_UNRAID_IP:3031`

Kids can now learn Python through fun adventures! 🚀

---

## 📞 Need Help?

- Check logs: `docker-compose logs -f`
- Restart services: `docker-compose restart`
- GitHub Issues: https://github.com/kghost310/code-quest/issues

Happy Coding! 🎮✨
