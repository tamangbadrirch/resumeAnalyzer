"use client";

import { useState } from "react";

export default function Home() {
  const [resumeFile, setResumeFile] = useState<File | null>(null);
  const [jobDescription, setJobDescription] = useState("");
  const [result, setResult] = useState("");
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();

    if (!resumeFile || !jobDescription) {
      alert("Please upload a resume and enter a job description.");
      return;
    }

    const formData = new FormData();
    formData.append("resume", resumeFile);
    formData.append("job_description", jobDescription);

    setLoading(true);
    setResult("");

    try {
      const response = await fetch("http://127.0.0.1:8000/api/analyze", {
        method: "POST",
        body: formData,
      });

      const data = await response.json();
      setResult(data.result || "No result returned");
    } catch (error) {
      console.error("Error analyzing resume:", error);
      setResult("Something went wrong.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen p-8 font-sans flex flex-col items-center gap-6">
      <h1 className="text-2xl font-bold">Resume Analyzer</h1>
      <form
        onSubmit={handleSubmit}
        className="flex flex-col gap-4 w-full max-w-md"
      >
        {/* Hidden file input */}
        <input
          id="resumeInput"
          type="file"
          accept=".txt,.pdf"
          onChange={(e) => setResumeFile(e.target.files?.[0] || null)}
          className="hidden"
          required
        />

        {/* Styled button triggers hidden input */}
        <label
          htmlFor="resumeInput"
          className="inline-block cursor-pointer bg-blue-600 text-white py-2 px-4 rounded hover:bg-blue-700 w-max"
        >
          Choose File
        </label>

        {/* Show file name separately, smaller and lighter */}
        <span className="text-sm text-gray-600 ml-2">
          {resumeFile ? resumeFile.name : "No file chosen"}
        </span>

        <textarea
          placeholder="Paste job description here..."
          value={jobDescription}
          onChange={(e) => setJobDescription(e.target.value)}
          rows={6}
          className="p-2 border rounded"
          required
        />

        <button
          type="submit"
          disabled={loading}
          className="bg-blue-600 text-white py-2 rounded hover:bg-blue-700"
        >
          {loading ? "Analyzing..." : "Analyze Resume"}
        </button>
      </form>

      {result && (
        <div className="mt-6 p-4 border rounded bg-gray-50 w-full max-w-md">
          <h2 className="font-semibold mb-2">Analysis Result:</h2>
          <pre className="whitespace-pre-wrap text-sm">{result}</pre>
        </div>
      )}
    </div>
  );
}
