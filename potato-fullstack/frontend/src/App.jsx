import { useEffect, useMemo, useState } from "react";
import "./App.css";

const API_URL = import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";

export default function App() {
  const [showLanding, setShowLanding] = useState(true);
  const [file, setFile] = useState(null);
  const [preview, setPreview] = useState(null);
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState("");
  const [apiStatus, setApiStatus] = useState("checking");
  const [apiInfo, setApiInfo] = useState(null);

  useEffect(() => {
    let active = true;

    const checkHealth = async () => {
      try {
        const res = await fetch(`${API_URL}/health`);
        if (!res.ok) {
          throw new Error("Health endpoint unavailable");
        }
        const data = await res.json();
        if (active) {
          setApiInfo(data);
          setApiStatus("online");
        }
      } catch {
        if (active) {
          setApiStatus("offline");
        }
      }
    };

    checkHealth();
    return () => {
      active = false;
    };
  }, []);

  const onPick = (e) => {
    const f = e.target.files?.[0];
    setFile(f || null);
    setResult(null);
    setError("");
    setPreview((oldPreview) => {
      if (oldPreview) URL.revokeObjectURL(oldPreview);
      return f ? URL.createObjectURL(f) : null;
    });
  };

  const onReset = () => {
    if (preview) URL.revokeObjectURL(preview);
    setFile(null);
    setPreview(null);
    setResult(null);
    setError("");
  };

  const onPredict = async () => {
    if (!file) return setError("Please choose an image first.");
    setLoading(true);
    setError("");
    setResult(null);

    try {
      const form = new FormData();
      form.append("file", file);

      const res = await fetch(`${API_URL}/predict`, {
        method: "POST",
        body: form,
      });

      if (!res.ok) {
        const t = await res.text();
        throw new Error(t || "Prediction failed");
      }

      const data = await res.json();
      setResult(data);
    } catch (e) {
      setError(e.message);
    } finally {
      setLoading(false);
    }
  };

  const sortedProbabilities = useMemo(() => {
    if (!result?.probs) return [];
    return Object.entries(result.probs).sort((a, b) => b[1] - a[1]);
  }, [result]);

  const formatLabel = (label) => label.replace(/___/g, " - ").replace(/_/g, " ");

  return (
    <main className="page">
      {showLanding ? (
        <section className="card landing-card">
          <p className="landing-tag">Potato AI Vision</p>
          <h1>Smart Potato Leaf Disease Detection</h1>
          <p className="landing-text">
            Launch the classifier in one click, upload a potato leaf image, and receive
            prediction results for Early Blight, Late Blight, or Healthy with confidence scores.
          </p>
          <button className="enter-btn" onClick={() => setShowLanding(false)}>
            Open Classifier
          </button>
        </section>
      ) : (
      <section className="card">
        <div className="card-header">
          <h1>Potato Leaf Disease Classifier</h1>
          <p>Upload one leaf image and get model prediction with class probabilities.</p>
          <div className={`status status-${apiStatus}`}>
            <span className="dot" />
            <span>
              API: {apiStatus === "checking" ? "Checking..." : apiStatus === "online" ? "Online" : "Offline"}
            </span>
          </div>
          {apiInfo?.classes?.length > 0 && (
            <div className="class-chips">
              {apiInfo.classes.map((cls) => (
                <span key={cls} className="chip">{formatLabel(cls)}</span>
              ))}
            </div>
          )}
        </div>

        <div className="layout-grid">
          <div className="panel upload-panel">
            <h2>1. Upload</h2>
            <label className="file-picker">
              <input type="file" accept="image/*" onChange={onPick} />
              <span>{file ? file.name : "Choose a potato leaf image"}</span>
            </label>

            <div className="buttons">
              <button onClick={onPredict} disabled={loading || !file}>
                {loading ? "Predicting..." : "Predict"}
              </button>
              <button type="button" className="secondary" onClick={onReset}>
                Reset
              </button>
            </div>

            {error && <p className="error">{error}</p>}

            <div className="panel-note">
              <strong>Tip:</strong> Use a clear leaf image with minimal blur for better prediction confidence.
            </div>
          </div>

          <div className="panel preview-panel">
            <h2>2. Preview</h2>
            {preview ? (
              <div className="preview-wrap">
                <img src={preview} alt="Leaf preview" className="preview" />
              </div>
            ) : (
              <div className="preview-empty">No image selected yet.</div>
            )}
          </div>
        </div>

        {result && (
          <div className="result-grid">
            <div className="result summary">
              <h2>3. Prediction Summary</h2>
              <p className="prediction-name">{formatLabel(result.prediction)}</p>
              <p className="confidence-pill">Confidence: {(result.confidence * 100).toFixed(2)}%</p>
            </div>

            <div className="result scores">
              <h3>Class Probabilities</h3>
              <ul className="prob-list">
                {sortedProbabilities.map(([label, score]) => (
                  <li key={label}>
                    <div className="prob-head">
                      <span>{formatLabel(label)}</span>
                      <span>{(score * 100).toFixed(2)}%</span>
                    </div>
                    <div className="bar-track">
                      <div className="bar-fill" style={{ width: `${(score * 100).toFixed(2)}%` }} />
                    </div>
                  </li>
                ))}
              </ul>
            </div>
          </div>
        )}

        <div className="footer-actions">
          <button type="button" className="secondary" onClick={() => setShowLanding(true)}>
            Back to Home
          </button>
        </div>
      </section>
      )}
    </main>
  );
}