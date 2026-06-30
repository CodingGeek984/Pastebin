import { useState } from "react";
import { Link, useNavigate } from 'react-router-dom';
import api from "../shared/api";

const Login = () => {
    
    const navigate = useNavigate();
    const [error, setError] = useState("");
    const [loading, setLoading] = useState(false);

    const [form, setForm] = useState({
        email: '',
        password: ''
    });


    const handleChange = (event) => {
        const { name, value } = event.target;

        setForm((current) => ({...current, [name]: value}));
        setError("");
    };


    const handleLogin = async (e) => {
        e.preventDefault();
        setError("");

        if (!form.email || !form.password) {
            setError("Email and password are required");
            return;
        };

        setLoading(true);

        try {
            const response = await api.post("/auth/login", form);
            localStorage.setItem("token", response.data.token);
            localStorage.setItem("user", JSON.stringify(response.data.user));
            navigate("/dashboard");
        } catch (err) {
            setError(err.response?.data?.message || "Wrong email or password");
        } finally {
            setLoading(false);
        }

    };
    

    return (
        <main className="min-h-screen bg-slate-950 px-6 py-16 text-white">
            <form onSubmit={handleLogin} className="mx-auto max-w-md space-y-5 rounded-lg border border-slate-800 bg-slate-900 p-8">
                <div>
                    <h1 className="text-3xl font-bold">Login</h1>
                    <p className="mt-2 text-slate-400">Continue to your Pastebin account.</p>
                </div>

                {error && <p className="rounded-lg border border-red-500/40 bg-red-500/10 px-4 py-3 text-red-200">{error}</p>}

                <input
                    name="email"
                    type="email"
                    value={form.email}
                    onChange={handleChange}
                    placeholder="Email"
                    className="w-full rounded-lg border border-slate-700 bg-slate-950 px-4 py-3 outline-none focus:border-blue-500"
                />

                <input
                    name="password"
                    type="password"
                    value={form.password}
                    onChange={handleChange}
                    placeholder="Password"
                    className="w-full rounded-lg border border-slate-700 bg-slate-950 px-4 py-3 outline-none focus:border-blue-500"
                />

                <button disabled={loading} className="w-full rounded-lg bg-blue-500 px-5 py-3 font-medium hover:bg-blue-600 disabled:opacity-60">
                    {loading ? "Logging in..." : "Login"}
                </button>

                <p className="text-center text-sm text-slate-400">
                    No account? <Link className="text-blue-400 hover:text-blue-300" to="/register">Register</Link>
                </p>
            </form>
        </main>
    );

};

export default Login;
