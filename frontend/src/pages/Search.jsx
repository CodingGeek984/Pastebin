import { useState } from "react";
import { Link } from "react-router-dom";
import api from "../shared/api";

const Search = () => {
    const [query, setQuery] = useState("");
    const [results, setResults] = useState([]);

    const search = async (event) => {
        event.preventDefault();
        const response = await api.get(`/search?q=${encodeURIComponent(query)}`);
        setResults(response.data);
    };

    return (
        <main className="min-h-screen bg-slate-950 px-6 py-12 text-white">
            <section className="mx-auto max-w-5xl">
                <h1 className="text-4xl font-bold">Search</h1>
                <form onSubmit={search} className="mt-8 flex flex-col gap-3 md:flex-row">
                    <input
                        value={query}
                        onChange={(event) => setQuery(event.target.value)}
                        placeholder="Search public pastes"
                        className="flex-1 rounded-lg border border-slate-700 bg-slate-900 px-4 py-3 outline-none focus:border-blue-500"
                    />
                    <button className="rounded-lg bg-blue-500 px-6 py-3 font-medium hover:bg-blue-600">Search</button>
                </form>

                <div className="mt-8 space-y-4">
                    {results.map((paste) => (
                        <Link key={paste.id} to={`/pastes/${paste.id}`} className="block rounded-lg border border-slate-800 bg-slate-900 p-5 hover:border-blue-500">
                            <h2 className="text-xl font-semibold">{paste.title}</h2>
                            <p className="mt-2 line-clamp-2 text-slate-400">{paste.content}</p>
                        </Link>
                    ))}
                </div>
            </section>
        </main>
    );
};

export default Search;
