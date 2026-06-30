import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import api from "../shared/api";

const PasteDetails = () => {
    const { id } = useParams();
    const [paste, setPaste] = useState(null);
    const [comments, setComments] = useState([]);
    const [comment, setComment] = useState("");
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState("");

    useEffect(() => {
        const loadPaste = async () => {
            try {
                const [pasteResponse, commentsResponse] = await Promise.all([
                    api.get(`/pastes/${id}`),
                    api.get(`/comments/paste/${id}`)
                ]);

                setPaste(pasteResponse.data.paste);
                setComments(commentsResponse.data);
                api.post(`/pastes/${id}/view`).catch(() => {});
            } catch (err) {
                setError(err.response?.data?.message || "Paste not found");
            } finally {
                setLoading(false);
            }
        };

        loadPaste();
    }, [id]);

    const addComment = async (event) => {
        event.preventDefault();

        if (!comment.trim()) {
            return;
        }

        await api.post("/comments/", { paste_id: Number(id), content: comment });
        const response = await api.get(`/comments/paste/${id}`);
        setComments(response.data);
        setComment("");
    };

    if (loading) {
        return <main className="min-h-screen bg-slate-950 px-6 py-12 text-slate-400">Loading...</main>;
    }

    if (error) {
        return <main className="min-h-screen bg-slate-950 px-6 py-12 text-red-200">{error}</main>;
    }

    return (
        <main className="min-h-screen bg-slate-950 px-6 py-12 text-white">
            <section className="mx-auto max-w-5xl">
                <Link to="/pastes" className="text-sm text-blue-400 hover:text-blue-300">Back to pastes</Link>

                <div className="mt-6 rounded-lg border border-slate-800 bg-slate-900 p-6">
                    <div className="flex flex-col gap-3 md:flex-row md:items-start md:justify-between">
                        <div>
                            <h1 className="text-3xl font-bold">{paste.title}</h1>
                            <p className="mt-2 text-sm text-slate-400">
                                {paste.syntax} · {paste.visibility} · {paste.views || 0} views
                            </p>
                        </div>
                    </div>

                    <pre className="mt-6 overflow-x-auto rounded-lg bg-slate-950 p-5 text-sm leading-7 text-slate-100">
                        <code>{paste.content}</code>
                    </pre>
                </div>

                <div className="mt-8 rounded-lg border border-slate-800 bg-slate-900 p-6">
                    <h2 className="text-2xl font-semibold">Comments</h2>

                    <form onSubmit={addComment} className="mt-5 flex flex-col gap-3 md:flex-row">
                        <input
                            value={comment}
                            onChange={(event) => setComment(event.target.value)}
                            placeholder="Write a comment"
                            className="flex-1 rounded-lg border border-slate-700 bg-slate-950 px-4 py-3 outline-none focus:border-blue-500"
                        />
                        <button className="rounded-lg bg-blue-500 px-5 py-3 font-medium hover:bg-blue-600">Send</button>
                    </form>

                    <div className="mt-6 space-y-3">
                        {comments.length === 0 && <p className="text-slate-400">No comments yet.</p>}
                        {comments.map((item) => (
                            <div key={item.id} className="rounded-lg border border-slate-800 bg-slate-950 p-4">
                                <p className="text-sm text-slate-500">{item.username || `User ${item.user_id}`}</p>
                                <p className="mt-2 text-slate-200">{item.content}</p>
                            </div>
                        ))}
                    </div>
                </div>
            </section>
        </main>
    );
};

export default PasteDetails;
