import React, { useEffect, useRef, useState } from 'react';
import { Database, Play, RotateCcw } from 'lucide-react';
import { ui, type Locale } from '../i18n/ui';

export interface SqlPreset {
  label: { pt: string; en: string };
  query: string;
}

export interface SqlSandboxProps {
  locale: Locale;
  schemaName: string;
  setupSql: string;
  relatedExerciseId?: string;
  presets: SqlPreset[];
}

interface QueryTable {
  columns: string[];
  values: unknown[][];
}

export default function SqlPlayground({
  locale,
  schemaName,
  setupSql,
  relatedExerciseId,
  presets,
}: SqlSandboxProps) {
  const t = ui[locale];
  const [query, setQuery] = useState<string>(
    presets[0]?.query || "SELECT name FROM sqlite_master WHERE type='table';",
  );
  const [results, setResults] = useState<QueryTable[]>([]);
  const [error, setError] = useState<string | null>(null);
  const [ready, setReady] = useState(false);
  const dbRef = useRef<any>(null);
  const sqlModuleRef = useRef<any>(null);

  const initDatabase = async () => {
    setError(null);
    try {
      if (!sqlModuleRef.current) {
        const initSqlJs = (await import('sql.js')).default;
        sqlModuleRef.current = await initSqlJs({
          locateFile: () => '/wasm/sql-wasm.wasm',
        });
      }
      if (dbRef.current) {
        dbRef.current.close();
      }
      const db = new sqlModuleRef.current.Database();
      db.run(setupSql);
      dbRef.current = db;
      setReady(true);

      const initialQuery =
        presets[0]?.query || "SELECT name FROM sqlite_master WHERE type='table';";
      setQuery(initialQuery);
      const res = db.exec(initialQuery);
      setResults(res);
    } catch (e: any) {
      setError(e?.message || String(e));
    }
  };

  useEffect(() => {
    initDatabase();
    return () => {
      if (dbRef.current) {
        try {
          dbRef.current.close();
        } catch {}
      }
    };
  }, [setupSql]);

  const runQuery = (sqlToRun?: string) => {
    const target = (sqlToRun ?? query).trim();
    if (!dbRef.current || !target) return;
    setError(null);
    try {
      const res = dbRef.current.exec(target);
      setResults(res);
    } catch (e: any) {
      setResults([]);
      setError(e?.message || String(e));
    }
  };

  return (
    <div className="space-y-4 bg-white p-6 dark:bg-[#0f172a]">
      <div className="flex flex-wrap items-center justify-between gap-2 border-b border-[#e2e8f0] pb-3 dark:border-[#1e293b]">
        <div className="flex flex-wrap items-center gap-2">
          <Database className="h-4 w-4 text-[#1652a0] dark:text-[#60a5fa]" />
          <span className="font-mono text-xs font-bold text-[#0b2e59] dark:text-[#f1f5f9]">
            {schemaName}
          </span>
          {relatedExerciseId && (
            <span className="rounded border border-[#fcd34d] bg-[#fffbeb] px-2 py-0.5 font-mono text-[11px] font-semibold text-[#92400e] dark:border-[#92400e] dark:bg-[#451a03]/60 dark:text-[#fcd34d]">
              {t.sqlRelatedBadge} {relatedExerciseId.toUpperCase()}
            </span>
          )}
        </div>
        <span className="rounded border border-[#bfdbfe] bg-[#eff6ff] px-2.5 py-0.5 text-[11px] font-medium text-[#1e40af] dark:border-[#1e3a8a] dark:bg-[#172554]/60 dark:text-[#93c5fd]">
          {t.sqlEngineNote}
        </span>
      </div>

      {presets.length > 0 && (
        <div>
          <div className="mb-1.5 text-[11px] font-bold uppercase tracking-wider text-[#475569] dark:text-[#94a3b8]">
            {t.sqlPresetsLabel}
          </div>
          <div className="flex flex-wrap gap-1.5">
            {presets.map((p, idx) => (
              <button
                key={idx}
                type="button"
                onClick={() => {
                  setQuery(p.query);
                  runQuery(p.query);
                }}
                className="rounded border border-[#cbd5e1] bg-[#f8fafc] px-2.5 py-1 text-xs font-medium text-[#0b2e59] transition hover:border-[#1652a0] hover:bg-[#eff6ff] dark:border-[#334155] dark:bg-[#1e293b] dark:text-[#e2e8f0] dark:hover:border-[#60a5fa] dark:hover:bg-[#172554]"
              >
                {p.label[locale]}
              </button>
            ))}
          </div>
        </div>
      )}

      <div className="space-y-2">
        <textarea
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          rows={5}
          spellCheck={false}
          className="w-full rounded-md border border-[#cbd5e1] bg-[#0f172a] p-3 font-mono text-xs leading-relaxed text-[#e2e8f0] focus:border-[#1652a0] focus:outline-none dark:border-[#334155] dark:bg-[#020617] dark:focus:border-[#60a5fa]"
        />
        <div className="flex flex-wrap items-center gap-2">
          <button
            type="button"
            disabled={!ready}
            onClick={() => runQuery()}
            className="inline-flex items-center gap-1.5 rounded-md bg-[#1652a0] px-3.5 py-1.5 text-xs font-semibold text-white transition hover:bg-[#0b2e59] disabled:opacity-50 dark:bg-[#1d4ed8] dark:hover:bg-[#2563eb]"
          >
            <Play className="h-3.5 w-3.5" />
            {t.sqlRunBtn}
          </button>
          <button
            type="button"
            onClick={initDatabase}
            className="inline-flex items-center gap-1.5 rounded-md border border-[#cbd5e1] bg-white px-3 py-1.5 text-xs font-semibold text-[#334155] hover:border-[#1652a0] dark:border-[#334155] dark:bg-[#1e293b] dark:text-[#e2e8f0] dark:hover:border-[#60a5fa]"
          >
            <RotateCcw className="h-3.5 w-3.5" />
            {t.sqlResetBtn}
          </button>
        </div>
      </div>

      {!ready && !error && (
        <div className="rounded border border-[#e2e8f0] bg-[#f8fafc] p-4 text-xs text-[#475569] dark:border-[#334155] dark:bg-[#1e293b] dark:text-[#94a3b8]">
          {t.sqlLoading}
        </div>
      )}

      {error && (
        <div className="rounded border border-[#fecaca] bg-[#fef2f2] p-3 font-mono text-xs text-[#991b1b] dark:border-[#7f1d1d] dark:bg-[#450a0a] dark:text-[#fca5a5]">
          {error}
        </div>
      )}

      {ready && !error && results.length === 0 && (
        <div className="rounded border border-[#e2e8f0] bg-[#f8fafc] p-4 text-xs text-[#475569] dark:border-[#334155] dark:bg-[#1e293b] dark:text-[#94a3b8]">
          {t.sqlEmptyResult}
        </div>
      )}

      {results.map((table, tIdx) => (
        <div key={tIdx} className="overflow-x-auto rounded-md border border-[#d5dce6] dark:border-[#334155]">
          <div className="border-b border-[#e2e8f0] bg-[#f8fafc] px-3 py-1.5 font-mono text-[11px] font-semibold text-[#475569] dark:border-[#334155] dark:bg-[#1e293b] dark:text-[#cbd5e1]">
            {table.values.length} {t.sqlRowsReturned}
          </div>
          <table className="min-w-full divide-y divide-[#e2e8f0] text-left text-xs dark:divide-[#1e293b]">
            <thead className="bg-[#0b2e59] text-white dark:bg-[#1e3a8a]">
              <tr>
                {table.columns.map((col, cIdx) => (
                  <th key={cIdx} className="whitespace-nowrap px-3 py-2 font-mono font-semibold">
                    {col}
                  </th>
                ))}
              </tr>
            </thead>
            <tbody className="divide-y divide-[#e2e8f0] bg-white dark:divide-[#1e293b] dark:bg-[#0f172a]">
              {table.values.slice(0, 200).map((row, rIdx) => (
                <tr key={rIdx} className={rIdx % 2 === 1 ? 'bg-[#f8fafc] dark:bg-[#1e293b]/40' : ''}>
                  {row.map((cell, cIdx) => (
                    <td key={cIdx} className="whitespace-nowrap px-3 py-1.5 font-mono text-[#1e293b] dark:text-[#e2e8f0]">
                      {cell === null ? 'NULL' : String(cell)}
                    </td>
                  ))}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      ))}
    </div>
  );
}
