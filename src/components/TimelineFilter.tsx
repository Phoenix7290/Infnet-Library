import React, { useState } from 'react';
import {
  ArrowRight,
  BookOpen,
  Calendar,
  Code2,
  Database,
  FileText,
  FlaskConical,
  FolderGit2,
  Layers,
  Play,
  Search,
  ShieldCheck,
} from 'lucide-react';
import { ui, type Locale } from '../i18n/ui';

export interface TimelineWorkCard {
  id: string;
  year: number;
  term: string;
  discipline: string;
  block: string;
  kind: 'playground' | 'case-study';
  assessmentType: 'TP' | 'AT' | 'PB' | 'EXT';
  date: string;
  title: string;
  objective: string;
  stack: string[];
  demoStatus: 'live-browser' | 'planned-api-proxy' | 'cataloged';
  exercisesCount: number;
  testSummaryLabel?: string;
  hasSqlSandbox?: boolean;
}

const ALL_TERMS = ['all', '24E1', '24E2', '24E3', '24E4', '25E1', '25E2', '25E3', '25E4'] as const;

export default function TimelineFilter({
  locale,
  works,
}: {
  locale: Locale;
  works: TimelineWorkCard[];
}) {
  const t = ui[locale];
  const [yearFilter, setYearFilter] = useState<'all' | 2024 | 2025>('all');
  const [kindFilter, setKindFilter] = useState<'all' | 'playground' | 'case-study'>('all');
  const [termFilter, setTermFilter] = useState<string>('all');
  const [query, setQuery] = useState<string>('');

  const availableTerms = ALL_TERMS.filter((term) => {
    if (term === 'all') return true;
    if (yearFilter === 2024) return term.startsWith('24');
    if (yearFilter === 2025) return term.startsWith('25');
    return true;
  });

  const handleYearChange = (nextYear: 'all' | 2024 | 2025) => {
    setYearFilter(nextYear);
    if (
      termFilter !== 'all' &&
      ((nextYear === 2024 && !termFilter.startsWith('24')) ||
        (nextYear === 2025 && !termFilter.startsWith('25')))
    ) {
      setTermFilter('all');
    }
  };

  const q = query.trim().toLowerCase();
  const visible = works.filter((w) => {
    if (yearFilter !== 'all' && w.year !== yearFilter) return false;
    if (kindFilter !== 'all' && w.kind !== kindFilter) return false;
    if (termFilter !== 'all' && w.term !== termFilter) return false;
    if (q) {
      const hay = `${w.title} ${w.discipline} ${w.block} ${w.objective} ${w.stack.join(' ')}`.toLowerCase();
      if (!hay.includes(q)) return false;
    }
    return true;
  });

  const totalExercises = works.reduce((acc, w) => acc + w.exercisesCount, 0);

  const statusBadge = (status: TimelineWorkCard['demoStatus']) => {
    if (status === 'live-browser') {
      return (
        <span className="inline-flex items-center gap-1 rounded border border-[#a7f3d0] bg-[#ecfdf5] px-2 py-0.5 text-[11px] font-semibold text-[#065f46]">
          <Play className="h-3 w-3" />
          {t.statusLive}
        </span>
      );
    }
    if (status === 'planned-api-proxy') {
      return (
        <span className="inline-flex items-center gap-1 rounded border border-[#bfdbfe] bg-[#eff6ff] px-2 py-0.5 text-[11px] font-semibold text-[#1e40af]">
          <ShieldCheck className="h-3 w-3" />
          {t.statusPlannedProxy}
        </span>
      );
    }
    return (
      <span className="inline-flex items-center gap-1 rounded border border-[#cbd5e1] bg-[#f8fafc] px-2 py-0.5 text-[11px] font-semibold text-[#475569]">
        <FileText className="h-3 w-3" />
        {t.statusCataloged}
      </span>
    );
  };

  return (
    <div className="space-y-6">
      <div className="rounded-lg border border-[#d5dce6] bg-white p-4">
        <div className="flex flex-wrap items-center justify-between gap-3 border-b border-[#e2e8f0] pb-3">
          <h2 className="flex items-center gap-2 text-base font-bold text-[#0b2e59]">
            <Layers className="h-5 w-5 text-[#1652a0]" />
            {t.timelineHeader}
          </h2>
          <div className="flex items-center gap-3 text-xs font-medium text-[#475569]">
            <span>
              <strong className="text-[#0b2e59]">{works.length}</strong> {t.totalWorksLabel}
            </span>
            <span className="text-[#cbd5e1]">|</span>
            <span>
              <strong className="text-[#0b2e59]">{totalExercises}</strong> {t.totalExercisesLabel}
            </span>
          </div>
        </div>

        <div className="mt-3 flex flex-wrap items-center gap-1.5 border-b border-[#f1f5f9] pb-3">
          {(['all', 2024, 2025] as const).map((yr) => (
            <button
              key={String(yr)}
              type="button"
              onClick={() => handleYearChange(yr)}
              className={`rounded-md border px-3 py-1 font-mono text-xs font-semibold transition ${
                yearFilter === yr
                  ? 'border-[#1652a0] bg-[#1652a0] text-white'
                  : 'border-[#cbd5e1] bg-[#f8fafc] text-[#334155] hover:bg-white'
              }`}
            >
              {yr === 'all' ? t.filterAllYears : yr}
            </button>
          ))}
        </div>

        <div className="mt-3 grid gap-3 md:grid-cols-12">
          <div className="relative md:col-span-4">
            <Search className="pointer-events-none absolute left-3 top-2.5 h-4 w-4 text-[#64748b]" />
            <input
              type="search"
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              placeholder={t.searchPlaceholder}
              className="w-full rounded-md border border-[#cbd5e1] bg-[#f8fafc] py-2 pl-9 pr-3 text-xs text-[#0f172a] placeholder-[#64748b] focus:border-[#1652a0] focus:bg-white focus:outline-none"
            />
          </div>

          <div className="flex flex-wrap gap-1 md:col-span-5">
            {availableTerms.map((term) => (
              <button
                key={term}
                type="button"
                onClick={() => setTermFilter(term)}
                className={`rounded-md border px-2.5 py-1.5 font-mono text-xs font-semibold transition ${
                  termFilter === term
                    ? 'border-[#0b2e59] bg-[#0b2e59] text-white'
                    : 'border-[#cbd5e1] bg-white text-[#334155] hover:bg-[#f1f5f9]'
                }`}
              >
                {term === 'all' ? t.filterAllTerms : term}
              </button>
            ))}
          </div>

          <div className="flex flex-wrap gap-1 md:col-span-3 md:justify-end">
            {(
              [
                ['all', t.filterAllKinds],
                ['playground', 'TP'],
                ['case-study', 'AT / PB / Ext'],
              ] as const
            ).map(([key, label]) => (
              <button
                key={key}
                type="button"
                onClick={() => setKindFilter(key)}
                className={`rounded-md border px-2.5 py-1.5 text-xs font-semibold transition ${
                  kindFilter === key
                    ? 'border-[#1652a0] bg-[#1652a0] text-white'
                    : 'border-[#cbd5e1] bg-white text-[#334155] hover:bg-[#f1f5f9]'
                }`}
              >
                {label}
              </button>
            ))}
          </div>
        </div>
      </div>

      {visible.length === 0 ? (
        <div className="rounded-lg border border-[#d5dce6] bg-white p-10 text-center text-sm text-[#475569]">
          {t.noResults}
        </div>
      ) : (
        <div className="relative space-y-4 border-l-2 border-[#bfdbfe] pl-6">
          {visible.map((w) => (
            <article
              key={w.id}
              className="relative rounded-lg border border-[#d5dce6] bg-white p-5 transition hover:border-[#1652a0]"
            >
              <span className="absolute -left-[31px] top-6 h-3 w-3 rounded-full border-2 border-white bg-[#1652a0]" />

              <div className="flex flex-wrap items-center justify-between gap-2">
                <div className="flex flex-wrap items-center gap-2 text-xs">
                  <span className="rounded bg-[#0b2e59] px-2 py-0.5 font-mono font-semibold text-white">
                    {w.term} · {w.assessmentType}
                  </span>
                  <span className="inline-flex items-center gap-1 font-mono text-[#475569]">
                    <Calendar className="h-3.5 w-3.5 text-[#1652a0]" />
                    {w.date}
                  </span>
                  <span className="text-[#cbd5e1]">|</span>
                  <span className="inline-flex items-center gap-1 font-medium text-[#1e293b]">
                    <BookOpen className="h-3.5 w-3.5 text-[#1652a0]" />
                    {w.discipline}
                  </span>
                </div>
                {statusBadge(w.demoStatus)}
              </div>

              <h3 className="mt-2.5 text-lg font-bold text-[#0b2e59]">{w.title}</h3>
              <p className="mt-1.5 text-sm leading-relaxed text-[#334155]">{w.objective}</p>

              <div className="mt-4 flex flex-wrap items-center justify-between gap-3 border-t border-[#f1f5f9] pt-3">
                <div className="flex flex-wrap items-center gap-1.5">
                  {w.stack.map((tech) => (
                    <span
                      key={tech}
                      className="rounded border border-[#cbd5e1] bg-[#f8fafc] px-2 py-0.5 font-mono text-[11px] font-medium text-[#334155]"
                    >
                      {tech}
                    </span>
                  ))}
                  {w.exercisesCount > 0 && (
                    <span className="inline-flex items-center gap-1 rounded border border-[#bfdbfe] bg-[#eff6ff] px-2 py-0.5 text-[11px] font-semibold text-[#1e40af]">
                      <Code2 className="h-3 w-3" />
                      {w.exercisesCount} {t.exercisesCount}
                    </span>
                  )}
                  {w.testSummaryLabel && (
                    <span className="inline-flex items-center gap-1 rounded border border-[#a7f3d0] bg-[#ecfdf5] px-2 py-0.5 font-mono text-[11px] font-semibold text-[#065f46]">
                      <FlaskConical className="h-3 w-3" />
                      {w.testSummaryLabel}
                    </span>
                  )}
                  {w.hasSqlSandbox && (
                    <span className="inline-flex items-center gap-1 rounded border border-[#bfdbfe] bg-[#eff6ff] px-2 py-0.5 font-mono text-[11px] font-semibold text-[#1e40af]">
                      <Database className="h-3 w-3" />
                      SQL WASM
                    </span>
                  )}
                </div>

                <a
                  href={`/${locale}/works/${w.id}/`}
                  className="inline-flex items-center gap-1.5 rounded-md bg-[#1652a0] px-3.5 py-1.5 text-xs font-semibold text-white transition hover:bg-[#0b2e59]"
                >
                  <FolderGit2 className="h-3.5 w-3.5" />
                  {t.openWork}
                  <ArrowRight className="h-3.5 w-3.5" />
                </a>
              </div>
            </article>
          ))}
        </div>
      )}
    </div>
  );
}
