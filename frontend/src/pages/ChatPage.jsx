import React, { useMemo, useRef, useState } from 'react'
import axios from 'axios'
import UploadModal from '../shared/UploadModal.jsx'
import SourcesPanel from '../shared/SourcesPanel.jsx'

const API_BASE = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000'

export default function ChatPage() {
    const [messages, setMessages] = useState([])
    const [query, setQuery] = useState('')
    const [domain, setDomain] = useState('general')
    const [loading, setLoading] = useState(false)
    const [showUpload, setShowUpload] = useState(false)
    const [lastSources, setLastSources] = useState([])
    const [lastConfidence, setLastConfidence] = useState(null)
    const userId = useMemo(() => 'local-user', [])
    const listRef = useRef(null)

    async function sendQuery() {
        if (!query.trim()) return
        const outgoing = { role: 'user', content: query }
        setMessages(prev => [...prev, outgoing])
        setQuery('')
        setLoading(true)
        try {
            const res = await axios.post(`${API_BASE}/query`, {
                user_id: userId,
                query: outgoing.content,
                domain_preference: domain,
            })
            const data = res.data
            setMessages(prev => [...prev, { role: 'assistant', content: data.answer }])
            setLastSources(data.sources || [])
            setLastConfidence(data.confidence)
        } catch (e) {
            setMessages(prev => [...prev, { role: 'assistant', content: 'Error fetching answer.' }])
        } finally {
            setLoading(false)
            setTimeout(() => listRef.current?.scrollTo({ top: listRef.current.scrollHeight, behavior: 'smooth' }), 50)
        }
    }

    async function handleUpload(files) {
        const form = new FormData()
        for (const f of files) form.append('files', f)
        await axios.post(`${API_BASE}/ingest/`, form)
    }

    return (
        <div className="max-w-6xl mx-auto p-4 grid grid-cols-1 lg:grid-cols-4 gap-4">
            <div className="lg:col-span-3 flex flex-col h-[80vh] bg-white border rounded-lg">
                <div className="p-3 border-b flex items-center gap-2">
                    <select value={domain} onChange={e => setDomain(e.target.value)} className="border rounded px-2 py-1 text-sm">
                        <option value="general">General</option>
                        <option value="NEC">NEC</option>
                        <option value="Wattmonk">Wattmonk</option>
                    </select>
                    <button className="ml-auto text-sm px-3 py-1 border rounded" onClick={() => setShowUpload(true)}>Upload PDFs</button>
                </div>

                <div ref={listRef} className="flex-1 overflow-auto p-4 space-y-3">
                    {messages.map((m, idx) => (
                        <div key={idx} className={m.role === 'user' ? 'text-right' : 'text-left'}>
                            <div className={
                                'inline-block max-w-[80%] px-3 py-2 rounded ' + (m.role === 'user' ? 'bg-blue-600 text-white' : 'bg-gray-100')
                            }>
                                {m.content}
                            </div>
                        </div>
                    ))}
                    {loading && <div className="text-sm text-gray-500">Thinking…</div>}
                </div>

                <div className="p-3 border-t flex items-center gap-2">
                    <input
                        value={query}
                        onChange={e => setQuery(e.target.value)}
                        onKeyDown={e => e.key === 'Enter' && sendQuery()}
                        className="flex-1 border rounded px-3 py-2"
                        placeholder="Ask a question"
                    />
                    <button onClick={sendQuery} className="px-4 py-2 bg-blue-600 text-white rounded">Send</button>
                </div>
            </div>

            <div className="lg:col-span-1">
                <SourcesPanel sources={lastSources} confidence={lastConfidence} />
            </div>

            {showUpload && (
                <UploadModal onClose={() => setShowUpload(false)} onUpload={handleUpload} />
            )}
        </div>
    )
}


