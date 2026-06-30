import { useEffect, useState } from "react";
import api from "../shared/api";

const Profile = () => {
    const [user, setUser] = useState(JSON.parse(localStorage.getItem("user") || "null"));

    useEffect(() => {
        api.get("/auth/me")
            .then((response) => {
                setUser(response.data.user);
                localStorage.setItem("user", JSON.stringify(response.data.user));
            })
            .catch(() => {});
    }, []);

    return (
        <main className="min-h-screen bg-slate-950 px-6 py-12 text-white">
            <section className="mx-auto max-w-3xl rounded-lg border border-slate-800 bg-slate-900 p-8">
                <h1 className="text-4xl font-bold">Profile</h1>
                {!user && <p className="mt-6 text-slate-400">Login to view your profile.</p>}
                {user && (
                    <div className="mt-8 space-y-4 text-slate-200">
                        <p><span className="text-slate-500">Username:</span> {user.username}</p>
                        <p><span className="text-slate-500">Email:</span> {user.email}</p>
                        <p><span className="text-slate-500">Role:</span> {user.role}</p>
                    </div>
                )}
            </section>
        </main>
    );
};

export default Profile;
