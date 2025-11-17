# 📤 CODE QUEST - GitHub Deployment Instructions

## 🎯 Current Status

✅ Code Quest is ready to push to GitHub
✅ Git repository initialized with 27 files
✅ Port configuration updated for UNRAID (Frontend: 3031)
✅ All documentation created

---

## 📋 What You Need

1. **GitHub Account:** kghost310 (already have this)
2. **GitHub Personal Access Token** - You'll need this to push
3. **New Repository Name:** `code-quest` (recommended)

---

## 🔑 Step 1: Create GitHub Repository

### Option A: Via GitHub Website (Recommended)

1. Go to: https://github.com/kghost310
2. Click **"+"** → **"New repository"**
3. Repository name: **`code-quest`**
4. Description: "Kid-friendly Python learning game with 20 missions"
5. Keep it **Public** or **Private** (your choice)
6. ⚠️ **DO NOT** initialize with README, .gitignore, or license
7. Click **"Create repository"**

### Option B: Via GitHub CLI (If you have it)

```bash
gh repo create kghost310/code-quest --public
```

---

## 🚀 Step 2: Push Code to GitHub

You have **TWO options**:

### 🟢 Option A: Automatic Push Script (Easier)

On your **current development machine** (where Code Quest is):

```bash
cd /app/code-quest
./push-to-github.sh
```

The script will:
- ✅ Setup everything automatically
- ❓ Ask for GitHub username (press Enter to use: kghost310)
- ❓ Ask for repo name (press Enter to use: code-quest)
- 🔑 Ask for GitHub credentials when pushing

**When prompted for credentials:**
- Username: `kghost310`
- Password: **YOUR GITHUB PERSONAL ACCESS TOKEN** (not your password!)

### 🔵 Option B: Manual Push (If script doesn't work)

```bash
cd /app/code-quest

# Add remote
git remote add origin https://github.com/kghost310/code-quest.git

# Set main branch
git branch -M main

# Push
git push -u origin main
```

You'll be asked for:
- Username: `kghost310`
- Password: **YOUR GITHUB PERSONAL ACCESS TOKEN**

---

## 🔑 GitHub Personal Access Token

### If You Don't Have a Token:

1. Go to: https://github.com/settings/tokens
2. Click **"Generate new token (classic)"**
3. Name: `UNRAID-CodeQuest-Deploy`
4. Expiration: Choose (90 days or No expiration)
5. Check: ✅ **repo** (Full control of private repositories)
6. Scroll down and click **"Generate token"**
7. **⚠️ IMPORTANT: Copy the token NOW** (you won't see it again!)
8. Save it somewhere safe (password manager)

### If You Already Have a Token:

Use the same token from CYBER OPS deployment!

---

## ✅ Step 3: Verify Upload

After pushing, go to:

```
https://github.com/kghost310/code-quest
```

You should see:
- ✅ 27 files uploaded
- ✅ README.md displayed
- ✅ Backend and frontend folders
- ✅ docker-compose.yml
- ✅ UNRAID_SETUP.md

---

## 📥 Step 4: Deploy to UNRAID

Now SSH into your **UNRAID server**:

```bash
ssh root@YOUR_UNRAID_IP
```

Clone the repository:

```bash
cd /mnt/user/appdata
git clone https://github.com/kghost310/code-quest.git
cd code-quest
```

**Follow the complete setup guide:**

```bash
cat UNRAID_SETUP.md
```

Or see the quick version below ⬇️

---

## ⚡ Quick UNRAID Setup

```bash
# 1. Create backend .env
cd /mnt/user/appdata/code-quest/backend
cp .env.example .env
nano .env
# Edit: JWT_SECRET and EMERGENT_LLM_KEY
# Save: CTRL+X, Y, ENTER

# 2. Create frontend .env
cd ../frontend
cp .env.example .env
nano .env
# Edit: REACT_APP_BACKEND_URL=http://YOUR_UNRAID_IP:8002
# Save: CTRL+X, Y, ENTER

# 3. Start services
cd /mnt/user/appdata/code-quest
docker-compose up -d

# 4. Check status
docker-compose ps

# 5. Access the app
# Go to: http://YOUR_UNRAID_IP:3031
```

---

## 🎮 Port Configuration

**Code Quest Ports on UNRAID:**
- Frontend: `http://YOUR_UNRAID_IP:3031` 🌐
- Backend API: `http://YOUR_UNRAID_IP:8002` 🔧
- MongoDB: Port 27018 (internal) 🗄️

**CYBER OPS Ports (separate):**
- Frontend: Port 3030
- Backend: Port 8001
- MongoDB: Port 27017

**No conflicts!** Both apps can run simultaneously! 🎉

---

## 🐛 Troubleshooting

### Push Failed - Authentication

**Error:** "Authentication failed"

**Solution:**
1. Make sure you're using **Personal Access Token**, not password
2. Token must have **repo** permissions
3. Generate new token if needed: https://github.com/settings/tokens

### Push Failed - Remote Exists

**Error:** "remote origin already exists"

**Solution:**
```bash
cd /app/code-quest
git remote remove origin
git remote add origin https://github.com/kghost310/code-quest.git
git push -u origin main
```

### Repository Already Exists

If you already created a repo with README:

1. Delete the repo on GitHub
2. Create new empty repo (without README)
3. Push again

---

## 📝 Summary Checklist

- [ ] Create GitHub repository: `code-quest`
- [ ] Have GitHub Personal Access Token ready
- [ ] Run `./push-to-github.sh` or manual push
- [ ] Verify files on GitHub
- [ ] SSH to UNRAID server
- [ ] Clone repository to `/mnt/user/appdata/code-quest`
- [ ] Configure `.env` files
- [ ] Run `docker-compose up -d`
- [ ] Access at `http://UNRAID_IP:3031`
- [ ] Test the app!

---

## 🎉 Next Steps After Deployment

Once Code Quest is running on UNRAID:

1. **Test the App:**
   - Create test account
   - Complete first mission
   - Verify AI hints work
   - Check parent dashboard

2. **Phase 1 Enhancements:**
   - Add turtle graphics missions
   - Visual output panel
   - More interactive challenges

3. **Share with Kids:**
   - Create their accounts
   - Let them explore Candy Kingdom!
   - Track progress via parent dashboard

---

## 📞 Questions?

If anything goes wrong:
1. Check logs: `docker-compose logs -f`
2. Verify `.env` files are configured
3. Ensure ports 3031 and 8002 are available
4. Check UNRAID_SETUP.md for detailed troubleshooting

---

**Ready to push? Run the script!** 🚀

```bash
cd /app/code-quest
./push-to-github.sh
```

Let's get Code Quest on GitHub and UNRAID! 🎮✨
