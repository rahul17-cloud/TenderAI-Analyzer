import React, { useState } from "react";
import axios from "axios";
import { motion, AnimatePresence } from "framer-motion";
import { FileUp, Loader2, ShieldCheck, FileText, ChevronRight } from "lucide-react";

import DecisionCard from "./DecisionCard";
import CriteriaTable from "./CriteriaTable";
import EvidencePanel from "./EvidencePanel";

function UploadForm() {
  const [tenderFile, setTenderFile] = useState(null);
  const [bidderFile, setBidderFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);

  const apiBaseUrl = process.env.REACT_APP_API_URL || "http://127.0.0.1:8000";

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!tenderFile || !bidderFile) {
      alert("Please upload both Tender and Bidder documents.");
      return;
    }

    const formData = new FormData();
    formData.append("tender", tenderFile);
    formData.append("bidder", bidderFile);

    try {
      setLoading(true);
      setResult(null);
      const response = await axios.post(
        `${apiBaseUrl}/evaluate`,
        formData,
        {
          headers: {
            "Content-Type": "multipart/form-data",
          },
        }
      );
      setResult(response.data);
    } catch (error) {
      console.error(error);
      const errorMessage = 
        error.response?.data?.detail || 
        error.response?.data?.message || 
        error.message || 
        "An error occurred while processing the documents.";
      alert(errorMessage);
    } finally {
      setLoading(false);
    }
  };

  const FileUploadField = ({ label, file, setFile, id }) => (
    <div className="group relative">
      <label className="block text-sm font-medium text-slate-400 mb-2 transition-colors group-focus-within:text-blue-400">
        {label}
      </label>
      <div className={`relative flex items-center justify-center w-full px-6 py-8 border-2 border-dashed rounded-2xl transition-all duration-300 ${
        file 
          ? 'border-blue-500/50 bg-blue-500/5' 
          : 'border-slate-700 hover:border-slate-500 bg-slate-800/40 hover:bg-slate-800/60'
      }`}>
        <input
          type="file"
          id={id}
          onChange={(e) => setFile(e.target.files[0])}
          className="absolute inset-0 w-full h-full opacity-0 cursor-pointer"
        />
        <div className="text-center">
          {file ? (
            <div className="flex flex-col items-center">
              <FileText className="w-10 h-10 text-blue-400 mb-2" />
              <span className="text-sm font-medium text-slate-200">{file.name}</span>
              <span className="text-xs text-slate-500 mt-1">{(file.size / 1024).toFixed(1)} KB</span>
            </div>
          ) : (
            <div className="flex flex-col items-center">
              <FileUp className="w-10 h-10 text-slate-500 mb-2 group-hover:text-slate-300 transition-colors" />
              <span className="text-sm text-slate-400 group-hover:text-slate-300 transition-colors">Click or drag to upload</span>
            </div>
          )}
        </div>
      </div>
    </div>
  );

  return (
    <div className="max-w-5xl mx-auto">
      <div className="text-center mb-12">
        <motion.div
          initial={{ scale: 0.9, opacity: 0 }}
          animate={{ scale: 1, opacity: 1 }}
          transition={{ duration: 0.5 }}
          className="inline-flex items-center justify-center p-2 mb-4 rounded-full bg-blue-500/10 border border-blue-500/20"
        >
          <ShieldCheck className="w-5 h-5 text-blue-400 mr-2" />
          <span className="text-xs font-semibold uppercase tracking-wider text-blue-400">AI-Powered Verification</span>
        </motion.div>
        <h1 className="text-5xl font-bold tracking-tight mb-4">
          <span className="gradient-text">TenderAI</span> Explainability
        </h1>
        <p className="text-slate-400 text-lg max-w-2xl mx-auto">
          Intelligent tender compliance analysis and automated bidder evaluation.
        </p>
      </div>

      <div className="glass-card rounded-3xl p-8 lg:p-10 mb-10 overflow-hidden relative">
        <div className="absolute top-0 right-0 p-10 opacity-5 pointer-events-none">
          <FileText className="w-64 h-64" />
        </div>

        <form onSubmit={handleSubmit} className="space-y-8 relative z-10">
          <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
            <FileUploadField 
              label="Tender Requirements" 
              file={tenderFile} 
              setFile={setTenderFile} 
              id="tender-input"
            />
            <FileUploadField 
              label="Bidder Proposal" 
              file={bidderFile} 
              setFile={setBidderFile} 
              id="bidder-input"
            />
          </div>

          <motion.button
            whileHover={{ scale: 1.01 }}
            whileTap={{ scale: 0.98 }}
            type="submit"
            disabled={loading}
            className={`w-full py-4 rounded-2xl font-bold text-lg flex items-center justify-center transition-all shadow-lg ${
              loading 
                ? 'bg-slate-800 text-slate-500 cursor-not-allowed' 
                : 'bg-blue-600 hover:bg-blue-500 text-white shadow-blue-500/20 hover:shadow-blue-500/40 glow-blue'
            }`}
          >
            {loading ? (
              <>
                <Loader2 className="w-5 h-5 mr-3 animate-spin" />
                Processing Analysis...
              </>
            ) : (
              <>
                Start AI Evaluation
                <ChevronRight className="ml-2 w-5 h-5" />
              </>
            )}
          </motion.button>
        </form>
      </div>

      <AnimatePresence>
        {result && (
          <motion.div
            initial={{ opacity: 0, y: 30 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0, y: 20 }}
            transition={{ duration: 0.6 }}
            className="space-y-10 pb-20"
          >
            <div className="relative">
              <div className="absolute inset-0 bg-blue-500/5 blur-3xl rounded-full" />
              <DecisionCard decision={result.decision} />
            </div>
            
            <div className="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
              <div className="lg:col-span-5">
                <CriteriaTable results={result.results} />
              </div>
              <div className="lg:col-span-7">
                <EvidencePanel results={result.results} />
              </div>
            </div>
          </motion.div>
        )}
      </AnimatePresence>
    </div>
  );
}

export default UploadForm;