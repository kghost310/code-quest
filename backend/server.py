from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from motor.motor_asyncio import AsyncIOMotorClient
from passlib.context import CryptContext
from jose import JWTError, jwt
from datetime import datetime, timedelta, timezone
from dotenv import load_dotenv
import os
import uuid

from models import (
    UserCreate, User, MissionSubmit, MissionResult, 
    UserProgress, ChildProgress, HintRequest
)
from missions import get_all_missions, get_mission_by_id, get_missions_by_world
from code_executor import execute_code, check_output
from ai_hints import get_kid_friendly_hint, get_encouragement_message

load_dotenv()

# ===== Configuration =====
app = FastAPI(title="Code Quest API")

# CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Security
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
security = HTTPBearer()
SECRET_KEY = os.getenv("JWT_SECRET", "code_quest_secret_key")
ALGORITHM = "HS256"

# Database
MONGO_URL = os.getenv("MONGO_URL", "mongodb://localhost:27017/codequest")
client = AsyncIOMotorClient(MONGO_URL)
db = client.get_database()

# ===== Helper Functions =====
def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(days=7)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    try:
        token = credentials.credentials
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: str = payload.get("sub")
        if user_id is None:
            raise HTTPException(status_code=401, detail="Invalid token")
        
        user = await db.users.find_one({"user_id": user_id})
        if user is None:
            raise HTTPException(status_code=401, detail="User not found")
        
        return User(**user)
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")

def calculate_level(xp: int) -> int:
    """Simple level calculation: 100 XP per level"""
    return (xp // 100) + 1

# ===== Authentication Endpoints =====
@app.post("/api/register")
async def register(user_data: UserCreate):
    # Check if user exists
    existing = await db.users.find_one({"email": user_data.email})
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    # Create user
    user_id = str(uuid.uuid4())
    user_dict = {
        "user_id": user_id,
        "email": user_data.email,
        "username": user_data.username,
        "password": hash_password(user_data.password),
        "parent_email": user_data.parent_email,
        "level": 1,
        "xp": 0,
        "total_coins": 0,
        "current_world": 1,
        "completed_missions": [],
        "achievements": [],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "avatar": "🧑‍💻"
    }
    
    await db.users.insert_one(user_dict)
    
    # Create token
    token = create_access_token({"sub": user_id})
    
    return {
        "token": token,
        "user": User(**{k: v for k, v in user_dict.items() if k != "password"})
    }

@app.post("/api/login")
async def login(email: str, password: str):
    user = await db.users.find_one({"email": email})
    if not user or not verify_password(password, user["password"]):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    
    token = create_access_token({"sub": user["user_id"]})
    
    return {
        "token": token,
        "user": User(**{k: v for k, v in user.items() if k != "password"})
    }

# ===== Mission Endpoints =====
@app.get("/api/missions")
async def get_missions(current_user: User = Depends(get_current_user)):
    """Get all missions with completion status"""
    missions = get_all_missions()
    
    for mission in missions:
        mission["completed"] = mission["id"] in current_user.completed_missions
        mission["locked"] = mission["world_number"] > current_user.current_world
    
    return missions

@app.get("/api/missions/{mission_id}")
async def get_mission(mission_id: str, current_user: User = Depends(get_current_user)):
    """Get specific mission details"""
    mission = get_mission_by_id(mission_id)
    if not mission:
        raise HTTPException(status_code=404, detail="Mission not found")
    
    mission["completed"] = mission_id in current_user.completed_missions
    mission["locked"] = mission["world_number"] > current_user.current_world
    
    return mission

@app.post("/api/missions/{mission_id}/submit")
async def submit_mission(
    mission_id: str, 
    submission: MissionSubmit,
    current_user: User = Depends(get_current_user)
):
    """Submit code for a mission"""
    mission = get_mission_by_id(mission_id)
    if not mission:
        raise HTTPException(status_code=404, detail="Mission not found")
    
    # Check if mission is locked
    if mission["world_number"] > current_user.current_world:
        raise HTTPException(status_code=403, detail="Mission is locked")
    
    # Execute code
    result = execute_code(submission.code)
    
    if not result["success"]:
        return MissionResult(
            success=False,
            output=result["output"],
            error=result["error"],
            xp_earned=0,
            coins_earned=0
        )
    
    # Check if output matches expected
    test_case = mission["test_cases"][0]  # For kids, we'll use simple single test
    output_correct = check_output(result["output"], test_case["expected_output"])
    
    if not output_correct:
        return MissionResult(
            success=False,
            output=result["output"],
            error=f"🤔 Your code ran, but the output doesn't match!\n\nExpected: {test_case['expected_output']}\nYou got: {result['output']}\n\nTry again!",
            xp_earned=0,
            coins_earned=0
        )
    
    # Success! Award XP and coins
    xp_earned = mission["xp_reward"]
    coins_earned = mission["coins"]
    
    # Check if already completed (no double rewards)
    already_completed = mission_id in current_user.completed_missions
    if already_completed:
        xp_earned = 0
        coins_earned = 0
    
    # Update user
    new_xp = current_user.xp + xp_earned
    new_coins = current_user.total_coins + coins_earned
    old_level = current_user.level
    new_level = calculate_level(new_xp)
    level_up = new_level > old_level
    
    # Check for world completion and unlock next world
    completed_missions = current_user.completed_missions.copy()
    if mission_id not in completed_missions:
        completed_missions.append(mission_id)
    
    # Check if world is completed
    current_world_missions = get_missions_by_world(mission["world_number"])
    world_completed = all(m["id"] in completed_missions for m in current_world_missions)
    new_current_world = current_user.current_world
    
    if world_completed and mission["world_number"] == current_user.current_world:
        new_current_world = current_user.current_world + 1
    
    # Check for achievements
    achievement = None
    if len(completed_missions) == 1:
        achievement = "🌟 First Mission Complete!"
    elif len(completed_missions) == 5:
        achievement = "🏆 5 Mission Streak!"
    elif world_completed:
        achievement = f"👑 {mission['world']} Champion!"
    
    # Update database
    await db.users.update_one(
        {"user_id": current_user.user_id},
        {
            "$set": {
                "xp": new_xp,
                "total_coins": new_coins,
                "level": new_level,
                "completed_missions": completed_missions,
                "current_world": new_current_world
            }
        }
    )
    
    # Save progress
    progress_dict = {
        "user_id": current_user.user_id,
        "mission_id": mission_id,
        "completed": True,
        "attempts": 1,
        "best_code": submission.code,
        "completed_at": datetime.now(timezone.utc).isoformat()
    }
    await db.progress.insert_one(progress_dict)
    
    return MissionResult(
        success=True,
        output=result["output"],
        error="",
        xp_earned=xp_earned,
        coins_earned=coins_earned,
        level_up=level_up,
        new_level=new_level,
        achievement_unlocked=achievement
    )

# ===== AI Hints Endpoint =====
@app.post("/api/hints")
async def get_hint(
    hint_request: HintRequest,
    current_user: User = Depends(get_current_user)
):
    """Get AI-powered hint for a mission"""
    mission = get_mission_by_id(hint_request.mission_id)
    if not mission:
        raise HTTPException(status_code=404, detail="Mission not found")
    
    hint = await get_kid_friendly_hint(
        mission, 
        hint_request.user_code, 
        hint_request.error_msg
    )
    
    return {"hint": hint}

# ===== User Progress Endpoints =====
@app.get("/api/profile")
async def get_profile(current_user: User = Depends(get_current_user)):
    """Get user profile and stats"""
    total_missions = len(get_all_missions())
    completed_count = len(current_user.completed_missions)
    
    return {
        "user": current_user,
        "stats": {
            "total_missions": total_missions,
            "completed_missions": completed_count,
            "completion_percentage": int((completed_count / total_missions) * 100)
        }
    }

@app.get("/api/worlds")
async def get_worlds(current_user: User = Depends(get_current_user)):
    """Get world information with unlock status"""
    worlds = [
        {"number": 1, "name": "Candy Kingdom", "emoji": "🍭", "theme": "Print & Variables"},
        {"number": 2, "name": "Dino Island", "emoji": "🦕", "theme": "Math & Numbers"},
        {"number": 3, "name": "Space Station", "emoji": "🚀", "theme": "Lists & Loops"},
        {"number": 4, "name": "Magic Castle", "emoji": "🏰", "theme": "Functions & Logic"}
    ]
    
    for world in worlds:
        world["unlocked"] = world["number"] <= current_user.current_world
        world_missions = get_missions_by_world(world["number"])
        completed = sum(1 for m in world_missions if m["id"] in current_user.completed_missions)
        world["completed"] = completed
        world["total"] = len(world_missions)
    
    return worlds

# ===== Parent Dashboard =====
@app.get("/api/parent/children")
async def get_children_progress(parent_email: str):
    """Get progress for all children registered under parent email"""
    children = await db.users.find({"parent_email": parent_email}).to_list(length=None)
    
    progress_list = []
    total_missions = len(get_all_missions())
    
    for child in children:
        progress_list.append(ChildProgress(
            child_username=child["username"],
            child_email=child["email"],
            level=child["level"],
            xp=child["xp"],
            total_coins=child["total_coins"],
            current_world=child["current_world"],
            missions_completed=len(child["completed_missions"]),
            total_missions=total_missions,
            achievements=child["achievements"],
            last_active=child.get("last_active", child["created_at"]),
            time_spent_minutes=0
        ))
    
    return progress_list

# ===== Health Check =====
@app.get("/api/health")
async def health_check():
    return {"status": "healthy", "service": "Code Quest API"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8002)
