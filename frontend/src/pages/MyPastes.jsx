import { useState, useEffect } from "react";
import { Link } from "react-router-dom";
import api from "../shared/api";

const MyPastes = ({ onlyMine = false }) => {

    const [pastes, setPastes] = useState([]);
    const [loading, setLoading] = useState(true);
    const [search, setSearch] = useState("");

    useEffect(() => {
        const fetchPastes = async () => {
            try {
                const response = await api.get(onlyMine ? '/pastes?mine=1' : '/pastes');
                setPastes(response.data);
            } catch (error) {
                console.error(error);
            } finally {
                setLoading(false);
            }
        };

        fetchPastes();
    }, [onlyMine]);

    const filteredPastes = pastes.filter((paste) => 
        paste.title.toLowerCase().includes(search.toLowerCase())
    );
    

    return (

        <main className="min-h-screen bg-slate-950 px-6 py-12 text-white">
            <section className="mx-auto max-w-7xl">
                <div className="flex flex-col gap-6 md:flex-row md:items-end md:justify-between">
                    <div>
                        <h1 className="text-4xl font-bold">{onlyMine ? "My Pastes" : "Public Pastes"}</h1>
                        <p className="mt-3 text-slate-400">Browse, search and open saved snippets.</p>
                    </div>

                    <input
                        value={search}
                        onChange={(event) => setSearch(event.target.value)}
                        placeholder="Search by title"
                        className="w-full rounded-lg border border-slate-700 bg-slate-900 px-4 py-3 text-white outline-none focus:border-blue-500 md:max-w-sm"
                    />
                </div>

                {loading && <p className="mt-10 text-slate-400">Loading...</p>}

                {!loading && filteredPastes.length === 0 && (
                    <div className="mt-10 rounded-lg border border-slate-800 bg-slate-900 p-8">
                        <p className="text-slate-300">No pastes found.</p>
                        <Link to="/create" className="mt-5 inline-block rounded-lg bg-blue-500 px-5 py-3 font-medium hover:bg-blue-600">
                            Create Paste
                        </Link>
                    </div>
                )}

                <div className="mt-10 grid gap-5 md:grid-cols-2 lg:grid-cols-3">
                    {!loading && filteredPastes.map((paste) => (
                        <Link key={paste.id} to={`/pastes/${paste.id}`} className="rounded-lg border border-slate-800 bg-slate-900 p-6 transition hover:border-blue-500">
                            <div className="flex items-center justify-between gap-3">
                                <h2 className="truncate text-xl font-semibold">{paste.title}</h2>
                                <span className="rounded bg-slate-800 px-2 py-1 text-xs text-slate-300">{paste.syntax}</span>
                            </div>
                            <p className="mt-4 line-clamp-4 whitespace-pre-wrap text-sm text-slate-400">{paste.content}</p>
                            <div className="mt-5 flex items-center justify-between text-sm text-slate-500">
                                <span>{paste.visibility}</span>
                                <span>{paste.views || 0} views</span>
                            </div>
                        </Link>
                    ))}
                </div>
            </section>
        </main>

    );

};

export default MyPastes;
