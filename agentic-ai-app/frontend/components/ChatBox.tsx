import { useState } from 'react';

export default function ChatBox() {
  const [resume, setResume] = useState<File | null>(null);
  const [jobDesc, setJobDesc] = useState('');
  const [response, setResponse] = useState('');

  const handleSubmit = async () => {
    if (!resume) return;

    const formData = new FormData();
    formData.append('resume', resume);
    formData.append('job_description', jobDesc);

    try {
      const apiUrl = process.env.NODE_ENV === 'production' 
        ? `${process.env.NEXT_PUBLIC_API_URL}/api/analyze`
        : 'http://localhost:8000/api/analyze';
        
      const res = await fetch(apiUrl, {
        method: 'POST',
        body: formData,
      });

      if (!res.ok) throw new Error("Server error");

      const data = await res.json();
      setResponse(data.result);
    } catch (err) {
      setResponse("Error analyzing resume. Please try again.");
    }
  };

  return (
    <div style={{ maxWidth: '600px', margin: 'auto', padding: '2rem' }}>
      <h2>Paste Job Description</h2>
      <textarea
        rows={5}
        style={{ width: '100%' }}
        placeholder="Paste job description here..."
        onChange={(e) => setJobDesc(e.target.value)}
      />
      <h2>Upload Resume (.txt or .pdf)</h2>
      <input
        type="file"
        accept=".txt"
        onChange={(e) => setResume(e.target.files?.[0] || null)}
      />
      <br /><br />
      <button onClick={handleSubmit}>Analyze</button>
      <hr />
      <pre style={{ whiteSpace: 'pre-wrap', backgroundColor: '#f9f9f9', padding: '1rem' }}>{response}</pre>
    </div>
  );
}
