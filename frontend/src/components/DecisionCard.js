import React from "react";
import { CheckCircle2, AlertTriangle, XCircle } from "lucide-react";
import { motion } from "framer-motion";

function DecisionCard({ decision }) {
  const getStatusConfig = () => {
    switch (decision) {
      case "ELIGIBLE":
        return {
          icon: <CheckCircle2 className="w-12 h-12 text-emerald-400" />,
          bgColor: "bg-emerald-500/10",
          borderColor: "border-emerald-500/30",
          textColor: "text-emerald-400",
          glow: "shadow-emerald-500/20",
          label: "Eligible"
        };
      case "REVIEW":
        return {
          icon: <AlertTriangle className="w-12 h-12 text-amber-400" />,
          bgColor: "bg-amber-500/10",
          borderColor: "border-amber-500/30",
          textColor: "text-amber-400",
          glow: "shadow-amber-500/20",
          label: "Needs Review"
        };
      default:
        return {
          icon: <XCircle className="w-12 h-12 text-rose-400" />,
          bgColor: "bg-rose-500/10",
          borderColor: "border-rose-500/30",
          textColor: "text-rose-400",
          glow: "shadow-rose-500/20",
          label: "Not Eligible"
        };
    }
  };

  const config = getStatusConfig();

  return (
    <motion.div
      initial={{ scale: 0.95, opacity: 0 }}
      animate={{ scale: 1, opacity: 1 }}
      className={`relative overflow-hidden glass-card rounded-3xl p-8 border-t-4 ${config.borderColor} ${config.glow}`}
    >
      <div className="flex flex-col md:flex-row items-center justify-between gap-6">
        <div className="flex items-center gap-6">
          <div className={`p-4 rounded-2xl ${config.bgColor}`}>
            {config.icon}
          </div>
          <div>
            <p className="text-slate-400 font-medium mb-1 uppercase tracking-widest text-xs">Evaluation Result</p>
            <h2 className={`text-4xl font-bold tracking-tight ${config.textColor}`}>
              {config.label}
            </h2>
          </div>
        </div>
        
        <div className="flex items-center gap-4 px-6 py-3 rounded-2xl bg-slate-800/50 border border-slate-700">
          <div className="text-right">
            <p className="text-slate-500 text-xs uppercase font-bold tracking-tighter">AI Confidence</p>
            <p className="text-xl font-bold text-slate-200">High</p>
          </div>
          <div className="w-12 h-12 rounded-full border-4 border-blue-500/20 border-t-blue-500 animate-spin-slow" />
        </div>
      </div>
    </motion.div>
  );
}

export default DecisionCard;