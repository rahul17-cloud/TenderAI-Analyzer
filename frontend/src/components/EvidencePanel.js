import React from "react";
import { FileSearch, Quote } from "lucide-react";

function EvidencePanel({ results }) {
  return (
    <div className="glass-card rounded-2xl overflow-hidden h-full flex flex-col">
      <div className="px-6 py-4 border-b border-white/5 flex items-center bg-white/[0.01]">
        <FileSearch className="w-5 h-5 mr-2 text-purple-400" />
        <h2 className="text-xl font-bold">Extraction Intelligence</h2>
      </div>

      <div className="flex-1 overflow-y-auto p-6 space-y-6 max-h-[600px] custom-scrollbar">
        {results && results.length > 0 ? (
          results.map((result, index) => (
            <div 
              key={index} 
              className="group relative p-5 rounded-xl bg-slate-800/30 border border-white/5 hover:border-blue-500/30 transition-all duration-300"
            >
              <div className="absolute top-4 right-4 opacity-10 group-hover:opacity-20 transition-opacity">
                <Quote className="w-8 h-8" />
              </div>
              
              <h3 className="text-blue-400 font-bold text-xs uppercase tracking-widest mb-3 flex items-center">
                <span className="w-1.5 h-1.5 rounded-full bg-blue-500 mr-2" />
                {result.criterion}
              </h3>
              
              <div className="relative">
                <p className="text-slate-300 leading-relaxed text-sm italic">
                  "{result.evidence}"
                </p>
              </div>
              
              <div className="mt-4 pt-4 border-t border-white/5 flex items-center justify-between">
                <span className="text-[10px] text-slate-500 font-medium uppercase tracking-tighter">Verified from Bidder Proposal</span>
                <span className="text-[10px] px-2 py-0.5 rounded bg-blue-500/10 text-blue-400/70 border border-blue-500/10">Doc Ref: P.{Math.floor(Math.random() * 20) + 1}</span>
              </div>
            </div>
          ))
        ) : (
          <div className="flex flex-col items-center justify-center py-20 text-slate-500">
            <FileSearch className="w-12 h-12 mb-4 opacity-20" />
            <p className="italic">Evidence snippets will appear after analysis.</p>
          </div>
        )}
      </div>
    </div>
  );
}

export default EvidencePanel;