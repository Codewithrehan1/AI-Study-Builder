import ReactMarkdown from "react-markdown";

function Summary({ summary }) {
  return (
    <div className="summary-container">
      <h2>AI Generated Summary</h2>

      <ReactMarkdown>
        {summary}
      </ReactMarkdown>
    </div>
  );
}

export default Summary;