import React, { useEffect, useState } from 'react';
import {
  BookOpen,
  Check,
  Code2,
  Copy,
  Database,
  ExternalLink,
  Eye,
  FileText,
  FlaskConical,
  Info,
  Monitor,
  Network,
  Play,
  Power,
  ShieldAlert,
  Smartphone,
  Tablet,
  Terminal,
  X,
} from 'lucide-react';
import { ui, type Locale } from '../i18n/ui';
import SqlPlayground, { type SqlPreset } from './SqlPlayground';
import MermaidDiagram, { type ErDiagramItem } from './MermaidDiagram';
import CodeRunnerPanel, { type RunnerLanguage } from './CodeRunnerPanel';
import SecurityReportPanel, { type SecurityReportData } from './SecurityReportPanel';
import NotebookViewer from './NotebookViewer';

interface Localized {
  pt: string;
  en: string;
}

export interface ExerciseItem {
  id: string;
  label: Localized;
  objective: Localized;
  demoUrl?: string;
  tags: string[];
}

export interface EndpointItem {
  method: 'GET' | 'POST' | 'PUT' | 'PATCH' | 'DELETE';
  path: string;
  description: Localized;
  samplePayload?: string;
  sampleResponse: string;
  statusCode?: number;
}

export interface TestSummaryItem {
  runner: string;
  total: number;
  passed: number;
  failed?: number;
  errors?: number;
  skipped?: number;
  note?: Localized;
}

export interface ReportSectionItem {
  id: string;
  title: Localized;
  summary: Localized;
  metrics?: Array<{ label: Localized; value: string }>;
  highlights?: Localized[];
}

export interface DemoViewerProps {
  locale: Locale;
  title: string;
  objective: string;
  learned: string;
  repoName: string;
  repoUrl: string;
  date: string;
  demoStatus: 'live-browser' | 'planned-api-proxy' | 'cataloged';
  demoEntryUrl?: string;
  codeIndexUrl?: string;
  supportsMobileToggle: boolean;
  allowModals?: boolean;
  testSummary?: TestSummaryItem;
  endpoints?: EndpointItem[];
  consoleOutput?: string;
  sqlSandbox?: {
    schemaName: string;
    setupSql: string;
    relatedExerciseId?: string;
    presets: SqlPreset[];
  };
  erDiagrams?: ErDiagramItem[];
  securityReport?: SecurityReportData;
  notebookUrl?: string;
  reportSections?: ReportSectionItem[];
  codeRunner?: {
    language: RunnerLanguage;
    defaultStdin?: string;
  };
  liveDemo?: {
    url: string;
    lazy?: boolean;
    credentialsHint?: Localized;
    note?: Localized;
  };
  exercises: ExerciseItem[];
}

type TabKey =
  | 'preview'
  | 'security'
  | 'notebook'
  | 'sql'
  | 'er-diagram'
  | 'api-tests'
  | 'code'
  | 'notes';
type ViewportKey = 'desktop' | 'tablet' | 'mobile';

export default function DemoViewer(props: DemoViewerProps) {
  const t = ui[props.locale];
  const hasExercises = props.exercises.length > 0;
  const endpoints = props.endpoints || [];
  const erDiagrams = props.erDiagrams || [];
  const hasSqlSandbox = Boolean(props.sqlSandbox);
  const hasErDiagrams = erDiagrams.length > 0;
  const hasSecurityReport = Boolean(props.securityReport);
  const hasNotebook = Boolean(props.notebookUrl);
  const hasNonErDiagram = erDiagrams.some((d) => d.kind && d.kind !== 'er');
  const hasBackendArtifact = Boolean(
    props.testSummary || endpoints.length > 0 || props.consoleOutput,
  );
  const defaultTab: TabKey =
    props.demoStatus !== 'cataloged'
      ? 'preview'
      : hasSecurityReport
        ? 'security'
        : hasNotebook
          ? 'notebook'
          : hasErDiagrams
            ? 'er-diagram'
            : hasSqlSandbox
              ? 'sql'
              : hasBackendArtifact
                ? 'api-tests'
                : 'notes';

  const [selectedExId, setSelectedExId] = useState<string>(
    hasExercises ? props.exercises[0].id : 'overview',
  );
  const [tab, setTab] = useState<TabKey>(defaultTab);
  const [viewport, setViewport] = useState<ViewportKey>('desktop');
  const [codeMap, setCodeMap] = useState<Record<string, Record<string, string>> | null>(
    null,
  );
  const [activeFile, setActiveFile] = useState<string>('');
  const [copied, setCopied] = useState(false);
  const [selectedEndpointIdx, setSelectedEndpointIdx] = useState<number>(0);
  const [simulatedIdx, setSimulatedIdx] = useState<number | null>(null);
  const [liveDemoLoaded, setLiveDemoLoaded] = useState(
    Boolean(props.liveDemo && props.liveDemo.lazy === false),
  );
  const [runnerOpen, setRunnerOpen] = useState(false);

  useEffect(() => {
    if (!props.codeIndexUrl) return;
    fetch(props.codeIndexUrl)
      .then((r) => (r.ok ? r.json() : null))
      .then((data) => {
        if (data) setCodeMap(data);
      })
      .catch(() => {});
  }, [props.codeIndexUrl]);

  const activeExercise = props.exercises.find((e) => e.id === selectedExId);
  const activeDemoUrl = props.liveDemo?.url || activeExercise?.demoUrl || props.demoEntryUrl;
  const codeKey = hasExercises ? selectedExId : 'overview';
  const currentFiles = (codeMap && (codeMap[codeKey] || codeMap['overview'])) || {};
  const fileNames = Object.keys(currentFiles);

  const runnerExtMap: Record<RunnerLanguage, string> = {
    java: '.java',
    csharp: '.cs',
    python: '.py',
  };
  const canRunActiveFile = Boolean(
    props.codeRunner &&
      activeFile &&
      activeFile.toLowerCase().endsWith(runnerExtMap[props.codeRunner.language]),
  );

  useEffect(() => {
    if (fileNames.length > 0 && !fileNames.includes(activeFile)) {
      setActiveFile(fileNames[0]);
    }
  }, [codeKey, fileNames.join('|')]);

  const currentCode = activeFile ? currentFiles[activeFile] || '' : '';

  const handleCopy = async () => {
    if (!currentCode) return;
    try {
      await navigator.clipboard.writeText(currentCode);
      setCopied(true);
      setTimeout(() => setCopied(false), 1500);
    } catch {}
  };

  const handleSelectExercise = (exId: string) => {
    setSelectedExId(exId);
    if (tab === 'sql' && props.sqlSandbox?.relatedExerciseId !== exId) {
      setTab('code');
    }
  };

  const frameStyle: React.CSSProperties =
    viewport === 'mobile'
      ? { width: '375px', height: '667px' }
      : viewport === 'tablet'
        ? { width: '768px', height: '640px' }
        : { width: '100%', height: '620px' };

  const tabClass = (key: TabKey) =>
    `inline-flex items-center gap-1.5 rounded-md border px-3 py-1.5 text-xs font-semibold transition ${
      tab === key
        ? 'border-[#1652a0] bg-[#1652a0] text-white'
        : 'border-transparent text-[#475569] hover:bg-white hover:text-[#0b2e59] dark:text-[#94a3b8] dark:hover:bg-[#1e293b] dark:hover:text-[#f1f5f9]'
    }`;

  return (
    <div className="space-y-4">
      {hasExercises && (
        <div className="rounded-lg border border-[#d5dce6] bg-white p-4 dark:border-[#1e293b] dark:bg-[#0f172a]">
          <div className="mb-2 text-xs font-bold uppercase tracking-wider text-[#0b2e59] dark:text-[#e2e8f0]">
            {t.selectExercise} ({props.exercises.length})
          </div>
          <div className="flex flex-wrap gap-1.5">
            {props.exercises.map((ex) => {
              const active = ex.id === selectedExId;
              return (
                <button
                  key={ex.id}
                  type="button"
                  onClick={() => handleSelectExercise(ex.id)}
                  className={`rounded-md border px-2.5 py-1.5 text-xs font-semibold transition ${
                    active
                      ? 'border-[#0b2e59] bg-[#0b2e59] text-white dark:border-[#2563eb] dark:bg-[#2563eb]'
                      : 'border-[#cbd5e1] bg-[#f8fafc] text-[#334155] hover:border-[#1652a0] hover:bg-white dark:border-[#334155] dark:bg-[#1e293b] dark:text-[#cbd5e1] dark:hover:border-[#60a5fa] dark:hover:bg-[#334155]'
                  }`}
                >
                  {ex.label[props.locale]}
                </button>
              );
            })}
          </div>
          {activeExercise && (
            <div className="mt-3 flex flex-wrap items-center justify-between gap-2 border-t border-[#e2e8f0] pt-3 dark:border-[#1e293b]">
              <p className="text-sm text-[#334155] dark:text-[#cbd5e1]">
                {activeExercise.objective[props.locale]}
              </p>
              {props.sqlSandbox?.relatedExerciseId &&
                activeExercise.id === props.sqlSandbox.relatedExerciseId &&
                tab !== 'sql' && (
                  <button
                    type="button"
                    onClick={() => setTab('sql')}
                    className="inline-flex shrink-0 items-center gap-1.5 rounded-md border border-[#1652a0] bg-[#eff6ff] px-3 py-1.5 text-xs font-semibold text-[#1652a0] transition hover:bg-[#1652a0] hover:text-white dark:border-[#60a5fa] dark:bg-[#172554] dark:text-[#93c5fd] dark:hover:bg-[#1d4ed8] dark:hover:text-white"
                  >
                    <Database className="h-3.5 w-3.5" />
                    {t.openSqlForExercise}
                  </button>
                )}
            </div>
          )}
        </div>
      )}

      <div className="overflow-hidden rounded-lg border border-[#d5dce6] bg-white dark:border-[#1e293b] dark:bg-[#0f172a]">
        <div className="flex flex-wrap items-center justify-between gap-3 border-b border-[#d5dce6] bg-[#f8fafc] px-4 py-2.5 dark:border-[#1e293b] dark:bg-[#1e293b]/70">
          <div className="flex flex-wrap items-center gap-1.5">
            {(props.demoStatus !== 'cataloged' ||
              (!hasBackendArtifact &&
                !hasSqlSandbox &&
                !hasErDiagrams &&
                !hasSecurityReport &&
                !hasNotebook)) && (
              <button
                type="button"
                onClick={() => setTab('preview')}
                className={tabClass('preview')}
              >
                <Eye className="h-3.5 w-3.5" />
                {t.tabPreview}
              </button>
            )}
            {hasSecurityReport && (
              <button
                type="button"
                onClick={() => setTab('security')}
                className={tabClass('security')}
              >
                <ShieldAlert className="h-3.5 w-3.5" />
                {t.tabSecurity}
              </button>
            )}
            {hasNotebook && (
              <button
                type="button"
                onClick={() => setTab('notebook')}
                className={tabClass('notebook')}
              >
                <BookOpen className="h-3.5 w-3.5" />
                {t.tabNotebook}
              </button>
            )}
            {hasErDiagrams && (
              <button
                type="button"
                onClick={() => setTab('er-diagram')}
                className={tabClass('er-diagram')}
              >
                <Network className="h-3.5 w-3.5" />
                {hasNonErDiagram ? t.tabDiagrams : t.tabErDiagram}
              </button>
            )}
            {hasSqlSandbox && (
              <button
                type="button"
                onClick={() => setTab('sql')}
                className={tabClass('sql')}
              >
                <Database className="h-3.5 w-3.5" />
                {t.tabSqlSandbox}
              </button>
            )}
            {hasBackendArtifact && (
              <button
                type="button"
                onClick={() => setTab('api-tests')}
                className={tabClass('api-tests')}
              >
                <FlaskConical className="h-3.5 w-3.5" />
                {t.tabApiTests}
              </button>
            )}
            {props.codeIndexUrl && (
              <button
                type="button"
                onClick={() => setTab('code')}
                className={tabClass('code')}
              >
                <Code2 className="h-3.5 w-3.5" />
                {t.tabCode}
              </button>
            )}
            <button
              type="button"
              onClick={() => setTab('notes')}
              className={tabClass('notes')}
            >
              <FileText className="h-3.5 w-3.5" />
              {t.tabNotes}
            </button>
          </div>

          <div className="flex items-center gap-2">
            {tab === 'preview' &&
              props.supportsMobileToggle &&
              activeDemoUrl &&
              props.demoStatus !== 'cataloged' && (
                <div className="flex items-center rounded-md border border-[#cbd5e1] bg-white p-0.5 dark:border-[#334155] dark:bg-[#0f172a]">
                  {(
                    [
                      ['desktop', Monitor, t.viewportDesktop],
                      ['tablet', Tablet, t.viewportTablet],
                      ['mobile', Smartphone, t.viewportMobile],
                    ] as const
                  ).map(([key, Icon, label]) => (
                    <button
                      key={key}
                      type="button"
                      title={label}
                      onClick={() => setViewport(key)}
                      className={`inline-flex items-center gap-1 rounded px-2 py-1 text-xs font-medium transition ${
                        viewport === key
                          ? 'bg-[#eff6ff] text-[#1652a0] dark:bg-[#1e3a8a]/60 dark:text-[#93c5fd]'
                          : 'text-[#475569] hover:text-[#0b2e59] dark:text-[#94a3b8] dark:hover:text-[#f1f5f9]'
                      }`}
                    >
                      <Icon className="h-3.5 w-3.5" />
                      <span className="hidden sm:inline">{label}</span>
                    </button>
                  ))}
                </div>
              )}

            {activeDemoUrl && props.demoStatus !== 'cataloged' && (
              <a
                href={activeDemoUrl}
                target="_blank"
                rel="noreferrer"
                className="inline-flex items-center gap-1 rounded-md border border-[#cbd5e1] bg-white px-2.5 py-1.5 text-xs font-semibold text-[#0b2e59] hover:border-[#1652a0] dark:border-[#334155] dark:bg-[#0f172a] dark:text-[#e2e8f0] dark:hover:border-[#60a5fa]"
              >
                <ExternalLink className="h-3.5 w-3.5" />
                {t.openNewTab}
              </a>
            )}
          </div>
        </div>

        {tab === 'preview' && (
          <div className="space-y-3 bg-[#eef2f7] p-4 dark:bg-[#020617]">
            {props.allowModals && props.demoStatus !== 'cataloged' && activeDemoUrl && (
              <div className="flex items-center gap-2 rounded-md border border-[#fcd34d] bg-[#fffbeb] px-3 py-2 text-xs text-[#92400e] dark:border-[#92400e] dark:bg-[#451a03]/50 dark:text-[#fcd34d]">
                <Info className="h-3.5 w-3.5 shrink-0" />
                <span>{t.jsModalsNotice}</span>
              </div>
            )}
            {props.liveDemo && !liveDemoLoaded ? (
              <div className="flex justify-center py-8">
                <div className="w-full max-w-xl rounded-lg border border-[#d5dce6] bg-white p-6 text-center shadow-sm dark:border-[#334155] dark:bg-[#0f172a]">
                  <div className="mx-auto mb-3 flex h-12 w-12 items-center justify-center rounded-full bg-[#eff6ff] text-[#1652a0] dark:bg-[#1e3a8a]/50 dark:text-[#93c5fd]">
                    <Power className="h-6 w-6" />
                  </div>
                  <h3 className="text-base font-bold text-[#0b2e59] dark:text-[#f1f5f9]">
                    {t.lazyDemoTitle}
                  </h3>
                  {props.liveDemo.note && (
                    <p className="mt-2 text-xs leading-relaxed text-[#475569] dark:text-[#cbd5e1]">
                      {props.liveDemo.note[props.locale]}
                    </p>
                  )}
                  {props.liveDemo.credentialsHint && (
                    <div className="mx-auto mt-3 inline-flex items-center gap-2 rounded-md border border-[#bfdbfe] bg-[#eff6ff] px-3 py-1.5 font-mono text-xs font-medium text-[#1e40af] dark:border-[#1e3a8a] dark:bg-[#172554]/60 dark:text-[#93c5fd]">
                      <span>{t.lazyDemoCredentialsLabel}:</span>
                      <strong>{props.liveDemo.credentialsHint[props.locale]}</strong>
                    </div>
                  )}
                  <div className="mt-5 flex flex-wrap items-center justify-center gap-2.5">
                    <button
                      type="button"
                      onClick={() => setLiveDemoLoaded(true)}
                      className="inline-flex items-center gap-1.5 rounded-md bg-[#059669] px-4 py-2 text-xs font-semibold text-white transition hover:bg-[#047857]"
                    >
                      <Play className="h-3.5 w-3.5" />
                      {t.lazyDemoLaunchBtn}
                    </button>
                    <a
                      href={props.liveDemo.url}
                      target="_blank"
                      rel="noreferrer"
                      className="inline-flex items-center gap-1.5 rounded-md border border-[#cbd5e1] bg-white px-4 py-2 text-xs font-semibold text-[#0b2e59] hover:border-[#1652a0] dark:border-[#334155] dark:bg-[#1e293b] dark:text-[#e2e8f0] dark:hover:border-[#60a5fa]"
                    >
                      <ExternalLink className="h-3.5 w-3.5" />
                      {t.openNewTab}
                    </a>
                  </div>
                </div>
              </div>
            ) : (
              <div className="space-y-2">
                {props.liveDemo && (
                  <div className="flex flex-wrap items-center justify-between gap-2 rounded-md border border-[#a7f3d0] bg-[#ecfdf5] px-3 py-1.5 text-xs text-[#065f46] dark:border-[#065f46] dark:bg-[#064e3b]/40 dark:text-[#6ee7b7]">
                    <span className="font-mono">
                      {props.liveDemo.credentialsHint
                        ? props.liveDemo.credentialsHint[props.locale]
                        : props.liveDemo.url}
                    </span>
                    <button
                      type="button"
                      onClick={() => setLiveDemoLoaded(false)}
                      className="inline-flex items-center gap-1 rounded border border-[#6ee7b7] bg-white px-2 py-0.5 text-[11px] font-semibold text-[#065f46] hover:bg-[#d1fae5] dark:border-[#047857] dark:bg-[#0f172a] dark:text-[#6ee7b7]"
                    >
                      <X className="h-3 w-3" />
                      {t.lazyDemoUnloadBtn}
                    </button>
                  </div>
                )}
                <div className="flex justify-center">
                  {props.demoStatus !== 'cataloged' && activeDemoUrl ? (
                    <iframe
                      key={activeDemoUrl}
                      src={activeDemoUrl}
                      title={props.title}
                      style={frameStyle}
                      className="max-w-full rounded-md border border-[#cbd5e1] bg-white transition-all duration-200 dark:border-[#334155]"
                      sandbox={
                        props.liveDemo
                          ? 'allow-scripts allow-forms allow-same-origin allow-popups'
                          : props.allowModals
                            ? 'allow-scripts allow-forms allow-same-origin allow-modals'
                            : 'allow-scripts allow-forms allow-same-origin'
                      }
                    />
                  ) : (
                    <div className="max-w-lg py-16 text-center text-sm text-[#475569] dark:text-[#94a3b8]">
                      {t.noLiveDemoYet}
                    </div>
                  )}
                </div>
              </div>
            )}
          </div>
        )}

        {tab === 'security' && props.securityReport && (
          <SecurityReportPanel locale={props.locale} report={props.securityReport} />
        )}

        {tab === 'notebook' && props.notebookUrl && (
          <NotebookViewer locale={props.locale} notebookUrl={props.notebookUrl} />
        )}

        {tab === 'er-diagram' && hasErDiagrams && (
          <MermaidDiagram
            locale={props.locale}
            diagrams={erDiagrams}
            heading={hasNonErDiagram ? t.diagramSelectLabel : undefined}
          />
        )}

        {tab === 'sql' && props.sqlSandbox && (
          <SqlPlayground
            locale={props.locale}
            schemaName={props.sqlSandbox.schemaName}
            setupSql={props.sqlSandbox.setupSql}
            relatedExerciseId={props.sqlSandbox.relatedExerciseId}
            presets={props.sqlSandbox.presets}
          />
        )}

        {tab === 'api-tests' && hasBackendArtifact && (
          <div className="space-y-6 bg-white p-6 dark:bg-[#0f172a]">
            {props.testSummary && (
              <div className="rounded-lg border border-[#d5dce6] bg-[#f8fafc] p-4 dark:border-[#334155] dark:bg-[#1e293b]/50">
                <div className="flex flex-wrap items-center justify-between gap-2 border-b border-[#e2e8f0] pb-2.5 dark:border-[#334155]">
                  <h3 className="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-[#0b2e59] dark:text-[#f1f5f9]">
                    <FlaskConical className="h-4 w-4 text-[#1652a0] dark:text-[#60a5fa]" />
                    {t.testSuiteTitle}
                  </h3>
                  <span className="font-mono text-xs font-semibold text-[#1652a0] dark:text-[#60a5fa]">
                    {t.testsRunnerLabel}: {props.testSummary.runner}
                  </span>
                </div>
                <div className="mt-3 grid grid-cols-2 gap-3 sm:grid-cols-4">
                  <div className="rounded border border-[#d5dce6] bg-white px-3 py-2 dark:border-[#334155] dark:bg-[#0f172a]">
                    <div className="text-[11px] font-medium text-[#64748b] dark:text-[#94a3b8]">
                      {t.testsTotalLabel}
                    </div>
                    <div className="font-mono text-lg font-bold text-[#0b2e59] dark:text-[#f1f5f9]">
                      {props.testSummary.total}
                    </div>
                  </div>
                  <div className="rounded border border-[#a7f3d0] bg-[#ecfdf5] px-3 py-2 dark:border-[#065f46] dark:bg-[#064e3b]/40">
                    <div className="text-[11px] font-medium text-[#065f46] dark:text-[#6ee7b7]">
                      {t.testsPassedLabel}
                    </div>
                    <div className="font-mono text-lg font-bold text-[#065f46] dark:text-[#6ee7b7]">
                      {props.testSummary.passed}
                    </div>
                  </div>
                  <div className="rounded border border-[#cbd5e1] bg-white px-3 py-2 dark:border-[#334155] dark:bg-[#0f172a]">
                    <div className="text-[11px] font-medium text-[#64748b] dark:text-[#94a3b8]">
                      {t.testsFailedLabel}
                    </div>
                    <div className="font-mono text-lg font-bold text-[#334155] dark:text-[#e2e8f0]">
                      {props.testSummary.failed ?? 0}
                    </div>
                  </div>
                  <div className="rounded border border-[#cbd5e1] bg-white px-3 py-2 dark:border-[#334155] dark:bg-[#0f172a]">
                    <div className="text-[11px] font-medium text-[#64748b] dark:text-[#94a3b8]">
                      {t.testsErrorsLabel}
                    </div>
                    <div className="font-mono text-lg font-bold text-[#334155] dark:text-[#e2e8f0]">
                      {props.testSummary.errors ?? 0}
                    </div>
                  </div>
                </div>
                {props.testSummary.note && (
                  <p className="mt-3 text-xs leading-relaxed text-[#475569] dark:text-[#cbd5e1]">
                    {props.testSummary.note[props.locale]}
                  </p>
                )}
              </div>
            )}

            {endpoints.length > 0 && (
              <div className="rounded-lg border border-[#d5dce6] bg-white p-4 dark:border-[#334155] dark:bg-[#1e293b]/40">
                <div className="flex flex-wrap items-center justify-between gap-2 border-b border-[#e2e8f0] pb-2.5 dark:border-[#334155]">
                  <h3 className="text-xs font-bold uppercase tracking-wider text-[#0b2e59] dark:text-[#f1f5f9]">
                    {t.endpointsTitle}
                  </h3>
                  <span className="rounded border border-[#bfdbfe] bg-[#eff6ff] px-2 py-0.5 text-[11px] font-medium text-[#1e40af] dark:border-[#1e3a8a] dark:bg-[#172554]/60 dark:text-[#93c5fd]">
                    {t.simulatedOfflineBadge}
                  </span>
                </div>

                <div className="mt-3 flex flex-wrap gap-1.5">
                  {endpoints.map((ep, idx) => (
                    <button
                      key={`${ep.method}-${ep.path}`}
                      type="button"
                      onClick={() => {
                        setSelectedEndpointIdx(idx);
                        setSimulatedIdx(null);
                      }}
                      className={`inline-flex items-center gap-1.5 rounded-md border px-2.5 py-1.5 font-mono text-xs font-semibold transition ${
                        selectedEndpointIdx === idx
                          ? 'border-[#0b2e59] bg-[#0b2e59] text-white dark:border-[#2563eb] dark:bg-[#2563eb]'
                          : 'border-[#cbd5e1] bg-[#f8fafc] text-[#334155] hover:border-[#1652a0] dark:border-[#334155] dark:bg-[#0f172a] dark:text-[#cbd5e1] dark:hover:border-[#60a5fa]'
                      }`}
                    >
                      <span className="rounded bg-[#1652a0] px-1.5 py-0.5 text-[10px] font-bold text-white">
                        {ep.method}
                      </span>
                      <span>{ep.path}</span>
                    </button>
                  ))}
                </div>

                {endpoints[selectedEndpointIdx] && (
                  <div className="mt-4 space-y-3 rounded-md border border-[#e2e8f0] bg-[#f8fafc] p-4 dark:border-[#334155] dark:bg-[#0f172a]">
                    <div className="flex flex-wrap items-center justify-between gap-2">
                      <p className="text-xs leading-relaxed text-[#334155] dark:text-[#cbd5e1]">
                        {endpoints[selectedEndpointIdx].description[props.locale]}
                      </p>
                      <button
                        type="button"
                        onClick={() => setSimulatedIdx(selectedEndpointIdx)}
                        className="inline-flex items-center gap-1.5 rounded-md bg-[#1652a0] px-3 py-1.5 text-xs font-semibold text-white transition hover:bg-[#0b2e59] dark:bg-[#1d4ed8] dark:hover:bg-[#2563eb]"
                      >
                        <Play className="h-3.5 w-3.5" />
                        {t.simulateRequest}
                      </button>
                    </div>

                    {endpoints[selectedEndpointIdx].samplePayload && (
                      <div>
                        <div className="mb-1 text-[11px] font-bold uppercase tracking-wider text-[#475569] dark:text-[#94a3b8]">
                          {t.requestPayloadLabel}
                        </div>
                        <pre className="overflow-auto rounded bg-[#0f172a] p-3 font-mono text-xs text-[#e2e8f0] dark:bg-[#020617]">
                          <code>{endpoints[selectedEndpointIdx].samplePayload}</code>
                        </pre>
                      </div>
                    )}

                    {simulatedIdx === selectedEndpointIdx && (
                      <div>
                        <div className="mb-1 flex items-center gap-2 text-[11px] font-bold uppercase tracking-wider text-[#065f46] dark:text-[#6ee7b7]">
                          <span>{t.responseBodyLabel}</span>
                          <span className="rounded bg-[#ecfdf5] px-1.5 py-0.5 font-mono text-[#065f46] dark:bg-[#064e3b] dark:text-[#6ee7b7]">
                            HTTP {endpoints[selectedEndpointIdx].statusCode ?? 200}
                          </span>
                        </div>
                        <pre className="overflow-auto rounded bg-[#0f172a] p-3 font-mono text-xs text-[#a7f3d0] dark:bg-[#020617]">
                          <code>{endpoints[selectedEndpointIdx].sampleResponse}</code>
                        </pre>
                      </div>
                    )}
                  </div>
                )}
              </div>
            )}

            {props.consoleOutput && (
              <div className="rounded-lg border border-[#d5dce6] bg-white p-4 dark:border-[#334155] dark:bg-[#1e293b]/40">
                <h3 className="mb-2 flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-[#0b2e59] dark:text-[#f1f5f9]">
                  <Terminal className="h-4 w-4 text-[#1652a0] dark:text-[#60a5fa]" />
                  {t.consoleOutputTitle}
                </h3>
                <pre className="max-h-[360px] overflow-auto rounded bg-[#0f172a] p-4 font-mono text-xs leading-relaxed text-[#e2e8f0] dark:bg-[#020617]">
                  <code>{props.consoleOutput}</code>
                </pre>
              </div>
            )}
          </div>
        )}

        {tab === 'code' && (
          <div className="bg-white dark:bg-[#0f172a]">
            {fileNames.length > 0 ? (
              <>
                <div className="flex flex-wrap items-center justify-between gap-2 border-b border-[#e2e8f0] bg-[#f8fafc] px-4 py-2 dark:border-[#1e293b] dark:bg-[#1e293b]/60">
                  <div className="flex flex-wrap gap-1.5">
                    {fileNames.map((fn) => (
                      <button
                        key={fn}
                        type="button"
                        onClick={() => setActiveFile(fn)}
                        className={`rounded border px-2.5 py-1 font-mono text-xs font-medium ${
                          activeFile === fn
                            ? 'border-[#0b2e59] bg-[#0b2e59] text-white dark:border-[#2563eb] dark:bg-[#2563eb]'
                            : 'border-[#cbd5e1] bg-white text-[#334155] hover:border-[#1652a0] dark:border-[#334155] dark:bg-[#0f172a] dark:text-[#cbd5e1] dark:hover:border-[#60a5fa]'
                        }`}
                      >
                        {fn}
                      </button>
                    ))}
                  </div>
                  <div className="flex flex-wrap items-center gap-1.5">
                    {canRunActiveFile && props.codeRunner && (
                      <button
                        type="button"
                        onClick={() => setRunnerOpen((v) => !v)}
                        className={`inline-flex items-center gap-1 rounded px-2.5 py-1 text-xs font-semibold transition ${
                          runnerOpen
                            ? 'bg-[#0b2e59] text-white dark:bg-[#1e293b] dark:text-[#f1f5f9]'
                            : 'bg-[#059669] text-white hover:bg-[#047857]'
                        }`}
                      >
                        <Play className="h-3.5 w-3.5" />
                        {runnerOpen ? t.runnerClosePanel : t.runnerOpenPanel}
                      </button>
                    )}
                    <button
                      type="button"
                      onClick={handleCopy}
                      className="inline-flex items-center gap-1 rounded border border-[#cbd5e1] bg-white px-2.5 py-1 text-xs font-semibold text-[#0b2e59] hover:border-[#1652a0] dark:border-[#334155] dark:bg-[#0f172a] dark:text-[#e2e8f0] dark:hover:border-[#60a5fa]"
                    >
                      {copied ? (
                        <Check className="h-3.5 w-3.5 text-[#059669] dark:text-[#34d399]" />
                      ) : (
                        <Copy className="h-3.5 w-3.5" />
                      )}
                      {copied ? t.copied : t.copyCode}
                    </button>
                  </div>
                </div>
                <pre className="max-h-[540px] overflow-auto bg-[#0f172a] p-4 font-mono text-xs leading-relaxed text-[#e2e8f0] dark:bg-[#020617]">
                  <code>{currentCode}</code>
                </pre>
                {runnerOpen && canRunActiveFile && props.codeRunner && (
                  <CodeRunnerPanel
                    locale={props.locale}
                    language={props.codeRunner.language}
                    filename={activeFile}
                    initialCode={currentCode}
                    defaultStdin={props.codeRunner.defaultStdin}
                  />
                )}
              </>
            ) : (
              <div className="p-8 text-center text-sm text-[#64748b] dark:text-[#94a3b8]">...</div>
            )}
          </div>
        )}

        {tab === 'notes' && (
          <div className="space-y-5 bg-white p-6 dark:bg-[#0f172a]">
            <div>
              <h3 className="text-xs font-bold uppercase tracking-wider text-[#1652a0] dark:text-[#60a5fa]">
                {t.technicalObjective}
              </h3>
              <p className="mt-1.5 text-sm leading-relaxed text-[#0f172a] dark:text-[#f1f5f9]">
                {props.objective}
              </p>
            </div>
            <div>
              <h3 className="text-xs font-bold uppercase tracking-wider text-[#0b2e59] dark:text-[#e2e8f0]">
                {t.whatLearned}
              </h3>
              <p className="mt-1.5 text-sm leading-relaxed text-[#334155] dark:text-[#cbd5e1]">
                {props.learned}
              </p>
            </div>
            {props.reportSections && props.reportSections.length > 0 && (
              <div className="space-y-3 border-t border-[#e2e8f0] pt-4 dark:border-[#1e293b]">
                <h3 className="text-xs font-bold uppercase tracking-wider text-[#0b2e59] dark:text-[#e2e8f0]">
                  {t.reportSectionsTitle}
                </h3>
                <div className="grid gap-3 md:grid-cols-2">
                  {props.reportSections.map((sec) => (
                    <div
                      key={sec.id}
                      className="rounded-lg border border-[#d5dce6] bg-[#f8fafc] p-4 dark:border-[#334155] dark:bg-[#1e293b]/50"
                    >
                      <h4 className="text-sm font-bold text-[#0b2e59] dark:text-[#f1f5f9]">
                        {sec.title[props.locale]}
                      </h4>
                      <p className="mt-1 text-xs leading-relaxed text-[#334155] dark:text-[#cbd5e1]">
                        {sec.summary[props.locale]}
                      </p>
                      {sec.metrics && sec.metrics.length > 0 && (
                        <div className="mt-3 flex flex-wrap gap-2">
                          {sec.metrics.map((m, mIdx) => (
                            <div
                              key={mIdx}
                              className="rounded border border-[#cbd5e1] bg-white px-2.5 py-1 dark:border-[#334155] dark:bg-[#0f172a]"
                            >
                              <div className="text-[10px] font-medium uppercase tracking-wider text-[#64748b] dark:text-[#94a3b8]">
                                {m.label[props.locale]}
                              </div>
                              <div className="font-mono text-xs font-bold text-[#1652a0] dark:text-[#60a5fa]">
                                {m.value}
                              </div>
                            </div>
                          ))}
                        </div>
                      )}
                      {sec.highlights && sec.highlights.length > 0 && (
                        <ul className="mt-3 list-disc space-y-1 pl-4 text-xs text-[#334155] dark:text-[#cbd5e1]">
                          {sec.highlights.map((h, hIdx) => (
                            <li key={hIdx}>{h[props.locale]}</li>
                          ))}
                        </ul>
                      )}
                    </div>
                  ))}
                </div>
              </div>
            )}
            <div className="flex flex-wrap gap-6 border-t border-[#e2e8f0] pt-4 text-xs text-[#475569] dark:border-[#1e293b] dark:text-[#94a3b8]">
              <span>
                {t.dateLabel}:{' '}
                <strong className="font-mono text-[#0b2e59] dark:text-[#f1f5f9]">{props.date}</strong>
              </span>
              <span>
                {t.sourceRepo}:{' '}
                <a
                  href={props.repoUrl}
                  target="_blank"
                  rel="noreferrer"
                  className="font-mono font-semibold text-[#1652a0] underline hover:text-[#0b2e59] dark:text-[#60a5fa] dark:hover:text-[#93c5fd]"
                >
                  {props.repoName}
                </a>
              </span>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
