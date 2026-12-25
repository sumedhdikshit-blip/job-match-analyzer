import { useState } from 'react'

export default function App() {
  const [resume, setResume] = useState('')
  const [job, setJob] = useState('')
  const [result, setResult] = useState(null)
  const [message, setMessage] = useState('')

  async function analyze() {
    setResult(null)
    setMessage('Analyzing...')
    try {
      const response = await fetch('http://localhost:8000/analyze', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ resume, job }),
      })
      if (!response.ok) throw new Error()
      setResult(await response.json())
      setMessage('')
    } catch {
      setMessage('Could not reach the backend. Is FastAPI running?')
    }
  }

  return (
    <main>
      <h1>AI-Powered Job Match & Skill-Gap Analyzer</h1>

      <label>Your resume</label>
      <textarea value={resume} onChange={(e) => setResume(e.target.value)} />

      <label>Job description</label>
      <textarea value={job} onChange={(e) => setJob(e.target.value)} />

      <button onClick={analyze} disabled={!resume || !job}>Analyze</button>

      <p>{message}</p>

      {result && (
        <section>
          <h2>Match score: {result.score}%</h2>
          <p><b>Matched:</b> {result.matched.join(', ') || 'None'}</p>
          <p><b>Missing:</b> {result.missing.join(', ') || 'None'}</p>
        </section>
      )}
    </main>
  )
}