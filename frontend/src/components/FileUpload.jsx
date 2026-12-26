
import { useState } from "react";

function FileUpload({ onGenerate, loading }) {

  const [file, setFile] = useState(null);

  function handleFileChange(event) {

    const selectedFile = event.target.files[0];

    if (selectedFile) {
      setFile(selectedFile);
    }

  }

  function removeFile() {
    setFile(null);
  }

  function handleGenerate() {
    if (file) {
      onGenerate(file);
    }
  }

  return (
    <div className="upload-container">

      <h2>Upload Your Lecture Notes</h2>

      <p>Select your PDF or TXT file</p>

      <input
        type="file"
        accept=".pdf,.txt"
        onChange={handleFileChange}
      />

      {file && (
        <div>
          <p>Selected File: {file.name}</p>

          <button onClick={removeFile} disabled={loading}>
            Remove File
          </button>

          <button onClick={handleGenerate} disabled={loading}>
            {loading ? "Generating..." : "Generate Study Material"}
          </button>
        </div>
      )}

    </div>
  );
}

export default FileUpload;

