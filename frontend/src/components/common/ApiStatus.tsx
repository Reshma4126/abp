import { useEffect, useState } from "react";

const API_BASE = import.meta.env.VITE_API_BASE_URL ?? "http://localhost:8000";

export default function ApiStatus() {
  const [online, setOnline] = useState<boolean | null>(null);

  async function check() {
    try {
      const res = await fetch(`${API_BASE}/api/abp/state`, { method: "GET" });
      setOnline(res.ok);
    } catch (e) {
      setOnline(false);
    }
  }

  useEffect(() => {
    check();
    const id = setInterval(check, 5000);
    return () => clearInterval(id);
  }, []);

  return (
    <div className="ml-auto flex items-center gap-2">
      <span className={`h-2 w-2 rounded-full ${online ? "bg-emerald-400" : online === false ? "bg-rose-400" : "bg-gray-400"}`} />
      <span className="text-sm text-gray-300">{online === null ? "Checking API" : online ? "Connected" : "Offline"}</span>
    </div>
  );
}
