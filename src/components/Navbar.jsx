import { Link } from "react-router-dom";

function Navbar() {
  return (
    <nav className="sticky top-0 z-50 bg-white shadow-md">
      <div className="max-w-7xl mx-auto flex items-center justify-between px-8 py-4">

        {/* Logo */}
        <Link to="/">
          <h1 className="text-3xl font-bold text-blue-600">
            ResumeAI
          </h1>
        </Link>

        {/* Navigation */}
        <div className="hidden md:flex items-center gap-8 text-gray-700 font-medium">

          <Link to="/" className="hover:text-blue-600">
            Home
          </Link>

          <Link to="/upload-resume" className="hover:text-blue-600">
            Upload Resume
          </Link>

          <Link to="/upload-job" className="hover:text-blue-600">
            Job Description
          </Link>

          <Link to="/dashboard" className="hover:text-blue-600">
            Dashboard
          </Link>

          <Link to="/ranking" className="hover:text-blue-600">
            Ranking
          </Link>

        </div>

        {/* Login Button */}
        <button className="bg-blue-600 text-white px-5 py-2 rounded-lg hover:bg-blue-700 transition">
          Login
        </button>

      </div>
    </nav>
  );
}

export default Navbar;