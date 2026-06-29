import type { PropsWithChildren } from "react";

type MonitorCardProps = PropsWithChildren<{
  title: string;
  subtitle?: string;
}>;

export default function MonitorCard({ title, subtitle, children }: MonitorCardProps) {
  return (
    <section className="rounded-xl border border-slate-800 bg-slate-900/70 p-4 shadow-2xl shadow-slate-950/40">
      <header className="mb-3 flex items-end justify-between">
        <h2 className="text-lg font-semibold text-slate-100">{title}</h2>
        {subtitle ? <p className="text-xs uppercase tracking-wider text-slate-400">{subtitle}</p> : null}
      </header>
      {children}
    </section>
  );
}
