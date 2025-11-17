from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime

# ===== User Models =====
class UserBase(BaseModel):
    email: str
    username: str
    
class UserCreate(UserBase):
    password: str
    parent_email: Optional[str] = None
    
class User(UserBase):
    user_id: str
    level: int = 1
    xp: int = 0
    total_coins: int = 0
    current_world: int = 1
    completed_missions: List[str] = []
    achievements: List[str] = []
    created_at: str
    avatar: str = "🧑‍💻"
    
    class Config:
        populate_by_name = True

# ===== Mission Models =====
class MissionSubmit(BaseModel):
    code: str
    
class MissionResult(BaseModel):
    success: bool
    output: str
    error: str = ""
    xp_earned: int = 0
    coins_earned: int = 0
    level_up: bool = False
    new_level: int = 0
    achievement_unlocked: Optional[str] = None
    
# ===== Progress Models =====
class UserProgress(BaseModel):
    user_id: str
    mission_id: str
    completed: bool
    attempts: int
    best_code: str
    completed_at: Optional[str] = None
    
# ===== Parent Dashboard Models =====
class ChildProgress(BaseModel):
    child_username: str
    child_email: str
    level: int
    xp: int
    total_coins: int
    current_world: int
    missions_completed: int
    total_missions: int
    achievements: List[str]
    last_active: str
    time_spent_minutes: int = 0
    
# ===== Achievement Models =====
class Achievement(BaseModel):
    id: str
    title: str
    description: str
    emoji: str
    unlocked: bool = False
    unlocked_at: Optional[str] = None

# ===== Hint Request =====
class HintRequest(BaseModel):
    mission_id: str
    user_code: str
    error_msg: Optional[str] = None
