export default function ProgressBar({ progress = 0, status = 'Working' }) {
  return (
    <div className="mt-6">
      <div className="h-3 bg-white/10 rounded-full overflow-hidden">
        <div className="h-full bg-green-400" style={{ width: `${progress}%` }} />
      </div>
      <div className="text-white/80 text-sm mt-2">{status} — {progress}%</div>
    </div>
  );
}
