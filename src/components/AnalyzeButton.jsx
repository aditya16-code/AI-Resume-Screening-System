import { useState } from "react";
import API from "../api/api";

function AnalyzeButton({ onAnalyze }) {

    const [loading, setLoading] = useState(false);

    const analyze = async () => {

        setLoading(true);

        try {

            const response = await API.get("/rank");

            onAnalyze(response.data);

        } catch (error) {

            console.error(error);

            alert("Analysis Failed");

        }

        setLoading(false);

    };

    return (

        <div className="my-6">

            <button

                onClick={analyze}

                className="bg-blue-700 text-white px-6 py-3 rounded hover:bg-blue-800"

            >

                {loading ? "Analyzing..." : "Analyze Candidates"}

            </button>

        </div>

    );

}

export default AnalyzeButton;