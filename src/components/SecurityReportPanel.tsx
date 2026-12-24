import React, { useMemo, useState } from 'react';
import {
  CheckCircle2,
  ChevronDown,
  ChevronRight,
  Info,
  ShieldAlert,
  ShieldCheck,
  Terminal,
  Wrench,
} from 'lucide-react';
import { ui, type Locale } from '../i18n/ui';

interface Localized {
  pt: string;
  en: string;
}

export type SecuritySeverity = 'critical' | 'high' | 'medium' | 'low' | 'info';
export type SecurityStatus = 'fixed' | 'mitigated' | 'documented';

export interface SecurityFindingItem {
  id: string;
  title: Localized;
  severity: SecuritySeverity;
  category: string;
  status: SecurityStatus;
  endpoint?: string;
  impact: Localized;
  evidence?: string;
  remediation: Localized;
}

export interface ZapComparison {
  tool?: string;
  baseline: {
    high: number;
    medium: number;
    low: number;
    info: number;
  };
  after: {
    high: number;
    medium: number;
    low: number;
    info: number;
  };
  note?: Localized;
}

export interface SecurityReportData {
  scope: Localized;
  methodology: string[];
  zapComparison?: ZapComparison;
  findings: SecurityFindingItem[];
}

const SEVERITY_ORDER: SecuritySeverity[] = ['critical', 'high', 'medium', 'low', 'info'];

const SEVERITY_LABELS: Record<SecuritySeverity, string> = {
  critical: 'Critical',
  high: 'High',
  medium: 'Medium',
  low: 'Low',
  info: 'Info',
};

function severityBadgeClass(sev: SecuritySeverity): string {
  switch (sev) {
    case 'critical':
      return 'border-[#fca5a5] bg-[#fef2f2] text-[#991b1b] dark:border-[#991b1b] dark:bg-[#450a0a]/60 dark:text-[#fca5a5]';
    case 'high':
      return 'border-[#fdba74] bg-[#fff7ed] text-[#9a3412] dark:border-[#9a3412] dark:bg-[#431407]/60 dark:text-[#fdba74]';
    case 'medium':
      return 'border-[#fde047] bg-[#fefce8] text-[#854d0e] dark:border-[#854d0e] dark:bg-[#422006]/60 dark:text-[#fde047]';
    case 'low':
      return 'border-[#93c5fd] bg-[#eff6ff] text-[#1e40af] dark:border-[#1e3a8a] dark:bg-[#172554]/60 dark:text-[#93c5fd]';
    default:
      return 'border-[#cbd5e1] bg-[#f8fafc] text-[#475569] dark:border-[#334155] dark:bg-[#1e293b] dark:text-[#cbd5e1]';
  }
}

function statusBadgeClass(status: SecurityStatus): string {
  switch (status) {
    case 'fixed':
      return 'border-[#a7f3d0] bg-[#ecfdf5] text-[#065f46] dark:border-[#065f46] dark:bg-[#064e3b]/50 dark:text-[#6ee7b7]';
    case 'mitigated':
      return 'border-[#bfdbfe] bg-[#eff6ff] text-[#1e40af] dark:border-[#1e3a8a] dark:bg-[#172554]/60 dark:text-[#93c5fd]';
    default:
      return 'border-[#cbd5e1] bg-[#f8fafc] text-[#475569] dark:border-[#334155] dark:bg-[#1e293b] dark:text-[#cbd5e1]';
  }
}

export default function SecurityReportPanel({
  locale,
  report,
}: {
  locale: Locale;
  report: SecurityReportData;
}) {
  const t = ui[locale];
  const [sevFilter, setSevFilter] = useState<'all' | SecuritySeverity>('all');
  const [expandedId, setExpandedId] = useState<string | null>(
    report.findings.length > 0 ? report.findings[0].id : null,
  );

  const counts = useMemo(() => {
    const map: Record<SecuritySeverity, number> = {
      critical: 0,
      high: 0,
      medium: 0,
      low: 0,
      info: 0,
    };
    for (const f of report.findings) {
      map[f.severity] += 1;
    }
    return map;
  }, [report.findings]);

  const filteredFindings = useMemo(
    () =>
      sevFilter === 'all'
        ? report.findings
        : report.findings.filter((f) => f.severity === sevFilter),
    [report.findings, sevFilter],
  );

  const statusLabel = (s: SecurityStatus) => {
    if (s === 'fixed') return t.secStatusFixed;
    if (s === 'mitigated') return t.secStatusMitigated;
    return t.secStatusDocumented;
  };

  const renderDeltaBadge = (before: number, after: number) => {
    const delta = after - before;
    if (delta < 0) {
      return (
        <span className="inline-flex items-center rounded border border-[#a7f3d0] bg-[#ecfdf5] px-1.5 py-0.5 font-mono text-[11px] font-bold text-[#065f46] dark:border-[#065f46] dark:bg-[#064e3b]/60 dark:text-[#6ee7b7]">
          {delta}
        </span>
      );
    }
    if (delta === 0) {
      return (
        <span className="inline-flex items-center rounded border border-[#cbd5e1] bg-[#f8fafc] px-1.5 py-0.5 font-mono text-[11px] font-semibold text-[#475569] dark:border-[#334155] dark:bg-[#1e293b] dark:text-[#94a3b8]">
          0
        </span>
      );
    }
    return (
      <span className="inline-flex items-center rounded border border-[#fca5a5] bg-[#fef2f2] px-1.5 py-0.5 font-mono text-[11px] font-bold text-[#991b1b] dark:border-[#991b1b] dark:bg-[#450a0a]/60 dark:text-[#fca5a5]">
        +{delta}
      </span>
    );
  };

  return (
    <div className="space-y-6 bg-white p-6 dark:bg-[#0f172a]">
      {/* Authorized scope & methodology */}
      <div className="rounded-lg border border-[#bfdbfe] bg-[#eff6ff] p-4 dark:border-[#1e3a8a] dark:bg-[#172554]/50">
        <div className="flex items-start gap-2.5">
          <ShieldCheck className="mt-0.5 h-4 w-4 shrink-0 text-[#1652a0] dark:text-[#60a5fa]" />
          <div className="min-w-0 flex-1 space-y-2">
            <div>
              <div className="text-[11px] font-bold uppercase tracking-wider text-[#1e3a8a] dark:text-[#93c5fd]">
                {t.secScopeLabel}
              </div>
              <p className="mt-0.5 text-xs leading-relaxed text-[#1e3a8a] dark:text-[#dbeafe]">
                {report.scope[locale]}
              </p>
            </div>
            {report.methodology.length > 0 && (
              <div>
                <div className="mb-1 text-[11px] font-bold uppercase tracking-wider text-[#1e3a8a] dark:text-[#93c5fd]">
                  {t.secMethodologyLabel}
                </div>
                <div className="flex flex-wrap gap-1.5">
                  {report.methodology.map((m) => (
                    <span
                      key={m}
                      className="rounded border border-[#93c5fd] bg-white px-2 py-0.5 font-mono text-[11px] font-medium text-[#1e40af] dark:border-[#1e40af] dark:bg-[#0f172a] dark:text-[#93c5fd]"
                    >
                      {m}
                    </span>
                  ))}
                </div>
              </div>
            )}
          </div>
        </div>
      </div>

      {/* Severity KPI cards */}
      <div className="grid grid-cols-2 gap-3 sm:grid-cols-5">
        {SEVERITY_ORDER.map((sev) => (
          <button
            key={sev}
            type="button"
            onClick={() => setSevFilter((prev) => (prev === sev ? 'all' : sev))}
            className={`rounded-lg border p-3 text-left transition ${
              sevFilter === sev
                ? 'border-[#1652a0] ring-2 ring-[#1652a0]/20 dark:border-[#60a5fa]'
                : 'border-[#d5dce6] bg-[#f8fafc] hover:border-[#1652a0] dark:border-[#334155] dark:bg-[#1e293b]/60 dark:hover:border-[#60a5fa]'
            }`}
          >
            <div className="text-[11px] font-bold uppercase tracking-wider text-[#475569] dark:text-[#94a3b8]">
              {SEVERITY_LABELS[sev]}
            </div>
            <div className="mt-1 flex items-baseline justify-between">
              <span className="font-mono text-2xl font-bold text-[#0b2e59] dark:text-[#f1f5f9]">
                {counts[sev]}
              </span>
              <span
                className={`rounded border px-1.5 py-0.5 text-[10px] font-semibold uppercase ${severityBadgeClass(sev)}`}
              >
                {sev}
              </span>
            </div>
          </button>
        ))}
      </div>

      {/* Optional OWASP ZAP Baseline vs After */}
      {report.zapComparison && (
        <div className="rounded-lg border border-[#d5dce6] bg-white p-4 dark:border-[#334155] dark:bg-[#1e293b]/40">
          <div className="mb-3 flex flex-wrap items-center justify-between gap-2">
            <h3 className="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-[#0b2e59] dark:text-[#f1f5f9]">
              <ShieldAlert className="h-4 w-4 text-[#1652a0] dark:text-[#60a5fa]" />
              {t.secZapTitle}
            </h3>
            <span className="rounded border border-[#cbd5e1] bg-[#f8fafc] px-2 py-0.5 font-mono text-[11px] font-semibold text-[#334155] dark:border-[#334155] dark:bg-[#0f172a] dark:text-[#cbd5e1]">
              {report.zapComparison.tool || 'OWASP ZAP'}
            </span>
          </div>

          <div className="overflow-x-auto">
            <table className="w-full text-left text-xs">
              <thead>
                <tr className="border-b border-[#e2e8f0] text-[11px] font-bold uppercase tracking-wider text-[#475569] dark:border-[#334155] dark:text-[#94a3b8]">
                  <th className="py-2 pr-4">Severity</th>
                  <th className="py-2 pr-4">{t.secZapBaseline}</th>
                  <th className="py-2 pr-4">{t.secZapAfter}</th>
                  <th className="py-2">Delta</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-[#f1f5f9] dark:divide-[#1e293b]">
                {(['high', 'medium', 'low', 'info'] as const).map((lvl) => {
                  const beforeVal = report.zapComparison!.baseline[lvl];
                  const afterVal = report.zapComparison!.after[lvl];
                  return (
                    <tr key={lvl}>
                      <td className="py-2 pr-4">
                        <span
                          className={`rounded border px-2 py-0.5 text-[11px] font-semibold uppercase ${severityBadgeClass(lvl)}`}
                        >
                          {SEVERITY_LABELS[lvl]}
                        </span>
                      </td>
                      <td className="py-2 pr-4 font-mono font-semibold text-[#334155] dark:text-[#cbd5e1]">
                        {beforeVal}
                      </td>
                      <td className="py-2 pr-4 font-mono font-bold text-[#0b2e59] dark:text-[#f1f5f9]">
                        {afterVal}
                      </td>
                      <td className="py-2">{renderDeltaBadge(beforeVal, afterVal)}</td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>

          {report.zapComparison.note && (
            <p className="mt-3 flex items-start gap-1.5 text-xs text-[#475569] dark:text-[#94a3b8]">
              <Info className="mt-0.5 h-3.5 w-3.5 shrink-0 text-[#1652a0] dark:text-[#60a5fa]" />
              <span>{report.zapComparison.note[locale]}</span>
            </p>
          )}
        </div>
      )}

      {/* Findings list */}
      <div className="space-y-3">
        <div className="flex flex-wrap items-center justify-between gap-2">
          <h3 className="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-[#0b2e59] dark:text-[#f1f5f9]">
            <ShieldAlert className="h-4 w-4 text-[#1652a0] dark:text-[#60a5fa]" />
            {t.secFindingsTitle} ({filteredFindings.length})
          </h3>
          <div className="flex flex-wrap gap-1.5">
            {(['all', ...SEVERITY_ORDER] as const).map((sev) => (
              <button
                key={sev}
                type="button"
                onClick={() => setSevFilter(sev)}
                className={`rounded-md border px-2.5 py-1 text-[11px] font-semibold transition ${
                  sevFilter === sev
                    ? 'border-[#1652a0] bg-[#1652a0] text-white'
                    : 'border-[#cbd5e1] bg-[#f8fafc] text-[#334155] hover:border-[#1652a0] dark:border-[#334155] dark:bg-[#1e293b] dark:text-[#cbd5e1]'
                }`}
              >
                {sev === 'all' ? 'All' : SEVERITY_LABELS[sev]}
              </button>
            ))}
          </div>
        </div>

        <div className="space-y-2.5">
          {filteredFindings.map((finding) => {
            const isOpen = expandedId === finding.id;
            return (
              <div
                key={finding.id}
                className="overflow-hidden rounded-lg border border-[#d5dce6] bg-white dark:border-[#334155] dark:bg-[#1e293b]/40"
              >
                <button
                  type="button"
                  onClick={() => setExpandedId(isOpen ? null : finding.id)}
                  className="flex w-full flex-wrap items-center justify-between gap-2 px-4 py-3 text-left transition hover:bg-[#f8fafc] dark:hover:bg-[#1e293b]/80"
                >
                  <div className="flex min-w-0 flex-1 items-center gap-2.5">
                    {isOpen ? (
                      <ChevronDown className="h-4 w-4 shrink-0 text-[#475569] dark:text-[#94a3b8]" />
                    ) : (
                      <ChevronRight className="h-4 w-4 shrink-0 text-[#475569] dark:text-[#94a3b8]" />
                    )}
                    <span
                      className={`shrink-0 rounded border px-1.5 py-0.5 text-[10px] font-bold uppercase ${severityBadgeClass(finding.severity)}`}
                    >
                      {finding.severity}
                    </span>
                    <span className="truncate text-sm font-semibold text-[#0b2e59] dark:text-[#f1f5f9]">
                      {finding.title[locale]}
                    </span>
                  </div>
                  <div className="flex flex-wrap items-center gap-1.5">
                    <span className="rounded border border-[#cbd5e1] bg-[#f8fafc] px-2 py-0.5 font-mono text-[10px] font-medium text-[#334155] dark:border-[#334155] dark:bg-[#0f172a] dark:text-[#cbd5e1]">
                      {finding.category}
                    </span>
                    <span
                      className={`inline-flex items-center gap-1 rounded border px-2 py-0.5 text-[10px] font-semibold ${statusBadgeClass(finding.status)}`}
                    >
                      <CheckCircle2 className="h-3 w-3" />
                      {statusLabel(finding.status)}
                    </span>
                  </div>
                </button>

                {isOpen && (
                  <div className="space-y-3 border-t border-[#e2e8f0] bg-[#f8fafc]/60 px-4 py-4 text-xs dark:border-[#334155] dark:bg-[#0f172a]/70">
                    {finding.endpoint && (
                      <div className="inline-block rounded border border-[#cbd5e1] bg-white px-2.5 py-1 font-mono text-[11px] font-semibold text-[#0b2e59] dark:border-[#334155] dark:bg-[#1e293b] dark:text-[#93c5fd]">
                        {finding.endpoint}
                      </div>
                    )}

                    <div>
                      <div className="mb-1 text-[11px] font-bold uppercase tracking-wider text-[#0b2e59] dark:text-[#e2e8f0]">
                        {t.secImpactLabel}
                      </div>
                      <p className="leading-relaxed text-[#334155] dark:text-[#cbd5e1]">
                        {finding.impact[locale]}
                      </p>
                    </div>

                    {finding.evidence && (
                      <div>
                        <div className="mb-1 flex items-center gap-1.5 text-[11px] font-bold uppercase tracking-wider text-[#475569] dark:text-[#94a3b8]">
                          <Terminal className="h-3.5 w-3.5 text-[#1652a0] dark:text-[#60a5fa]" />
                          {t.secEvidenceLabel}
                        </div>
                        <pre className="max-h-[280px] overflow-auto rounded bg-[#0f172a] p-3 font-mono text-[11px] leading-relaxed text-[#e2e8f0] dark:bg-[#020617]">
                          <code>{finding.evidence}</code>
                        </pre>
                      </div>
                    )}

                    <div className="rounded-md border border-[#a7f3d0] bg-[#ecfdf5]/70 p-3 dark:border-[#065f46] dark:bg-[#064e3b]/30">
                      <div className="mb-1 flex items-center gap-1.5 text-[11px] font-bold uppercase tracking-wider text-[#065f46] dark:text-[#6ee7b7]">
                        <Wrench className="h-3.5 w-3.5" />
                        {t.secRemediationLabel}
                      </div>
                      <p className="leading-relaxed text-[#064e3b] dark:text-[#d1fae5]">
                        {finding.remediation[locale]}
                      </p>
                    </div>
                  </div>
                )}
              </div>
            );
          })}
        </div>
      </div>
    </div>
  );
}
