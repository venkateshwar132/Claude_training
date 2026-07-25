import React from 'react';
import './DocumentList.css';

function DocumentList({ documents }) {
  if (documents.length === 0) {
    return (
      <div className="empty-state">
        <p>No documents uploaded yet</p>
        <p className="hint">Upload banking documents to get started</p>
      </div>
    );
  }

  return (
    <div className="document-list">
      {documents.map((doc) => (
        <div key={doc.id} className="document-item">
          <div className="doc-icon">📑</div>
          <div className="doc-info">
            <h4>{doc.filename}</h4>
            <p>{doc.chunk_count} chunks</p>
            <span className="doc-date">
              {new Date(doc.created_at).toLocaleDateString()}
            </span>
          </div>
        </div>
      ))}
    </div>
  );
}

export default DocumentList;
