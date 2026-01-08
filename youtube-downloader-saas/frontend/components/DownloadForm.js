export default function DownloadForm({ url, setUrl, format, setFormat, quality, setQuality, loading, handleSubmit, error, status }) {
  return (
    <form onSubmit={handleSubmit} className="bg-white/5 p-6 rounded-lg shadow-md">
      <div className="mb-4">
        <label className="block text-sm font-medium text-white mb-1">YouTube URL</label>
        <input value={url} onChange={(e) => setUrl(e.target.value)} className="w-full p-3 rounded bg-white/10 text-white" placeholder="https://youtube.com/watch?v=..." />
      </div>

      <div className="grid grid-cols-2 gap-4 mb-4">
        <select value={format} onChange={(e) => setFormat(e.target.value)} className="p-3 rounded bg-white/10 text-white">
          <option value="mp4">MP4</option>
          <option value="webm">WebM</option>
          <option value="mp3">MP3</option>
        </select>

        <select value={quality} onChange={(e) => setQuality(e.target.value)} className="p-3 rounded bg-white/10 text-white">
          <option value="best">Best</option>
          <option value="1080p">1080p</option>
          <option value="720p">720p</option>
          <option value="480p">480p</option>
          <option value="360p">360p</option>
        </select>
      </div>

      <div className="flex items-center justify-between">
        <button type="submit" className="px-6 py-3 bg-indigo-600 rounded text-white font-semibold" disabled={loading}>{loading ? 'Processing...' : 'Download'}</button>
        <div className="text-sm text-white/80">{status}</div>
      </div>

      {error && <div className="mt-3 text-red-400">{error}</div>}
    </form>
  );
}
