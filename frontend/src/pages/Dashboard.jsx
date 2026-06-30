import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import api from "../shared/api";

const Dashboard = () => {
    const [stats, setStats] = useState(null);

    useEffect(() => {
        api.get("/stats/dashboard")
            .then((response) => setStats(response.data))
            .catch(() => setStats({ pastes: 0, public_pastes: 0, private_pastes: 0, views: 0 }));
    }, []);

    const cards = [
        ["Pastes", stats?.pastes ?? 0],
        ["Public", stats?.public_pastes ?? 0],
        ["Private", stats?.private_pastes ?? 0],
        ["Views", stats?.views ?? 0],
    ];

    return (
        <main className="min-h-screen bg-slate-950 px-6 py-12 text-white">
            <section className="mx-auto max-w-7xl">
                <div className="flex items-center justify-between gap-4">
                    <div>
                        <h1 className="text-4xl font-bold">Dashboard</h1>
                        <p className="mt-3 text-slate-400">Your paste activity at a glance.</p>
                    </div>
                    <Link to="/create" className="rounded-lg bg-blue-500 px-5 py-3 font-medium hover:bg-blue-600">New Paste</Link>
                </div>

                <div className="mt-10 grid gap-5 md:grid-cols-4">
                    {cards.map(([label, value]) => (
                        <div key={label} className="rounded-lg border border-slate-800 bg-slate-900 p-6">
                            <p className="text-sm text-slate-400">{label}</p>
                            <p className="mt-3 text-4xl font-bold text-blue-400">{value}</p>
                        </div>
                    ))}
                </div>
            </section>
        </main>
    );
};

export default Dashboard;
