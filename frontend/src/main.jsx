import React from 'react'
import { createRoot } from 'react-dom/client'
import { BrowserRouter, Routes, Route, Link } from 'react-router-dom'
import ChatPage from './pages/ChatPage.jsx'
import Settings from './pages/Settings.jsx'
import './index.css'

function App() {
    return (
        <BrowserRouter>
            <div className="min-h-screen bg-gray-50 text-gray-900">
                <header className="border-b bg-white">
                    <div className="max-w-6xl mx-auto px-4 py-3 flex items-center justify-between">
                        <Link to="/" className="font-semibold">RAG Chatbot</Link>
                        <nav className="space-x-4 text-sm">
                            <Link to="/" className="hover:underline">Chat</Link>
                            <Link to="/settings" className="hover:underline">Settings</Link>
                        </nav>
                    </div>
                </header>
                <Routes>
                    <Route path="/" element={<ChatPage />} />
                    <Route path="/settings" element={<Settings />} />
                </Routes>
            </div>
        </BrowserRouter>
    )
}

createRoot(document.getElementById('root')).render(
    <React.StrictMode>
        <App />
    </React.StrictMode>
)


