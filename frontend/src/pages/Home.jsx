import { Link } from "react-router-dom";

function Home() {
    return (
        <>
            
            <main className="min-h-screen bg-slate-950 text-white">

                {/* Hero */}
                <section className="max-w-7xl mx-auto px-6 py-24">

                    <div className="max-w-3xl">

                        <span className="bg-blue-500/20 text-blue-400 px-4 py-2 rounded-full">
                            🚀 Modern Paste Sharing Platform
                        </span>

                        <h1 className="text-6xl font-bold mt-8 leading-tight">
                            Share your code
                            <span className="text-blue-500"> instantly.</span>
                        </h1>

                        <p className="text-slate-400 text-xl mt-8 leading-9">
                            PasteBin lets developers create,
                            organize and share code snippets
                            with anyone in seconds.
                        </p>

                        <div className="flex gap-4 mt-10">

                            <Link
                                to="/explore"
                                className="bg-blue-500 hover:bg-blue-600 px-8 py-4 rounded-lg transition"
                            >
                                Explore Pastes
                            </Link>

                            <Link
                                to="/create"
                                className="border border-slate-700 hover:bg-slate-900 px-8 py-4 rounded-lg transition"
                            >
                                Create Paste
                            </Link>

                        </div>

                    </div>

                </section>

                {/* Features */}

                <section className="max-w-7xl mx-auto px-6 py-16">

                    <h2 className="text-4xl font-bold text-center mb-12">
                        Features
                    </h2>

                    <div className="grid md:grid-cols-3 gap-8">

                        <div className="bg-slate-900 p-8 rounded-xl">

                            <div className="text-5xl">
                                ⚡
                            </div>

                            <h3 className="text-2xl font-bold mt-6">
                                Fast
                            </h3>

                            <p className="text-slate-400 mt-4">
                                Create snippets in seconds
                                and share them instantly.
                            </p>

                        </div>

                        <div className="bg-slate-900 p-8 rounded-xl">

                            <div className="text-5xl">
                                🔒
                            </div>

                            <h3 className="text-2xl font-bold mt-6">
                                Secure
                            </h3>

                            <p className="text-slate-400 mt-4">
                                JWT authentication,
                                private snippets
                                and API tokens.
                            </p>

                        </div>

                        <div className="bg-slate-900 p-8 rounded-xl">

                            <div className="text-5xl">
                                🔍
                            </div>

                            <h3 className="text-2xl font-bold mt-6">
                                Search
                            </h3>

                            <p className="text-slate-400 mt-4">
                                Search by title,
                                language
                                or tags.
                            </p>

                        </div>

                    </div>

                </section>

                {/* Statistics */}

                <section className="max-w-7xl mx-auto px-6 py-20">

                    <h2 className="text-4xl font-bold text-center mb-12">
                        Platform Statistics
                    </h2>

                    <div className="grid md:grid-cols-4 gap-6">

                        <div className="bg-slate-900 rounded-xl p-8 text-center">

                            <h3 className="text-5xl font-bold text-blue-500">
                                12K+
                            </h3>

                            <p className="mt-4 text-slate-400">
                                Pastes
                            </p>

                        </div>

                        <div className="bg-slate-900 rounded-xl p-8 text-center">

                            <h3 className="text-5xl font-bold text-blue-500">
                                3K+
                            </h3>

                            <p className="mt-4 text-slate-400">
                                Developers
                            </p>

                        </div>

                        <div className="bg-slate-900 rounded-xl p-8 text-center">

                            <h3 className="text-5xl font-bold text-blue-500">
                                90K+
                            </h3>

                            <p className="mt-4 text-slate-400">
                                Views
                            </p>

                        </div>

                        <div className="bg-slate-900 rounded-xl p-8 text-center">

                            <h3 className="text-5xl font-bold text-blue-500">
                                8K+
                            </h3>

                            <p className="mt-4 text-slate-400">
                                Comments
                            </p>

                        </div>

                    </div>

                </section>

                {/* CTA */}

                <section className="max-w-5xl mx-auto px-6 py-24 text-center">

                    <h2 className="text-5xl font-bold">
                        Ready to share your first snippet?
                    </h2>

                    <p className="text-slate-400 mt-6 text-lg">
                        Join thousands of developers
                        already using PasteBin.
                    </p>

                    <Link
                        to="/register"
                        className="inline-block mt-10 bg-blue-500 hover:bg-blue-600 px-8 py-4 rounded-lg transition"
                    >
                        Get Started
                    </Link>

                </section>

            </main>
        </>
    );
}

export default Home;
