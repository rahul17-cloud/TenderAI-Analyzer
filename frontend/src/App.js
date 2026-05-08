import './App.css';
import UploadForm from "./components/UploadForm";
import { motion } from "framer-motion";

function App() {
  return (
    <div className="min-h-screen bg-[#030712] text-slate-50 selection:bg-blue-500/30 selection:text-blue-200">
      {/* Abstract Background Shapes */}
      <div className="fixed inset-0 overflow-hidden pointer-events-none">
        <div className="absolute -top-[10%] -left-[10%] w-[40%] h-[40%] bg-blue-600/10 rounded-full blur-[120px] animate-pulse" />
        <div className="absolute -bottom-[10%] -right-[10%] w-[40%] h-[40%] bg-purple-600/10 rounded-full blur-[120px] animate-pulse" style={{ animationDelay: '2s' }} />
      </div>

      <motion.div 
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.8 }}
        className="relative z-10 py-12 px-4 sm:px-6 lg:px-8"
      >
        <UploadForm />
      </motion.div>
    </div>
  );
}

export default App;