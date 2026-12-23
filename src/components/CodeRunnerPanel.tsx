import React, { useEffect, useState } from 'react';
import {
  AlertTriangle,
  CheckCircle2,
  Clock,
  Edit3,
  Eye,
  Loader2,
  Play,
  RotateCcw,
  Terminal,
  XCircle,
} from 'lucide-react';
import { ui, type Locale } from '../i18n/ui';

export type RunnerLanguage = 'java' | 'csharp' | 'python';

interface ExecuteResult {
  stdout: string;
  stderr: string;
  exitCode: number;
  compileTimeMs: number;
  runTimeMs: number;
  timedOut: boolean;
}

export interface CodeRunnerPanelProps {
  locale: Locale;
  language: RunnerLanguage;
  filename: string;
  initialCode: string;
  defaultStdin?: string;
}

const RUNNER_ENDPOINT = 'https://runner.marcosryan.com/api/v1/execute';

const LANG_LABEL: Record<RunnerLanguage, string> = {
  java: 'Java 21',
  csharp: 'C# (.NET 8)',
  python: 'Python 3',
};

export default function CodeRunnerPanel({
  locale,
  language,
  filename,
  initialCode,
  defaultStdin = '',
}: CodeRunnerPanelProps) {
  const t = ui[locale];
  const [code, setCode] = useState(initialCode);
  const [stdin, setStdin] = useState(defaultStdin);
  const [isEditing, setIsEditing] = useState(false);
  const [running, setRunning] = useState(false);
  const [result, setResult] = useState<ExecuteResult | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    setCode(initialCode);
    setResult(null);
    setError(null);
  }, [initialCode, filename]);

  useEffect(() => {
    setStdin(defaultStdin);
  }, [defaultStdin]);

  const handleRun = async () => {
    setRunning(true);
    setError(null);
    setResult(null);
    try {
      const resp = await fetch(RUNNER_ENDPOINT, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          language,
          filename,
          code,
          stdin,
        }),
      });
      if (resp.status === 429) {
        setError(t.runnerRateLimited);
        return;
      }
      if (!resp.ok) {
        const txt = await resp.text().catch(() => '');
        setError(`${t.runnerOfflineError} (HTTP ${resp.status}${txt ? `: ${txt.slice(0, 140)}` : ''})`);
        return;
      }
      const data = (await resp.json()) as ExecuteResult;
      setResult(data);
    } catch {
      setError(t.runnerOfflineError);
    } finally {
      setRunning(false);
    }
  };

  const handleReset = () => {
    setCode(initialCode);
    setStdin(defaultStdin);
    setResult(null);
    setError(null);
  };

  return (
    <div className="border-t border-[#d5dce6] bg-[#f8fafc] p-4 dark:border-[#1e293b] dark:bg-[#0b1120]">
      <div className="flex flex-wrap items-center justify-between gap-2 pb-3">
        <div className="flex flex-wrap items-center gap-2">
          <span className="inline-flex items-center gap-1.5 rounded bg-[#0b2e59] px-2 py-0.5 font-mono text-[11px] font-semibold text-white dark:bg-[#1d4ed8]">
            <Terminal className="h-3 w-3" />
            {LANG_LABEL[language]}
          </span>
          <span className="font-mono text-xs text-[#475569] dark:text-[#94a3b8]">{filename}</span>
          <span className="text-[11px] text-[#64748b] dark:text-[#64748b]">{t.runnerSandboxNote}</span>
        </div>

        <div className="flex flex-wrap items-center gap-1.5">
          <button
            type="button"
            onClick={() => setIsEditing((v) => !v)}
            className="inline-flex items-center gap-1 rounded border border-[#cbd5e1] bg-white px-2.5 py-1 text-xs font-medium text-[#334155] hover:border-[#1652a0] dark:border-[#334155] dark:bg-[#0f172a] dark:text-[#cbd5e1] dark:hover:border-[#60a5fa]"
          >
            {isEditing ? <Eye className="h-3.5 w-3.5" /> : <Edit3 className="h-3.5 w-3.5" />}
            {isEditing ? t.runnerPreviewCode : t.runnerEditCode}
          </button>

          {code !== initialCode && (
            <button
              type="button"
              onClick={handleReset}
              className="inline-flex items-center gap-1 rounded border border-[#cbd5e1] bg-white px-2.5 py-1 text-xs font-medium text-[#475569] hover:border-[#1652a0] dark:border-[#334155] dark:bg-[#0f172a] dark:text-[#94a3b8] dark:hover:border-[#60a5fa]"
            >
              <RotateCcw className="h-3.5 w-3.5" />
              {t.runnerResetCode}
            </button>
          )}

          <button
            type="button"
            onClick={handleRun}
            disabled={running}
            className="inline-flex items-center gap-1.5 rounded bg-[#059669] px-3 py-1 text-xs font-semibold text-white transition hover:bg-[#047857] disabled:cursor-not-allowed disabled:opacity-60"
          >
            {running ? <Loader2 className="h-3.5 w-3.5 animate-spin" /> : <Play className="h-3.5 w-3.5" />}
            {running ? t.runningCode : t.runCodeBtn}
          </button>
        </div>
      </div>

      {isEditing && (
        <div className="mb-3">
          <p className="mb-1 text-[11px] text-[#64748b] dark:text-[#94a3b8]">{t.runnerEditHint}</p>
          <textarea
            value={code}
            onChange={(e) => setCode(e.target.value)}
            spellCheck={false}
            rows={14}
            className="w-full rounded-md border border-[#cbd5e1] bg-[#0f172a] p-3 font-mono text-xs leading-relaxed text-[#e2e8f0] focus:border-[#1652a0] focus:outline-none dark:border-[#334155] dark:bg-[#020617]"
          />
        </div>
      )}

      <div className="mb-3">
        <label className="mb-1 block text-[11px] font-bold uppercase tracking-wider text-[#475569] dark:text-[#94a3b8]">
          {t.runnerStdinLabel}
        </label>
        <textarea
          value={stdin}
          onChange={(e) => setStdin(e.target.value)}
          placeholder={t.runnerStdinPlaceholder}
          rows={2}
          spellCheck={false}
          className="w-full rounded-md border border-[#cbd5e1] bg-white px-3 py-2 font-mono text-xs text-[#0f172a] placeholder-[#94a3b8] focus:border-[#1652a0] focus:outline-none dark:border-[#334155] dark:bg-[#0f172a] dark:text-[#e2e8f0] dark:placeholder-[#64748b]"
        />
      </div>

      {error && (
        <div className="flex items-start gap-2 rounded-md border border-[#fecaca] bg-[#fef2f2] px-3 py-2.5 text-xs text-[#991b1b] dark:border-[#7f1d1d] dark:bg-[#450a0a]/50 dark:text-[#fca5a5]">
          <AlertTriangle className="mt-0.5 h-3.5 w-3.5 shrink-0" />
          <span>{error}</span>
        </div>
      )}

      {result && (
        <div className="overflow-hidden rounded-md border border-[#cbd5e1] bg-[#0f172a] dark:border-[#334155] dark:bg-[#020617]">
          <div className="flex flex-wrap items-center justify-between gap-2 border-b border-[#1e293b] bg-[#1e293b]/70 px-3 py-2 text-[11px]">
            <span className="flex items-center gap-1.5 font-semibold text-[#e2e8f0]">
              {result.timedOut ? (
                <Clock className="h-3.5 w-3.5 text-[#f59e0b]" />
              ) : result.exitCode === 0 ? (
                <CheckCircle2 className="h-3.5 w-3.5 text-[#34d399]" />
              ) : (
                <XCircle className="h-3.5 w-3.5 text-[#f87171]" />
              )}
              {t.runnerOutputTitle}
            </span>
            <div className="flex flex-wrap items-center gap-3 font-mono text-[#94a3b8]">
              {result.compileTimeMs > 0 && <span>compile: {result.compileTimeMs}ms</span>}
              <span>run: {result.runTimeMs}ms</span>
              <span
                className={
                  result.timedOut
                    ? 'text-[#fbbf24]'
                    : result.exitCode === 0
                      ? 'text-[#34d399]'
                      : 'text-[#f87171]'
                }
              >
                {result.timedOut ? t.runnerTimedOut : `exit ${result.exitCode}`}
              </span>
            </div>
          </div>

          <div className="max-h-[320px] space-y-2 overflow-auto p-3 font-mono text-xs leading-relaxed">
            {result.stdout && (
              <pre className="whitespace-pre-wrap text-[#e2e8f0]">{result.stdout}</pre>
            )}
            {result.stderr && (
              <pre className="whitespace-pre-wrap text-[#fca5a5]">{result.stderr}</pre>
            )}
            {!result.stdout && !result.stderr && (
              <span className="text-[#64748b] italic">(empty output)</span>
            )}
          </div>
        </div>
      )}
    </div>
  );
}
