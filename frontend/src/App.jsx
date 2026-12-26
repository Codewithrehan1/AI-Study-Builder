
import { useState } from "react";

import Header from "./components/Header";
import FileUpload from "./components/FileUpload";
import Summary from "./components/Summary";
import MCQList from "./components/MCQList";

import { generateStudyMaterial } from "./services/api";

function App() {

  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function handleGenerate(file) {

    try {

      setLoading(true);
      setError("");
      setResult(null);

      const data = await generateStudyMaterial(file);

      setResult(data);

    } catch (error) {

      setError(
        error.response?.data?.detail ||
        "Something went wrong. Please try again."
      );

    } finally {

      setLoading(false);

    }

  }

  return (
    <div className="app-container">

      <Header />

      <FileUpload
        onGenerate={handleGenerate}
        loading={loading}
      />

      {error && <p>{error}</p>}

      {result && (
        <div>

          <Summary summary={result.summary} />

          <MCQList mcqs={result.mcqs} />

        </div>
      )}

    </div>
  );

}

export default App;
