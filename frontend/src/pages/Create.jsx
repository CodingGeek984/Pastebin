import { useState } from "react";
import { useNavigate } from "react-router-dom";

import api from '../shared/api';

const Create = () => {
    const navigate = useNavigate();

    const [title, setTitle] = useState("");
    const [content, setContent] = useState("");
    const [syntax, setSyntax] = useState("plain");
    const [visibility, setVisibility] = useState("public");
    const [password, setPassword] = useState("");
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState("");

    const create = async (e) => {
        e.preventDefault();
        setError("");
        setLoading(true);

        try {

            const response = await api.post('/pastes/', {
                title,
                content,
                syntax,
                visibility,
                password
            });

            navigate(`/pastes/${response.data.paste.id}`);
        } catch (err) {
            console.error('error', err);
            setError(err.response?.data?.message || "Could not create paste");
        } finally {
            setLoading(false);
        };

    };

    return (
        <main className="min-h-screen bg-slate-950 px-6 py-12 text-white">
            <form onSubmit={create} className="mx-auto max-w-4xl space-y-6">
                <div>
                    <h1 className="text-4xl font-bold">Create Paste</h1>
                    <p className="mt-3 text-slate-400">Save a snippet and share it with a link.</p>
                </div>

                {error && <p className="rounded-lg border border-red-500/40 bg-red-500/10 px-4 py-3 text-red-200">{error}</p>}

                <input
                    value={title}
                    onChange={(event) => setTitle(event.target.value)}
                    placeholder="Title"
                    className="w-full rounded-lg border border-slate-700 bg-slate-900 px-4 py-3 outline-none focus:border-blue-500"
                    required
                />

                <textarea
                    value={content}
                    onChange={(event) => setContent(event.target.value)}
                    placeholder="Paste your code or text here"
                    rows="16"
                    className="w-full resize-y rounded-lg border border-slate-700 bg-slate-900 px-4 py-3 font-mono text-sm outline-none focus:border-blue-500"
                    required
                />

                <div className="grid gap-4 md:grid-cols-3">
                    <input
                        value={syntax}
                        onChange={(event) => setSyntax(event.target.value)}
                        placeholder="Syntax"
                        className="rounded-lg border border-slate-700 bg-slate-900 px-4 py-3 outline-none focus:border-blue-500"
                    />

                    <select
                        value={visibility}
                        onChange={(event) => setVisibility(event.target.value)}
                        className="rounded-lg border border-slate-700 bg-slate-900 px-4 py-3 outline-none focus:border-blue-500"
                    >
                        <option value="public">Public</option>
                        <option value="private">Private</option>
                    </select>

                    <input
                        value={password}
                        onChange={(event) => setPassword(event.target.value)}
                        placeholder="Password optional"
                        className="rounded-lg border border-slate-700 bg-slate-900 px-4 py-3 outline-none focus:border-blue-500"
                    />
                </div>

                <button disabled={loading} className="rounded-lg bg-blue-500 px-6 py-3 font-medium hover:bg-blue-600 disabled:cursor-not-allowed disabled:opacity-60">
                    {loading ? "Creating..." : "Create Paste"}
                </button>
            </form>
        </main>
    );

};

export default Create;
