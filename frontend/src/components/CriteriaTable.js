import React from "react";
import { Check, X, AlertCircle, BarChart3 } from "lucide-react";

function CriteriaTable({ results }) {
  return (
    <div className="glass-card rounded-2xl overflow-hidden">
      <div className="px-6 py-4 border-b border-white/5 flex items-center justify-between">
        <h2 className="text-xl font-bold flex items-center">
          <BarChart3 className="w-5 h-5 mr-2 text-blue-400" />
          Criteria Metrics
        </h2>
        <span className="text-xs font-medium px-2 py-1 rounded-md bg-slate-800 text-slate-400 border border-slate-700">
          {results?.length || 0} Total
        </span>
      </div>

      <div className="divide-y divide-white/5">
        {results && results.length > 0 ? (
          results.map((result, index) => (
            <div key={index} className="px-6 py-5 hover:bg-white/[0.02] transition-colors">
              <div className="flex items-start justify-between mb-3">
                <h3 className="font-semibold text-slate-200 text-sm leading-tight pr-4">
                  {result.criterion}
                </h3>
                <StatusBadge status={result.status} />
              </div>
              
              <div className="space-y-1.5">
                <div className="flex justify-between text-[10px] font-bold uppercase tracking-wider text-slate-500">
                  <span>AI Confidence</span>
                  <span>{(result.confidence * 100).toFixed(1)}%</span>
                </div>
                <div className="w-full h-1.5 bg-slate-800 rounded-full overflow-hidden">
                  <div 
                    className={`h-full rounded-full transition-all duration-1000 ${
                      result.status === "PASS" ? "bg-emerald-500" : 
                      result.status === "FAIL" ? "bg-rose-500" : "bg-amber-500"
                    }`}
                    style={{ width: `${result.confidence * 100}%` }}
                  />
                </div>
              </div>
            </div>
          ))
        ) : (
          <div className="p-8 text-center">
            <p className="text-slate-500 italic text-sm">No analysis data available.</p>
          </div>
        )}
      </div>
    </div>
  );
}

function StatusBadge({ status }) {
  const configs = {
    PASS: {
      label: "Pass",
      icon: <Check className="w-3 h-3" />,
      classes: "bg-emerald-500/10 text-emerald-400 border-emerald-500/20"
    },
    FAIL: {
      label: "Fail",
      icon: <X className="w-3 h-3" />,
      classes: "bg-rose-500/10 text-rose-400 border-rose-500/20"
    },
    PENDING: {
      label: "Review",
      icon: <AlertCircle className="w-3 h-3" />,
      classes: "bg-amber-500/10 text-amber-400 border-amber-500/20"
    }
  };

  const config = configs[status] || configs.PENDING;

  return (
    <span className={`inline-flex items-center gap-1.5 px-2.5 py-1 rounded-full text-[10px] font-bold uppercase tracking-wide border ${config.classes}`}>
      {config.icon}
      {config.label}
    </span>
  );
}

export default CriteriaTable;