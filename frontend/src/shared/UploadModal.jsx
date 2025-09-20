/*import React, { useState } from 'react'

export default function UploadModal({ onClose, onUpload }) {
    const [files, setFiles] = useState([])
    return (
        <div className="fixed inset-0 bg-black/40 flex items-center justify-center p-4">
            <div className="bg-white rounded-lg w-full max-w-md p-4 space-y-4">
                <div className="flex items-center justify-between">
                    <h2 className="font-semibold">Upload PDFs</h2>
                    <button onClick={onClose}>✕</button>
                </div>
                <input type="file" accept="application/pdf" multiple onChange={e => setFiles([...e.target.files])} />
                <div className="flex justify-end gap-2">
                    <button className="px-3 py-1 border rounded" onClick={onClose}>Cancel</button>
                    <button
                        className="px-3 py-1 bg-blue-600 text-white rounded"
                        onClick={() => onUpload(files).then(onClose)}
                    >Upload</button>
                </div>
            </div>
        </div>
    )
}*/

import React, { useState } from "react";
import axios from "axios";

export default function UploadModal({ onClose }) {
    const [files, setFiles] = useState([]);
    const [source, setSource] = useState("nec"); // or "wattmonk"
    const [uploading, setUploading] = useState(false);

    const handleUpload = async () => {
        if (files.length === 0) return alert("Select at least one file");

        setUploading(true);
        try {
            for (const file of files) {
                const formData = new FormData();
                formData.append("file", file);
                formData.append("source", source);
                formData.append("doc_title", file.name);

                const response = await axios.post(
                    `${import.meta.env.VITE_API_BASE_URL}/ingest`,
                    formData,
                    { headers: { "Content-Type": "multipart/form-data" } }
                );
                console.log("Upload response:", response.data);
            }
            alert("Upload successful!");
            onClose();
        } catch (err) {
            console.error("Upload failed:", err);
            alert("Upload failed, check console.");
        } finally {
            setUploading(false);
        }
    };

    return (
        <div className="fixed inset-0 bg-black/40 flex items-center justify-center p-4">
            <div className="bg-white rounded-lg w-full max-w-md p-4 space-y-4">
                <div className="flex items-center justify-between">
                    <h2 className="font-semibold">Upload PDFs</h2>
                    <button onClick={onClose}>✕</button>
                </div>

                <select
                    value={source}
                    onChange={(e) => setSource(e.target.value)}
                    className="border p-1 rounded w-full"
                >
                    <option value="nec">NEC</option>
                    <option value="wattmonk">Wattmonk</option>
                </select>

                <input
                    type="file"
                    accept="application/pdf"
                    multiple
                    onChange={(e) => setFiles([...e.target.files])}
                    className="w-full"
                />

                <div className="flex justify-end gap-2">
                    <button className="px-3 py-1 border rounded" onClick={onClose}>
                        Cancel
                    </button>
                    <button
                        className="px-3 py-1 bg-blue-600 text-white rounded"
                        onClick={handleUpload}
                        disabled={uploading}
                    >
                        {uploading ? "Uploading..." : "Upload"}
                    </button>
                </div>
            </div>
        </div>
    );
}

