import React, { useMemo, useState } from 'react';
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
  LayoutGrid,
  List,
  Play,
  Search,
  ShieldAlert,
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
  hasSecurityReport?: boolean;
  hasNotebook?: boolean;
}

const ALL_TERMS = [
  'all',
  '24E1',
  '24E2',
  '24E3',
  '24E4',
  '25E1',
  '25E2',
  '25E3',
  '25E4',
  '26E1',
  '26E2',
  '26E3',
  '26E4',
] as const;

interface DisciplineGroup {
  key: string;
  year: number;
  term: string;
  discipline: string;
  block: string;
  earliestDate: string;
  totalExercises: number;
  stack: string[];
  items: TimelineWorkCard[];
}

function deliverableRank(w: TimelineWorkCard): number {
  const id = w.id.toLowerCase();
  if (id.includes('-tp1')) return 1;
  if (id.includes('-tp2')) return 2;
  if (id.includes('-tp3')) return 3;
  if (id.includes('-tp4')) return 4;
  if (id.includes('-tp5')) return 5;
  if (id.includes('-prata')) return 6;
  if (id.includes('-ouro')) return 7;
  if (w.assessmentType === 'TP') return 8;
  if (w.assessmentType === 'AT') return 9;
  if (w.assessmentType === 'PB') return 10;
  return 11;
}

function shortDeliverableLabel(w: TimelineWorkCard): string {
  const id = w.id.toLowerCase();
  if (id.includes('-tp1')) return 'TP1';
  if (id.includes('-tp2')) return 'TP2';
  if (id.includes('-tp3')) return 'TP3';
  if (id.includes('-tp4')) return 'TP4';
  if (id.includes('-tp5')) return 'TP5';
  if (id.includes('-prata')) return 'Prata';
  if (id.includes('-ouro')) return 'Ouro';
  return w.assessmentType;
}

function statusDotClass(status: TimelineWorkCard['demoStatus']): string {
  if (status === 'live-browser') return 'bg-[#10b981]';
  if (status === 'planned-api-proxy') return 'bg-[#3b82f6]';
  return 'bg-[#94a3b8]';
}

function statusLabel(
  status: TimelineWorkCard['demoStatus'],
  t: (typeof ui)[Locale],
): string {
  if (status === 'live-browser') return t.statusLive;
  if (status === 'planned-api-proxy') return t.statusPlannedProxy;
  return t.statusCataloged;
}

export default function TimelineFilter({
  locale,
  works,
}: {
  locale: Locale;
  works: TimelineWorkCard[];
}) {
  const t = ui[locale];
  const [yearFilter, setYearFilter] = useState<'all' | 2024 | 2025 | 2026>('all');
  const [kindFilter, setKindFilter] = useState<'all' | 'playground' | 'case-study'>('all');
  const [termFilter, setTermFilter] = useState<string>('all');
  const [query, setQuery] = useState<string>('');
  const [viewMode, setViewMode] = useState<'discipline' | 'flat'>('discipline');

  const availableTerms = ALL_TERMS.filter((term) => {
    if (term === 'all') return true;
    if (yearFilter === 2024) return term.startsWith('24');
    if (yearFilter === 2025) return term.startsWith('25');
    if (yearFilter === 2026) return term.startsWith('26');
    return true;
  });

  const handleYearChange = (nextYear: 'all' | 2024 | 2025 | 2026) => {
    setYearFilter(nextYear);
    if (
      termFilter !== 'all' &&
      ((nextYear === 2024 && !termFilter.startsWith('24')) ||
        (nextYear === 2025 && !termFilter.startsWith('25')) ||
        (nextYear === 2026 && !termFilter.startsWith('26')))
    ) {
      setTermFilter('all');
    }
  };

  const q = query.trim().toLowerCase();
  const visible = useMemo(
    () =>
      works.filter((w) => {
        if (yearFilter !== 'all' && w.year !== yearFilter) return false;
        if (kindFilter !== 'all' && w.kind !== kindFilter) return false;
        if (termFilter !== 'all' && w.term !== termFilter) return false;
        if (q) {
          const hay = `${w.title} ${w.discipline} ${w.block} ${w.objective} ${w.stack.join(' ')}`.toLowerCase();
          if (!hay.includes(q)) return false;
        }
        return true;
      }),
    [works, yearFilter, kindFilter, termFilter, q],
  );

  const grouped = useMemo<DisciplineGroup[]>(() => {
    const map = new Map<string, DisciplineGroup>();
    for (const w of visible) {
      const key = `${w.year}::${w.term}::${w.discipline}`;
      let g = map.get(key);
      if (!g) {
        g = {
          key,
          year: w.year,
          term: w.term,
          discipline: w.discipline,
          block: w.block,
          earliestDate: w.date,
          totalExercises: 0,
          stack: [],
          items: [],
        };
        map.set(key, g);
      }
      g.items.push(w);
      g.totalExercises += w.exercisesCount;
      if (w.date < g.earliestDate) g.earliestDate = w.date;
      for (const tech of w.stack) {
        if (!g.stack.includes(tech)) g.stack.push(tech);
      }
    }

    const result = Array.from(map.values());
    for (const g of result) {
      g.items.sort((a, b) => {
        const ra = deliverableRank(a);
        const rb = deliverableRank(b);
        if (ra !== rb) return ra - rb;
        const dc = a.date.localeCompare(b.date);
        return dc !== 0 ? dc : a.id.localeCompare(b.id);
      });
    }
    result.sort((a, b) => a.earliestDate.localeCompare(b.earliestDate));
    return result;
  }, [visible]);

  const totalExercises = works.reduce((acc, w) => acc + w.exercisesCount, 0);

  const statusBadge = (status: TimelineWorkCard['demoStatus']) => {
    if (status === 'live-browser') {
      return (
        <span className="inline-flex items-center gap-1 rounded border border-[#a7f3d0] bg-[#ecfdf5] px-2 py-0.5 text-[11px] font-semibold text-[#065f46] dark:border-[#065f46] dark:bg-[#064e3b]/50 dark:text-[#6ee7b7]">
          <Play className="h-3 w-3" />
          {t.statusLive}
        </span>
      );
    }
    if (status === 'planned-api-proxy') {
      return (
        <span className="inline-flex items-center gap-1 rounded border border-[#bfdbfe] bg-[#eff6ff] px-2 py-0.5 text-[11px] font-semibold text-[#1e40af] dark:border-[#1e3a8a] dark:bg-[#172554]/60 dark:text-[#93c5fd]">
          <ShieldCheck className="h-3 w-3" />
          {t.statusPlannedProxy}
        </span>
      );
    }
    return (
      <span className="inline-flex items-center gap-1 rounded border border-[#cbd5e1] bg-[#f8fafc] px-2 py-0.5 text-[11px] font-semibold text-[#475569] dark:border-[#334155] dark:bg-[#1e293b] dark:text-[#cbd5e1]">
        <FileText className="h-3 w-3" />
        {t.statusCataloged}
      </span>
    );
  };

  return (
    <div className="space-y-6">
      <div className="rounded-lg border border-[#d5dce6] bg-white p-4 dark:border-[#1e293b] dark:bg-[#0f172a]">
        <div className="flex flex-wrap items-center justify-between gap-3 border-b border-[#e2e8f0] pb-3 dark:border-[#1e293b]">
          <h2 className="flex items-center gap-2 text-base font-bold text-[#0b2e59] dark:text-[#f1f5f9]">
            <Layers className="h-5 w-5 text-[#1652a0] dark:text-[#60a5fa]" />
            {t.timelineHeader}
          </h2>
          <div className="flex items-center gap-3 text-xs font-medium text-[#475569] dark:text-[#94a3b8]">
            <span>
              <strong className="text-[#0b2e59] dark:text-[#f1f5f9]">{works.length}</strong>{' '}
              {t.totalWorksLabel}
            </span>
            <span className="text-[#cbd5e1] dark:text-[#334155]">|</span>
            <span>
              <strong className="text-[#0b2e59] dark:text-[#f1f5f9]">{totalExercises}</strong>{' '}
              {t.totalExercisesLabel}
            </span>
          </div>
        </div>

        <div className="mt-3 flex flex-wrap items-center gap-1.5 border-b border-[#f1f5f9] pb-3 dark:border-[#1e293b]">
          {(['all', 2024, 2025, 2026] as const).map((yr) => (
            <button
              key={String(yr)}
              type="button"
              onClick={() => handleYearChange(yr)}
              className={`rounded-md border px-3 py-1 font-mono text-xs font-semibold transition ${
                yearFilter === yr
                  ? 'border-[#1652a0] bg-[#1652a0] text-white'
                  : 'border-[#cbd5e1] bg-[#f8fafc] text-[#334155] hover:bg-white dark:border-[#334155] dark:bg-[#1e293b] dark:text-[#cbd5e1] dark:hover:bg-[#334155]'
              }`}
            >
              {yr === 'all' ? t.filterAllYears : yr}
            </button>
          ))}
        </div>

        {/* Faixa 1: Busca ampla + contador + toggle de visualização */}
        <div className="mt-3 flex flex-wrap items-center gap-3">
          <div className="relative min-w-[240px] flex-1">
            <Search className="pointer-events-none absolute left-3 top-2.5 h-4 w-4 text-[#64748b] dark:text-[#94a3b8]" />
            <input
              type="search"
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              placeholder={t.searchPlaceholder}
              className="w-full rounded-md border border-[#cbd5e1] bg-[#f8fafc] py-2 pl-9 pr-3 text-xs text-[#0f172a] placeholder-[#64748b] focus:border-[#1652a0] focus:bg-white focus:outline-none dark:border-[#334155] dark:bg-[#1e293b] dark:text-[#f1f5f9] dark:placeholder-[#94a3b8] dark:focus:border-[#60a5fa] dark:focus:bg-[#0f172a]"
            />
          </div>

          <span className="whitespace-nowrap font-mono text-xs font-semibold text-[#475569] dark:text-[#94a3b8]">
            {visible.length} {t.resultsShownLabel}
          </span>

          <div className="inline-flex shrink-0 items-center rounded-md border border-[#cbd5e1] bg-[#f8fafc] p-0.5 dark:border-[#334155] dark:bg-[#1e293b]">
            <button
              type="button"
              onClick={() => setViewMode('discipline')}
              className={`inline-flex items-center gap-1.5 whitespace-nowrap rounded px-2.5 py-1 text-xs font-semibold transition ${
                viewMode === 'discipline'
                  ? 'bg-[#0b2e59] text-white dark:bg-[#1d4ed8]'
                  : 'text-[#475569] hover:text-[#0b2e59] dark:text-[#cbd5e1] dark:hover:text-white'
              }`}
            >
              <LayoutGrid className="h-3.5 w-3.5" />
              {t.viewByDiscipline}
            </button>
            <button
              type="button"
              onClick={() => setViewMode('flat')}
              className={`inline-flex items-center gap-1.5 whitespace-nowrap rounded px-2.5 py-1 text-xs font-semibold transition ${
                viewMode === 'flat'
                  ? 'bg-[#0b2e59] text-white dark:bg-[#1d4ed8]'
                  : 'text-[#475569] hover:text-[#0b2e59] dark:text-[#cbd5e1] dark:hover:text-white'
              }`}
            >
              <List className="h-3.5 w-3.5" />
              {t.viewAllWorks}
            </button>
          </div>
        </div>

        {/* Faixa 2: Períodos à esquerda + Tipo à direita com altura uniforme */}
        <div className="mt-3 flex flex-wrap items-center justify-between gap-2 border-t border-[#f1f5f9] pt-3 dark:border-[#1e293b]">
          <div className="flex flex-wrap items-center gap-1.5">
            {availableTerms.map((term) => (
              <button
                key={term}
                type="button"
                onClick={() => setTermFilter(term)}
                className={`whitespace-nowrap rounded-md border px-2.5 py-1.5 font-mono text-xs font-semibold transition ${
                  termFilter === term
                    ? 'border-[#0b2e59] bg-[#0b2e59] text-white dark:border-[#2563eb] dark:bg-[#2563eb]'
                    : 'border-[#cbd5e1] bg-white text-[#334155] hover:bg-[#f1f5f9] dark:border-[#334155] dark:bg-[#1e293b] dark:text-[#cbd5e1] dark:hover:bg-[#334155]'
                }`}
              >
                {term === 'all' ? t.filterAllTerms : term}
              </button>
            ))}
          </div>

          <div className="flex shrink-0 items-center gap-1.5">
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
                className={`whitespace-nowrap rounded-md border px-2.5 py-1.5 text-xs font-semibold transition ${
                  kindFilter === key
                    ? 'border-[#1652a0] bg-[#1652a0] text-white'
                    : 'border-[#cbd5e1] bg-white text-[#334155] hover:bg-[#f1f5f9] dark:border-[#334155] dark:bg-[#1e293b] dark:text-[#cbd5e1] dark:hover:bg-[#334155]'
                }`}
              >
                {label}
              </button>
            ))}
          </div>
        </div>

        <div className="mt-3 flex flex-wrap items-center gap-x-4 gap-y-1.5 border-t border-[#f1f5f9] pt-2.5 text-[11px] font-medium text-[#64748b] dark:border-[#1e293b] dark:text-[#94a3b8]">
          {(['live-browser', 'planned-api-proxy', 'cataloged'] as const).map((st) => (
            <span key={st} className="inline-flex items-center gap-1.5">
              <span className={`h-2 w-2 shrink-0 rounded-full ${statusDotClass(st)}`} />
              {statusLabel(st, t)}
            </span>
          ))}
        </div>
      </div>

      {visible.length === 0 ? (
        <div className="rounded-lg border border-[#d5dce6] bg-white p-10 text-center text-sm text-[#475569] dark:border-[#1e293b] dark:bg-[#0f172a] dark:text-[#94a3b8]">
          {t.noResults}
        </div>
      ) : viewMode === 'discipline' ? (
        <div className="relative space-y-4 border-l-2 border-[#bfdbfe] pl-6 dark:border-[#1e3a8a]">
          {grouped.map((g) => (
            <article
              key={g.key}
              className="relative rounded-lg border border-[#d5dce6] bg-white p-5 transition hover:border-[#1652a0] dark:border-[#1e293b] dark:bg-[#0f172a] dark:hover:border-[#60a5fa]"
            >
              <span className="absolute -left-[31px] top-6 h-3 w-3 rounded-full border-2 border-white bg-[#1652a0] dark:border-[#0b1120] dark:bg-[#3b82f6]" />

              <div className="flex flex-wrap items-start justify-between gap-2">
                <div className="space-y-1">
                  <div className="flex flex-wrap items-center gap-2 text-xs">
                    <span className="rounded bg-[#0b2e59] px-2 py-0.5 font-mono font-semibold text-white dark:bg-[#1d4ed8]">
                      {g.term}
                    </span>
                    <span className="font-medium text-[#475569] dark:text-[#94a3b8]">{g.block}</span>
                  </div>
                  <h3 className="flex items-center gap-2 text-lg font-bold text-[#0b2e59] dark:text-[#f1f5f9]">
                    <BookOpen className="h-4 w-4 shrink-0 text-[#1652a0] dark:text-[#60a5fa]" />
                    {g.discipline}
                  </h3>
                </div>

                <div className="flex items-center gap-2 text-xs font-medium text-[#475569] dark:text-[#94a3b8]">
                  <span className="rounded border border-[#cbd5e1] bg-[#f8fafc] px-2 py-0.5 font-mono dark:border-[#334155] dark:bg-[#1e293b] dark:text-[#cbd5e1]">
                    {g.items.length} {t.deliverablesLabel}
                  </span>
                  {g.totalExercises > 0 && (
                    <span className="inline-flex items-center gap-1 rounded border border-[#bfdbfe] bg-[#eff6ff] px-2 py-0.5 font-mono font-semibold text-[#1e40af] dark:border-[#1e3a8a] dark:bg-[#172554]/60 dark:text-[#93c5fd]">
                      <Code2 className="h-3 w-3" />
                      {g.totalExercises} {t.exercisesCount}
                    </span>
                  )}
                </div>
              </div>

              {g.stack.length > 0 && (
                <div className="mt-3 flex flex-wrap gap-1.5">
                  {g.stack.slice(0, 6).map((tech) => (
                    <span
                      key={tech}
                      className="rounded border border-[#cbd5e1] bg-[#f8fafc] px-2 py-0.5 font-mono text-[11px] font-medium text-[#334155] dark:border-[#334155] dark:bg-[#1e293b] dark:text-[#cbd5e1]"
                    >
                      {tech}
                    </span>
                  ))}
                </div>
              )}

              <div className="mt-4 grid gap-2 border-t border-[#f1f5f9] pt-3 sm:grid-cols-2 lg:grid-cols-3 dark:border-[#1e293b]">
                {g.items.map((w) => (
                  <a
                    key={w.id}
                    href={`/${locale}/works/${w.id}/`}
                    className="group flex items-center justify-between gap-2 rounded-md border border-[#cbd5e1] bg-[#f8fafc] px-3 py-2 text-xs transition hover:border-[#1652a0] hover:bg-white dark:border-[#334155] dark:bg-[#1e293b]/70 dark:hover:border-[#60a5fa] dark:hover:bg-[#1e293b]"
                  >
                    <div className="min-w-0">
                      <div className="flex items-center gap-1.5">
                        <span
                          className={`h-2 w-2 shrink-0 rounded-full ${statusDotClass(w.demoStatus)}`}
                          title={statusLabel(w.demoStatus, t)}
                          aria-label={statusLabel(w.demoStatus, t)}
                        />
                        <span className="font-mono font-bold text-[#0b2e59] dark:text-[#f1f5f9]">
                          {shortDeliverableLabel(w)}
                        </span>
                        {w.exercisesCount > 0 && (
                          <span className="font-mono text-[11px] text-[#64748b] dark:text-[#94a3b8]">
                            ({w.exercisesCount})
                          </span>
                        )}
                        {w.hasSqlSandbox && (
                          <Database className="h-3 w-3 text-[#1652a0] dark:text-[#60a5fa]" />
                        )}
                        {w.hasSecurityReport && (
                          <ShieldAlert className="h-3 w-3 text-[#dc2626] dark:text-[#f87171]" />
                        )}
                        {w.hasNotebook && (
                          <BookOpen className="h-3 w-3 text-[#059669] dark:text-[#34d399]" />
                        )}
                      </div>
                      <div className="mt-0.5 truncate text-[11px] text-[#475569] dark:text-[#94a3b8]">
                        {w.title}
                      </div>
                    </div>
                    <ArrowRight className="h-3.5 w-3.5 shrink-0 text-[#64748b] transition group-hover:translate-x-0.5 group-hover:text-[#1652a0] dark:text-[#94a3b8] dark:group-hover:text-[#60a5fa]" />
                  </a>
                ))}
              </div>
            </article>
          ))}
        </div>
      ) : (
        <div className="relative space-y-4 border-l-2 border-[#bfdbfe] pl-6 dark:border-[#1e3a8a]">
          {visible.map((w) => (
            <article
              key={w.id}
              className="relative rounded-lg border border-[#d5dce6] bg-white p-5 transition hover:border-[#1652a0] dark:border-[#1e293b] dark:bg-[#0f172a] dark:hover:border-[#60a5fa]"
            >
              <span className="absolute -left-[31px] top-6 h-3 w-3 rounded-full border-2 border-white bg-[#1652a0] dark:border-[#0b1120] dark:bg-[#3b82f6]" />

              <div className="flex flex-wrap items-center justify-between gap-2">
                <div className="flex flex-wrap items-center gap-2 text-xs">
                  <span className="rounded bg-[#0b2e59] px-2 py-0.5 font-mono font-semibold text-white dark:bg-[#1d4ed8]">
                    {w.term} · {w.assessmentType}
                  </span>
                  <span className="inline-flex items-center gap-1 font-mono text-[#475569] dark:text-[#94a3b8]">
                    <Calendar className="h-3.5 w-3.5 text-[#1652a0] dark:text-[#60a5fa]" />
                    {w.date}
                  </span>
                  <span className="text-[#cbd5e1] dark:text-[#334155]">|</span>
                  <span className="inline-flex items-center gap-1 font-medium text-[#1e293b] dark:text-[#e2e8f0]">
                    <BookOpen className="h-3.5 w-3.5 text-[#1652a0] dark:text-[#60a5fa]" />
                    {w.discipline}
                  </span>
                </div>
                {statusBadge(w.demoStatus)}
              </div>

              <h3 className="mt-2.5 text-lg font-bold text-[#0b2e59] dark:text-[#f1f5f9]">
                {w.title}
              </h3>
              <p className="mt-1.5 text-sm leading-relaxed text-[#334155] dark:text-[#cbd5e1]">
                {w.objective}
              </p>

              <div className="mt-4 flex flex-wrap items-center justify-between gap-3 border-t border-[#f1f5f9] pt-3 dark:border-[#1e293b]">
                <div className="flex flex-wrap items-center gap-1.5">
                  {w.stack.map((tech) => (
                    <span
                      key={tech}
                      className="rounded border border-[#cbd5e1] bg-[#f8fafc] px-2 py-0.5 font-mono text-[11px] font-medium text-[#334155] dark:border-[#334155] dark:bg-[#1e293b] dark:text-[#cbd5e1]"
                    >
                      {tech}
                    </span>
                  ))}
                  {w.exercisesCount > 0 && (
                    <span className="inline-flex items-center gap-1 rounded border border-[#bfdbfe] bg-[#eff6ff] px-2 py-0.5 text-[11px] font-semibold text-[#1e40af] dark:border-[#1e3a8a] dark:bg-[#172554]/60 dark:text-[#93c5fd]">
                      <Code2 className="h-3 w-3" />
                      {w.exercisesCount} {t.exercisesCount}
                    </span>
                  )}
                  {w.testSummaryLabel && (
                    <span className="inline-flex items-center gap-1 rounded border border-[#a7f3d0] bg-[#ecfdf5] px-2 py-0.5 font-mono text-[11px] font-semibold text-[#065f46] dark:border-[#065f46] dark:bg-[#064e3b]/50 dark:text-[#6ee7b7]">
                      <FlaskConical className="h-3 w-3" />
                      {w.testSummaryLabel}
                    </span>
                  )}
                  {w.hasSqlSandbox && (
                    <span className="inline-flex items-center gap-1 rounded border border-[#bfdbfe] bg-[#eff6ff] px-2 py-0.5 font-mono text-[11px] font-semibold text-[#1e40af] dark:border-[#1e3a8a] dark:bg-[#172554]/60 dark:text-[#93c5fd]">
                      <Database className="h-3 w-3" />
                      SQL WASM
                    </span>
                  )}
                  {w.hasSecurityReport && (
                    <span className="inline-flex items-center gap-1 rounded border border-[#fca5a5] bg-[#fef2f2] px-2 py-0.5 font-mono text-[11px] font-semibold text-[#991b1b] dark:border-[#991b1b] dark:bg-[#450a0a]/60 dark:text-[#fca5a5]">
                      <ShieldAlert className="h-3 w-3" />
                      AppSec / Pentest
                    </span>
                  )}
                  {w.hasNotebook && (
                    <span className="inline-flex items-center gap-1 rounded border border-[#a7f3d0] bg-[#ecfdf5] px-2 py-0.5 font-mono text-[11px] font-semibold text-[#065f46] dark:border-[#065f46] dark:bg-[#064e3b]/50 dark:text-[#6ee7b7]">
                      <BookOpen className="h-3 w-3" />
                      Notebook
                    </span>
                  )}
                </div>

                <a
                  href={`/${locale}/works/${w.id}/`}
                  className="inline-flex items-center gap-1.5 rounded-md bg-[#1652a0] px-3.5 py-1.5 text-xs font-semibold text-white transition hover:bg-[#0b2e59] dark:bg-[#1d4ed8] dark:hover:bg-[#2563eb]"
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
