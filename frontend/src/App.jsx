import { useState } from "react";
import axios from "axios";
import AnimatedBackground from "./components/AnimatedBackground";

import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  CartesianGrid
} from "recharts";

function App() {

  const [file, setFile] = useState(null);
  const [resumeId, setResumeId] = useState(null);
  const [recommendations, setRecommendations] = useState([]);
  const [savedJobs, setSavedJobs] = useState([]);

  // Upload Resume
  const uploadResume = async () => {

    if (!file) {
      alert("Select resume first");
      return;
    }

    const formData = new FormData();
    formData.append("file", file);

    const response = await axios.post(
      "http://127.0.0.1:8000/upload-resume",
      formData
    );

    setResumeId(response.data.resume_id);

    alert("Resume uploaded successfully");
  };

  // Get recommendations
  const getRecommendations = async () => {

    if (!resumeId) {
      alert("Upload resume first");
      return;
    }

    const response = await axios.get(
      `http://127.0.0.1:8000/recommend/${resumeId}`
    );

    setRecommendations(response.data.recommendations);
  };

  // Save job
  const saveJob = async (job) => {

    await axios.post(
      "http://127.0.0.1:8000/save-job",
      job
    );

    alert("Job saved!");
  };

  // Load saved jobs
  const loadSavedJobs = async () => {

    const response = await axios.get(
      "http://127.0.0.1:8000/saved-jobs"
    );

    setSavedJobs(response.data);
  };

  return (

    <div style={{
      minHeight: "100vh",
      display: "flex",
      flexDirection: "column",
      alignItems: "center",
      color: "white"
    }}>

      <AnimatedBackground />

      {/* HEADER */}
      <h1 style={{
        fontSize: "42px",
        marginTop: "40px"
      }}>
        🤖 AI Job Optimizer
      </h1>


      {/* UPLOAD SECTION */}
      <div style={{
        marginTop: "20px",
        display: "flex",
        flexDirection: "column",
        alignItems: "center",
        gap: "10px"
      }}>

        <input
          type="file"
          onChange={(e) => setFile(e.target.files[0])}
        />

        <button
          onClick={uploadResume}
          style={buttonBlue}
        >
          Upload Resume
        </button>

        <button
          onClick={getRecommendations}
          style={buttonGreen}
        >
          Get Recommendations
        </button>

        <button
          onClick={loadSavedJobs}
          style={buttonPurple}
        >
          View Saved Jobs
        </button>

      </div>


      {/* CHART */}
      {recommendations.length > 0 && (

        <div style={{ marginTop: "40px" }}>

          <h2>Match Chart</h2>

          <BarChart
            width={600}
            height={300}
            data={recommendations}
          >

            <CartesianGrid strokeDasharray="3 3" />

            <XAxis dataKey="job_title" stroke="#fff" />

            <YAxis stroke="#fff" />

            <Tooltip />

            <Bar
              dataKey="match_percentage"
              fill="#00ff99"
            />

          </BarChart>

        </div>

      )}


      {/* RECOMMENDED JOBS */}
      {recommendations.length > 0 && (

        <div style={{
          marginTop: "40px",
          width: "600px"
        }}>

          <h2>Recommended Jobs</h2>

          {recommendations.map((job, index) => (

            <div
              key={index}
              style={card}
            >

              <h3>{job.job_title}</h3>

              <p>{job.company}</p>

              <p>Match: {job.match_percentage}%</p>

              <button
                onClick={() => saveJob(job)}
                style={buttonPurple}
              >
                Save Job
              </button>

            </div>

          ))}

        </div>

      )}


      {/* SAVED JOBS */}
      {savedJobs.length > 0 && (

        <div style={{
          marginTop: "40px",
          width: "600px"
        }}>

          <h2>Saved Jobs</h2>

          {savedJobs.map((job, index) => (

            <div key={index} style={card}>

              <h3>{job.job_title}</h3>

              <p>{job.company}</p>

              <p>Match: {job.match_percentage}%</p>

            </div>

          ))}

        </div>

      )}

    </div>

  );

}

export default App;


// STYLES

const card = {
  background: "rgba(255,255,255,0.1)",
  padding: "15px",
  margin: "10px 0",
  borderRadius: "10px"
};

const buttonBlue = {
  padding: "10px 20px",
  background: "blue",
  color: "white",
  border: "none",
  borderRadius: "5px"
};

const buttonGreen = {
  padding: "10px 20px",
  background: "green",
  color: "white",
  border: "none",
  borderRadius: "5px"
};

const buttonPurple = {
  padding: "10px 20px",
  background: "purple",
  color: "white",
  border: "none",
  borderRadius: "5px"
};
