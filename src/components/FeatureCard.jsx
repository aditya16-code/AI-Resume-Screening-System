import { FaFileAlt, FaRobot, FaChartLine } from "react-icons/fa";

function FeatureCard() {
  return (
    <section className="py-20 bg-gray-100">

      <h2 className="text-4xl font-bold text-center mb-16">
        Why Choose ResumeAI?
      </h2>

      <div className="max-w-6xl mx-auto grid md:grid-cols-3 gap-10">

        <div className="bg-white p-8 rounded-xl shadow-lg text-center">
          <FaFileAlt className="text-5xl text-blue-600 mx-auto mb-5" />
          <h3 className="text-2xl font-semibold">Resume Parsing</h3>
          <p className="mt-3 text-gray-600">
            Extract skills, education and experience automatically.
          </p>
        </div>

        <div className="bg-white p-8 rounded-xl shadow-lg text-center">
          <FaRobot className="text-5xl text-blue-600 mx-auto mb-5" />
          <h3 className="text-2xl font-semibold">AI Matching</h3>
          <p className="mt-3 text-gray-600">
            Compare resumes with job descriptions using AI.
          </p>
        </div>

        <div className="bg-white p-8 rounded-xl shadow-lg text-center">
          <FaChartLine className="text-5xl text-blue-600 mx-auto mb-5" />
          <h3 className="text-2xl font-semibold">Candidate Ranking</h3>
          <p className="mt-3 text-gray-600">
            Rank candidates based on match score and skills.
          </p>
        </div>

      </div>

    </section>
  );
}

export default FeatureCard;