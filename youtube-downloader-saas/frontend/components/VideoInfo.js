export default function VideoInfo({ info }) {
  return (
    <div className="mt-6 bg-white/5 p-4 rounded text-white">
      <div className="flex items-center gap-4">
        {info.thumbnail && <img src={info.thumbnail} alt={info.title} className="w-28 h-20 object-cover rounded" />}
        <div>
          <div className="font-bold text-lg">{info.title}</div>
          <div className="text-sm text-white/80">Duration: {info.duration}s • Views: {info.view_count}</div>
        </div>
      </div>

      <div className="mt-3">
        <div className="text-sm text-white/80 mb-2">Available formats:</div>
        <ul className="text-sm text-white/70">
          {info.formats && info.formats.map((f, idx) => (
            <li key={idx}>{f.quality}</li>
          ))}
        </ul>
      </div>
    </div>
  );
}
