import React from 'react'

export default function Settings() {
    return (
        <div className="max-w-3xl mx-auto p-6">
            <h1 className="text-xl font-semibold mb-4">Settings</h1>
            <p className="text-sm text-gray-600">API Base: {import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000'}</p>
        </div>
    )
}


