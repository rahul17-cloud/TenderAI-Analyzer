function ResultCard({ label, value, color }) {

  return (

    <div className={`p-4 rounded-xl shadow-md ${color || 'bg-white'}`}>

      <p className="text-sm text-gray-500 font-medium">
        {label}
      </p>

      <p className="text-xl font-bold mt-1">
        {value}
      </p>

    </div>
  );
}

export default ResultCard;
