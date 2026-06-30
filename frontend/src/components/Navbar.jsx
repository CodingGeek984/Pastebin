import { Link, useNavigate } from "react-router-dom";

const Navbar = () => {
    const navigate = useNavigate();
    const isLoggedIn = Boolean(localStorage.getItem("token"));

    const logout = () => {
        localStorage.removeItem("token");
        localStorage.removeItem("user");
        navigate("/login");
    };

    return (
        
        <main>


            <nav className="bg-slate-950 border-b border-slate-800">

                <div className="max-w-7xl mx-auto px-6 h-20 flex items-center justify-between">

                    <Link to='/' className="text-3xl font-bold text-blue-500">
                        Pastebin                    
                    </Link>

                    <div className="flex items-center gap-8">

                        <Link to='/' className="text-slate-300 hover:text-blue-500 transition">
                            Home
                        </Link>
                        
                        <Link to='/pastes' className="text-slate-300 hover:text-blue-500 transition">
                            Pastes 
                        </Link>

                        <Link to='/new-paste' className="text-slate-300 hover:text-blue-500 transition">
                            New Paste 
                        </Link>

                        <Link to='/dashboard' className="text-slate-300 hover:text-blue-500 transition">
                            Dashboard
                        </Link>

                        <Link to='/profile' className="text-slate-300 hover:text-blue-500 transition">
                            Profile
                        </Link>

                    </div>

                    <div className="flex gap-3">

                        {!isLoggedIn && <Link to='/login' className="
                            px-5 py-2 rounded-lg border border-slate-700 text-slate-300 hover:text-blue-500 transition
                        ">
                            Login
                        </Link>}

                        {!isLoggedIn && <Link to='/signup' className="
                            px-5 py-2 rounded-lg border border-slate-700 text-slate-300 hover:text-blue-500 transition
                        ">
                            Signup
                        </Link>}

                        {isLoggedIn && <button onClick={logout} className="
                            px-5 py-2 rounded-lg border border-slate-700 text-slate-300 hover:text-blue-500 transition
                        ">
                            Logout
                        </button>}
                        
                    </div>

                </div>

            </nav>


        </main>

    );

};

export default Navbar;
