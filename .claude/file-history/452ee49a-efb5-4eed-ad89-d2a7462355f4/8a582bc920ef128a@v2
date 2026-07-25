import React, { useRef } from 'react';
import './DocumentUpload.css';

function DocumentUpload({ onUpload, loading }) {
  const fileInputRef = useRef();

  const handleFileSelect = async (e) => {
    const file = e.target.files?.[0];
    if (file) {
      onUpload(file);
      e.target.value = '';
    }
  };

  const handleDragOver = (e) => {
    e.preventDefault();
    e.currentTarget.classList.add('drag-over');
  };

  const handleDragLeave = (e) => {
    e.currentTarget.classList.remove('drag-over');
  };

  const handleDrop = (e) => {
    e.preventDefault();
    e.currentTarget.classList.remove('drag-over');

    const file = e.dataTransfer.files?.[0];
    if (file && (file.type === 'application/pdf' || file.type === 'text/plain')) {
      onUpload(file);
    }
  };

  return (
    <div
      className="document-upload"
      onDragOver={handleDragOver}
      onDragLeave={handleDragLeave}
      onDrop={handleDrop}
    >
      <input
        ref={fileInputRef}
        type="file"
        accept=".pdf,.txt"
        onChange={handleFileSelect}
        disabled={loading}
        style={{ display: 'none' }}
      />

      <button
        className="upload-button"
        onClick={() => fileInputRef.current?.click()}
        disabled={loading}
      >
        {loading ? '⏳ Uploading...' : '📄 Upload Document'}
      </button>

      <p className="upload-hint">
        Drag and drop PDF or TXT files here
      </p>
    </div>
  );
}

export default DocumentUpload;
