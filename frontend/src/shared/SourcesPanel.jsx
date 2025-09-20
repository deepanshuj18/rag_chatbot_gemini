import React from 'react'

export default function SourcesPanel({ sources, confidence }) {
    return (
        <div className="bg-white border rounded-lg p-3 h-[80vh] overflow-auto">
            <div className="flex items-center justify-between mb-2">
                <h2 className="font-semibold">Sources</h2>
                {confidence != null && (
                    <span className="text-xs text-gray-600">Confidence: {(confidence * 100).toFixed(0)}%</span>
                )}
            </div>
            <div className="space-y-3">
                {(sources || []).map((s, idx) => (
                    <div key={idx} className="text-sm border rounded p-2">
                        <div className="font-medium">{s.doc_title || s.source}</div>
                        <div className="text-gray-600">Page {s.page || '-'} • Score {s.score?.toFixed(3) || '-'}</div>
                        <div className="mt-1 text-gray-800">{s.text_excerpt}</div>
                    </div>
                ))}
                {!sources?.length && (
                    <div className="text-sm text-gray-500">No sources yet. Ask a question.</div>
                )}
            </div>
        </div>
    )
}


