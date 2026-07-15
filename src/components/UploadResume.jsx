import { useState } from "react";
import API from "../api/api";

function UploadResume() {

    const [file, setFile] = useState(null);

    const uploadResume = async () => {

        if (!file) {

            alert("Select a Resume");

            return;
        }

        const formData = new FormData();

        formData.append("resume", file);

        try {

            await API.post("/upload", formData);

            alert("Resume Uploaded Successfully");

        } catch (error) {

            alert("Upload Failed");

        }

    };

    return (

        <div className="mb-6">

            <label className="font-semibold block mb-2">
                Upload Resume
            </label>

            <input
                type="file"
                accept=".pdf"
                onChange={(e)=>setFile(e.target.files[0])}
            />

            <button
                onClick={uploadResume}
                className="ml-3 bg-blue-600 text-white px-5 py-2 rounded"
            >
                Upload
            </button>

        </div>

    );

}

export default UploadResume;