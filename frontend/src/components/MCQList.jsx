import ReactMarkdown from "react-markdown";

function MCQList({ mcqs }) {
  return (
    <div className="mcq-container">
      <h2>Generated MCQs</h2>

      <ReactMarkdown>
        {mcqs}
      </ReactMarkdown>
    </div>
  );
}

export default MCQList;