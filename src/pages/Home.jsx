import { useState } from "react";
import UploadJob from "../components/UploadJob";
import UploadResume from "../components/UploadResume";
import AnalyzeButton from "../components/AnalyzeButton";
import CandidateList from "../components/CandidateList";

function Home() {

  const [candidates, setCandidates] = useState([]);

  return (

    <div className="min-h-screen bg-gray-100">

      {/* Header */}

      <div className="bg-blue-700 text-white shadow-lg">

        <div className="max-w-7xl mx-auto px-8 py-6">

          <h1 className="text-4xl font-bold">
            AI Resume Screening & Candidate Ranking
          </h1>

          <p className="mt-2 text-blue-100">
            Upload resumes and a job description. AI automatically
            compares candidates and ranks them based on ATS score.
          </p>

        </div>

      </div>

      {/* Upload Section */}

      <div className="max-w-6xl mx-auto mt-10">

        <div className="bg-white rounded-xl shadow-md p-8">

          <h2 className="text-2xl font-bold mb-6">
            Upload Documents
          </h2>

          <UploadJob />

          <UploadResume />

          <div className="mt-6">

            <AnalyzeButton onAnalyze={setCandidates} />

          </div>

        </div>

      </div>

      {/* Results */}

      <div className="max-w-6xl mx-auto mt-10 mb-10">

        <div className="bg-white rounded-xl shadow-md p-8">

          <CandidateList candidates={candidates} />

        </div>

      </div>

    </div>

  );

}

export default Home;