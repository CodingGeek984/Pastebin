import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import api from "../shared/api";

const Register = () => {
    const navigate = useNavigate();

    const [error, setError] = useState("");
    const [loading, setLoading] = useState(false);

    const [form, setForm] = useState({
        username: '',
        email: '',
        password: '',
    });

    const handleChange = (e) => {
        e.preventDefault();

        setForm({
            ...form,
            [e.target.name]: e.target.value 
        });

        setError("");
    };

    const handleRegister = async (e) => {
        e.preventDefault();

        if (!form.username || !form.email || !form.password) {
            setError("All fields required!");
            return;  
        };

        if (form.password.length < 8) {
            setError("Password must be 8 symbols");
            return;
        };

        setLoading(true);

        try {
            await api.post("/auth/register", form);
            setForm({username: "", email: "", password: ""});
            setError("");
            navigate("/login");
        } catch (err) {
            setError(err.response?.data?.message || "Could not create account");
        } finally {
            setLoading(false);
        }

    };

    return (

        <main className="min-h-screen bg-slate-950 px-6 py-16 text-white">
            <form onSubmit={handleRegister} className="mx-auto max-w-md space-y-5 rounded-lg border border-slate-800 bg-slate-900 p-8">
                <div>
                    <h1 className="text-3xl font-bold">Register</h1>
                    <p className="mt-2 text-slate-400">Create an account to save private pastes.</p>
                </div>

                {error && <p className="rounded-lg border border-red-500/40 bg-red-500/10 px-4 py-3 text-red-200">{error}</p>}

                <input
                    name="username"
                    value={form.username}
                    onChange={handleChange}
                    placeholder="Username"
                    className="w-full rounded-lg border border-slate-700 bg-slate-950 px-4 py-3 outline-none focus:border-blue-500"
                />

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
                    {loading ? "Creating..." : "Create Account"}
                </button>

                <p className="text-center text-sm text-slate-400">
                    Already registered? <Link className="text-blue-400 hover:text-blue-300" to="/login">Login</Link>
                </p>
            </form>
        </main>
        
    );

};

export default Register;
