# 🚀 CODE QUEST: Adventure Through the Worlds

A fun, kid-friendly Python learning game for 10-year-olds! Learn coding through exciting adventures in magical worlds!

## 🎮 Game Features

### 4 Themed Worlds
- 🍭 **Candy Kingdom** - Learn print() and variables
- 🦕 **Dino Island** - Master math and numbers
- 🚀 **Space Station** - Explore lists and loops
- 🏰 **Magic Castle** - Conquer functions and logic

### Game Mechanics
- ✨ **20 Fun Missions** - Story-driven challenges
- 💎 **XP System** - Earn points and level up
- 🪙 **Coins** - Collect rewards
- 🏆 **Achievements** - Unlock special badges
- 🤖 **AI Hints** - Get helpful tips when stuck
- 👨‍👩‍👧 **Parent Dashboard** - Track your child's progress

## 🛠️ Tech Stack

- **Frontend**: React 18, Monaco Editor, Framer Motion
- **Backend**: FastAPI (Python), Emergent Integrations (AI)
- **Database**: MongoDB
- **Deployment**: Docker & Docker Compose

## 🚀 Quick Start

### Prerequisites
- Docker and Docker Compose installed
- Port 3001 (frontend) and 8002 (backend) available

### Installation

1. Navigate to the code-quest directory:
```bash
cd /path/to/code-quest
```

2. Start all services:
```bash
docker-compose up --build
```

3. Access the application:
- **Frontend**: http://localhost:3001
- **Backend API**: http://localhost:8002
- **API Docs**: http://localhost:8002/docs

### First Time Setup
1. Open http://localhost:3001
2. Click "Sign Up"
3. Create your account (add parent email for tracking)
4. Start your adventure!

## 📖 How to Play

1. **Choose Your World** - Start with Candy Kingdom (unlocked)
2. **Read the Story** - Each mission has a fun story
3. **Write Code** - Use the editor to solve challenges
4. **Run & Test** - Click "Run Code" to test your solution
5. **Get Hints** - Stuck? Click "Get Hint" for AI help
6. **Level Up** - Complete missions to earn XP and unlock worlds

## 🎯 Mission Structure

Each world has 5 missions:
- **Easy** ⭐ - Introduction to concepts
- **Medium** ⭐⭐ - Practice and combination
- **Hard** ⭐⭐⭐ - Challenge missions

## 👨‍👩‍👧 Parent Dashboard

Parents can track their child's progress:
- View completed missions
- Monitor time spent
- See earned achievements
- Track learning progress

Access via: `/api/parent/children?parent_email=YOUR_EMAIL`

## 🔒 Safety Features

- **No External Imports** - Code sandbox blocks dangerous operations
- **Input Disabled** - No `input()` function for security
- **Timeout Protection** - Code execution limited to 5 seconds
- **Kid-Friendly Errors** - Simple, encouraging error messages

## 📱 Features Coming Soon

- 🎨 Avatar customization
- 🎪 Mini-games between missions
- 🏅 Leaderboards (parent-approved)
- 📊 Detailed progress reports
- 🎁 Virtual rewards shop

## 🐛 Troubleshooting

### Services won't start?
```bash
docker-compose down
docker-compose up --build
```

### Port conflicts?
Edit `docker-compose.yml` to change ports:
- Frontend: Change `3001:3000` to `YOUR_PORT:3000`
- Backend: Change `8002:8002` to `YOUR_PORT:8002`

### AI hints not working?
Check that `EMERGENT_LLM_KEY` is set in `backend/.env`

## 🤝 Support

Having issues? Check these files:
- Backend logs: `docker logs codequest_backend`
- Frontend logs: `docker logs codequest_frontend`
- MongoDB logs: `docker logs codequest_mongodb`

## 🎉 Have Fun Learning!

Remember: Every expert coder started as a beginner. Keep trying, have fun, and happy coding! 🚀

---

Made with ❤️ for young coders everywhere!
