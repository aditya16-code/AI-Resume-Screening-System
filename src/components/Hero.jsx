import { Link } from "react-router-dom";

function Hero() {
  return (
    <section className="bg-gradient-to-r from-blue-700 via-indigo-700 to-purple-700 text-white">
      <div className="max-w-7xl mx-auto px-8 py-24 grid md:grid-cols-2 gap-12 items-center">

        {/* Left Section */}
        <div>
          <span className="bg-white/20 px-4 py-2 rounded-full text-sm">
            🚀 AI Powered Recruitment Platform
          </span>

          <h1 className="text-5xl md:text-6xl font-bold mt-6 leading-tight">
            Smart Resume Screening &
            <span className="text-yellow-300"> Candidate Ranking</span>
          </h1>

          <p className="mt-6 text-lg text-blue-100">
            Upload resumes, compare them with job descriptions,
            and let AI automatically identify the best candidates
            within seconds.
          </p>

          <div className="flex gap-4 mt-8">
            <Link
              to="/upload-resume"
              className="bg-white text-blue-700 px-6 py-3 rounded-lg font-semibold hover:bg-gray-200 transition"
            >
              Upload Resume
            </Link>

            <Link
              to="/upload-job"
              className="border border-white px-6 py-3 rounded-lg hover:bg-white hover:text-blue-700 transition"
            >
              Upload Job
            </Link>
          </div>
        </div>

        {/* Right Section */}
        <div className="flex justify-center">
          <div className="bg-white rounded-2xl shadow-2xl p-8 w-96 text-gray-800">

            <h2 className="text-2xl font-bold mb-6">
              AI Match Score
            </h2>

            <div className="space-y-4">

              <div className="flex justify-between">
                <span>Java</span>
                <span className="text-green-600 font-bold">✓</span>
              </div>

              <div className="flex justify-between">
                <span>React</span>
                <span className="text-green-600 font-bold">✓</span>
              </div>

              <div className="flex justify-between">
                <span>Python</span>
                <span className="text-green-600 font-bold">✓</span>
              </div>

              <div className="flex justify-between">
                <span>Machine Learning</span>
                <span className="text-red-500 font-bold">✗</span>
              </div>

              <hr />

              <div className="flex justify-between text-xl font-bold">
                <span>Overall Match</span>
                <span className="text-blue-600">92%</span>
              </div>

            </div>
          </div>
        </div>

      </div>
    </section>
  );
}

export default Hero;