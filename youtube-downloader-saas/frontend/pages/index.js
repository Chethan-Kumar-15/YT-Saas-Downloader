import { useState, useEffect } from 'react';
import Head from 'next/head';
import DownloadForm from '../components/DownloadForm';
import ProgressBar from '../components/ProgressBar';
import VideoInfo from '../components/VideoInfo';

export default function Home() {
  // Use NEXT_PUBLIC_API_URL to allow frontend to talk to backend on a different port in Codespaces
  const API_BASE = process.env.NEXT_PUBLIC_API_URL || '';

  const [url, setUrl] = useState('');
  const [format, setFormat] = useState('mp4');
  const [quality, setQuality] = useState('best');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [progress, setProgress] = useState(0);
  const [videoInfo, setVideoInfo] = useState(null);
  const [status, setStatus] = useState('Ready to download');

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    setProgress(0);
    setLoading(true);
    setStatus('Starting download...');

    try {
      const response = await fetch('/api/download', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ 
          url, 
          format_type: format, 
          quality 
        }),
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || 'Download failed');
      }

      const blob = await response.blob();
      const downloadUrl = window.URL.createObjectURL(blob);
      const link = document.createElement('a');
      link.href = downloadUrl;
      link.download = `video.${format}`;
      link.click();
      window.URL.revokeObjectURL(downloadUrl);

      setStatus('Download completed successfully!');
    } catch (err) {
      setError(err.message);
      setStatus('Download failed');
    } finally {
      setLoading(false);
    }
  };

  const fetchVideoInfo = async () => {
    if (!url) return;

    try {
      const response = await fetch('/api/validate', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ url }),
      });

      if (response.ok) {
        const data = await response.json();
        setVideoInfo(data);
      }
    } catch (err) {
      console.error('Error fetching video info:', err);
    }
  };

  useEffect(() => {
    if (url) {
      fetchVideoInfo();
    }
  }, [url]);

  return (
    <div className="min-h-screen bg-gradient-to-br from-purple-900 via-blue-900 to-indigo-900">
      <Head>
        <title>YouTube Downloader Pro - Secure & Fast</title>
        <meta name="description" content="Secure YouTube video downloader" />
      </Head>

      <div className="container mx-auto px-4 py-12">
        <div className="max-w-4xl mx-auto">
          <div className="text-center mb-12">
            <h1 className="text-4xl md:text-5xl font-bold text-white mb-4">
              YouTube Downloader Pro
            </h1>
            <p className="text-xl text-white/80">
              Secure & Fast YouTube Video Downloader
            </p>
          </div>

          <DownloadForm 
            url={url}
            setUrl={setUrl}
            format={format}
            setFormat={setFormat}
            quality={quality}
            setQuality={setQuality}
            loading={loading}
            handleSubmit={handleSubmit}
            error={error}
            status={status}
          />

          {videoInfo && (
            <VideoInfo info={videoInfo} />
          )}

          {loading && (
            <ProgressBar progress={progress} status={status} />
          )}
        </div>
      </div>
    </div>
  );
}
