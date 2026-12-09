import { useState } from "react";

const FILTERS = [
  { key: "all", label: "Todas" },
  { key: "pending", label: "Pendentes" },
  { key: "done", label: "Concluídas" },
];

export default function TaskManager() {
  const [tasks, setTasks] = useState([]);
  const [text, setText] = useState("");
  const [filter, setFilter] = useState("all");

  const addTask = (e) => {
    e.preventDefault();
    const title = text.trim();
    if (!title) return;
    const id = `${Date.now()}-${Math.random().toString(36).slice(2, 8)}`;
    setTasks((prev) => [...prev, { id, title, done: false }]);
    setText("");
  };

  const toggleTask = (id) =>
    setTasks((prev) => prev.map((t) => (t.id === id ? { ...t, done: !t.done } : t)));

  const removeTask = (id) => setTasks((prev) => prev.filter((t) => t.id !== id));

  const visibleTasks = tasks.filter((t) =>
    filter === "pending" ? !t.done : filter === "done" ? t.done : true
  );

  const doneCount = tasks.filter((t) => t.done).length;

  const emptyMessage =
    tasks.length === 0
      ? "Nenhuma tarefa ainda. Adicione a primeira!"
      : filter === "pending"
      ? "Nenhuma tarefa pendente."
      : "Nenhuma tarefa concluída.";

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-100 to-indigo-100 flex items-start justify-center p-4 sm:p-8">
      <div className="w-full max-w-lg bg-white rounded-2xl shadow-xl p-6">
        <h1 className="text-2xl font-bold text-slate-800 mb-4">Minhas Tarefas</h1>

        <form onSubmit={addTask} className="flex gap-2 mb-4">
          <input
            type="text"
            value={text}
            onChange={(e) => setText(e.target.value)}
            placeholder="O que precisa ser feito?"
            className="flex-1 rounded-lg border border-slate-300 px-3 py-2 text-slate-800 placeholder-slate-400 focus:outline-none focus:ring-2 focus:ring-indigo-500"
          />
          <button
            type="submit"
            className="rounded-lg bg-indigo-600 px-4 py-2 font-medium text-white hover:bg-indigo-700 active:scale-95 transition"
          >
            Adicionar
          </button>
        </form>

        <div className="flex gap-1 mb-4 rounded-lg bg-slate-100 p-1">
          {FILTERS.map((f) => (
            <button
              key={f.key}
              onClick={() => setFilter(f.key)}
              className={`flex-1 rounded-md px-3 py-1.5 text-sm font-medium transition ${
                filter === f.key
                  ? "bg-white text-indigo-600 shadow"
                  : "text-slate-500 hover:text-slate-700"
              }`}
            >
              {f.label}
            </button>
          ))}
        </div>

        <ul className="space-y-2">
          {visibleTasks.length === 0 && (
            <li className="py-6 text-center text-sm text-slate-400">{emptyMessage}</li>
          )}
          {visibleTasks.map((task) => (
            <li
              key={task.id}
              className="group flex items-center gap-3 rounded-lg border border-slate-200 px-3 py-2 hover:bg-slate-50 transition"
            >
              <input
                type="checkbox"
                checked={task.done}
                onChange={() => toggleTask(task.id)}
                className="h-5 w-5 cursor-pointer rounded accent-indigo-600"
              />
              <span
                className={`flex-1 break-words ${
                  task.done ? "line-through text-slate-400" : "text-slate-800"
                }`}
              >
                {task.title}
              </span>
              <button
                onClick={() => removeTask(task.id)}
                aria-label={`Remover tarefa ${task.title}`}
                className="rounded-md px-2 py-1 text-slate-400 hover:bg-red-50 hover:text-red-600 transition"
              >
                ✕
              </button>
            </li>
          ))}
        </ul>

        <p className="mt-4 text-sm text-slate-500">
          {doneCount} de {tasks.length} tarefas concluídas
        </p>
      </div>
    </div>
  );
}
