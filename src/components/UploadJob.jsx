import { useState } from "react";
import API from "../api/api";

function UploadJob() {

    const [file,setFile]=useState(null);

    const uploadJob=async()=>{

        if(!file){

            alert("Select Job Description");

            return;
        }

        const formData=new FormData();

        formData.append("job",file);

        try{

            await API.post("/upload-job",formData);

            alert("Job Description Uploaded");

        }

        catch{

            alert("Upload Failed");

        }

    }

    return(

        <div className="mb-6">

            <label className="font-semibold block mb-2">
                Upload Job Description
            </label>

            <input
                type="file"
                accept=".txt"
                onChange={(e)=>setFile(e.target.files[0])}
            />

            <button
                onClick={uploadJob}
                className="ml-3 bg-green-600 text-white px-5 py-2 rounded"
            >
                Upload
            </button>

        </div>

    )

}

export default UploadJob;