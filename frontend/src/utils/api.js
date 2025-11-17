import axios from 'axios';

const API_URL = process.env.REACT_APP_BACKEND_URL || 'http://localhost:8002';

const api = axios.create({
  baseURL: API_URL,
});

// Add token to requests
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Auth
export const register = (userData) => api.post('/api/register', userData);
export const login = (email, password) => api.post('/api/login', null, { params: { email, password } });

// Missions
export const getMissions = () => api.get('/api/missions');
export const getMission = (missionId) => api.get(`/api/missions/${missionId}`);
export const submitMission = (missionId, code) => 
  api.post(`/api/missions/${missionId}/submit`, { code });

// Hints
export const getHint = (missionId, userCode, errorMsg = null) =>
  api.post('/api/hints', { mission_id: missionId, user_code: userCode, error_msg: errorMsg });

// Profile
export const getProfile = () => api.get('/api/profile');
export const getWorlds = () => api.get('/api/worlds');

// Parent Dashboard
export const getChildrenProgress = (parentEmail) =>
  api.get('/api/parent/children', { params: { parent_email: parentEmail } });

export default api;
