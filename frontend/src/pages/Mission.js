import React, { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import Editor from '@monaco-editor/react';
import { getMission, submitMission, getHint } from '../utils/api';

function Mission({ user }) {
  const { missionId } = useParams();
  const navigate = useNavigate();
  
  const [mission, setMission] = useState(null);
  const [code, setCode] = useState('');
  const [output, setOutput] = useState('');
  const [isError, setIsError] = useState(false);
  const [loading, setLoading] = useState(false);
  const [showSuccess, setShowSuccess] = useState(false);
  const [result, setResult] = useState(null);
  const [hint, setHint] = useState('');
  const [loadingHint, setLoadingHint] = useState(false);

  useEffect(() => {
    fetchMission();
  }, [missionId]);

  const fetchMission = async () => {
    try {
      const response = await getMission(missionId);
      setMission(response.data);
      setCode(response.data.starter_code || '# Start coding here!\n');
      setOutput('');
      setIsError(false);
      setHint('');
    } catch (error) {
      console.error('Error fetching mission:', error);
    }
  };

  const handleRunCode = async () => {
    setLoading(true);
    setOutput('🔄 Running your code...');
    setIsError(false);
    setHint('');

    try {
      const response = await submitMission(missionId, code);
      const data = response.data;

      if (data.success) {
        setOutput(`✅ Success!\n\n${data.output}\n\n🎉 You earned ${data.xp_earned} XP and ${data.coins_earned} coins!`);
        setIsError(false);
        setResult(data);
        setShowSuccess(true);
      } else {
        setOutput(data.error || 'Something went wrong!');
        setIsError(true);
      }
    } catch (error) {
      setOutput('❌ Error connecting to server!');
      setIsError(true);
    } finally {
      setLoading(false);
    }
  };

  const handleGetHint = async () => {
    setLoadingHint(true);
    try {
      const response = await getHint(missionId, code, isError ? output : null);
      setHint(response.data.hint);
    } catch (error) {
      setHint('💡 Try reading the instructions carefully!');
    } finally {
      setLoadingHint(false);
    }
  };

  const handleNextMission = () => {
    setShowSuccess(false);
    // Navigate to dashboard to choose next mission
    navigate('/dashboard');
  };

  if (!mission) {
    return <div className="loading">⏳ Loading mission...</div>;
  }

  return (
    <div className="mission-container">
      {/* Success Modal */}
      {showSuccess && (
        <div className="modal-overlay" onClick={() => setShowSuccess(false)}>
          <div className="modal-content" onClick={(e) => e.stopPropagation()}>
            <div className="modal-emoji">🎉</div>
            <h2 className="modal-title">Mission Complete!</h2>
            <p style={{ fontSize: '1.2rem', marginBottom: '1rem' }}>
              Amazing work, young coder! 🚀
            </p>
            <div className="modal-rewards">
              <div className="reward-item">+{result?.xp_earned} XP 💎</div>
              <div className="reward-item">+{result?.coins_earned} Coins 🪙</div>
            </div>
            {result?.level_up && (
              <div style={{
                background: 'linear-gradient(135deg, #ffeaa7 0%, #fdcb6e 100%)',
                padding: '1rem',
                borderRadius: '15px',
                marginBottom: '1rem'
              }}>
                <h3 style={{ fontSize: '1.5rem' }}>
                  ⭐ LEVEL UP! ⭐
                </h3>
                <p>You are now Level {result.new_level}!</p>
              </div>
            )}
            {result?.achievement_unlocked && (
              <div style={{
                background: 'linear-gradient(135deg, #f093fb 0%, #f5576c 100%)',
                color: 'white',
                padding: '1rem',
                borderRadius: '15px',
                marginBottom: '1rem'
              }}>
                <h3>🏆 Achievement Unlocked!</h3>
                <p>{result.achievement_unlocked}</p>
              </div>
            )}
            <button
              className="btn btn-primary"
              style={{ fontSize: '1.2rem' }}
              onClick={handleNextMission}
            >
              🌟 Back to Dashboard
            </button>
          </div>
        </div>
      )}

      {/* Mission Header */}
      <div className="mission-header">
        <p className="mission-world">{mission.world} - Level {mission.level}</p>
        <h1 className="mission-title">{mission.title}</h1>
        <div className="mission-story">{mission.story}</div>
        <div className="mission-instructions">
          <h3>🎯 Your Mission:</h3>
          <p style={{ fontSize: '1.1rem' }}>{mission.instructions}</p>
        </div>
        <div style={{ display: 'flex', gap: '1rem', marginTop: '1rem' }}>
          <div style={{
            background: '#e3f2fd',
            padding: '0.5rem 1rem',
            borderRadius: '10px'
          }}>
            Difficulty: {mission.difficulty === 'easy' ? '⭐' : mission.difficulty === 'medium' ? '⭐⭐' : '⭐⭐⭐'}
          </div>
          <div style={{
            background: '#fff3e0',
            padding: '0.5rem 1rem',
            borderRadius: '10px'
          }}>
            Reward: {mission.xp_reward} XP 💎 + {mission.coins} Coins 🪙
          </div>
        </div>
      </div>

      {/* Mission Grid */}
      <div className="mission-grid">
        {/* Code Editor */}
        <div className="editor-panel">
          <div className="panel-header">
            <h3>✍️ Your Code</h3>
          </div>
          <div className="editor-wrapper">
            <Editor
              height="400px"
              defaultLanguage="python"
              value={code}
              onChange={(value) => setCode(value || '')}
              theme="vs-light"
              options={{
                fontSize: 16,
                minimap: { enabled: false },
                scrollBeyondLastLine: false,
                lineNumbers: 'on',
                glyphMargin: false
              }}
            />
          </div>
        </div>

        {/* Output Panel */}
        <div className="output-panel">
          <div className="panel-header">
            <h3>📺 Output</h3>
          </div>
          <div className={`output-box ${isError ? 'error' : 'success'}`}>
            {output || '👋 Run your code to see the output here!'}
          </div>
          {hint && (
            <div className="hint-box">
              <h4>💡 Hint for You:</h4>
              <p>{hint}</p>
            </div>
          )}
        </div>
      </div>

      {/* Action Buttons */}
      <div className="mission-actions">
        <button
          className="btn btn-primary"
          onClick={handleRunCode}
          disabled={loading}
          style={{ fontSize: '1.2rem', padding: '1rem 2rem' }}
        >
          {loading ? '⏳ Running...' : '▶️ Run Code'}
        </button>
        <button
          className="btn btn-warning"
          onClick={handleGetHint}
          disabled={loadingHint}
          style={{ fontSize: '1.2rem', padding: '1rem 2rem' }}
        >
          {loadingHint ? '🤔 Thinking...' : '💡 Get Hint'}
        </button>
        <button
          className="btn btn-success"
          onClick={() => navigate('/dashboard')}
          style={{ fontSize: '1.2rem', padding: '1rem 2rem' }}
        >
          🏠 Back to Dashboard
        </button>
      </div>
    </div>
  );
}

export default Mission;
