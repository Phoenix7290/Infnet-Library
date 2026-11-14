import React, { useEffect, useState } from 'react';
import {
  Check,
  Code2,
  Copy,
  Database,
  ExternalLink,
  Eye,
  FileText,
  FlaskConical,
  Monitor,
  Play,
  Smartphone,
  Tablet,
  Terminal,
} from 'lucide-react';
import { ui, type Locale } from '../i18n/ui';
import SqlPlayground, { type SqlPreset } from './SqlPlayground';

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
  testSummary?: TestSummaryItem;
  endpoints?: EndpointItem[];
  consoleOutput?: string;
  sqlSandbox?: {
    schemaName: string;
    setupSql: string;
    presets: SqlPreset[];
  };
  exercises: ExerciseItem[];
}

type TabKey = 'preview' | 'sql' | 'api-tests' | 'code' | 'notes';
type ViewportKey = 'desktop' | 'tablet' | 'mobile';

export default function DemoViewer(props: DemoViewerProps) {
  const t = ui[props.locale];
  const hasExercises = props.exercises.length > 0;
  const endpoints = props.endpoints || [];
  const hasSqlSandbox = Boolean(props.sqlSandbox);
  const hasBackendArtifact = Boolean(
    props.testSummary || endpoints.length > 0 || props.consoleOutput,
  );
  const defaultTab: TabKey =
    props.demoStatus !== 'cataloged'
      ? 'preview'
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
  const activeDemoUrl = activeExercise?.demoUrl || props.demoEntryUrl;
  const codeKey = hasExercises ? selectedExId : 'overview';
  const currentFiles = (codeMap && (codeMap[codeKey] || codeMap['overview'])) || {};
  const fileNames = Object.keys(currentFiles);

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

  const frameStyle: React.CSSProperties =
    viewport === 'mobile'
      ? { width: '375px', height: '667px' }
      : viewport === 'tablet'
        ? { width: '768px', height: '640px' }
        : { width: '100%', height: '620px' };

  return (
    <div className="space-y-4">
      {hasExercises && (
        <div className="rounded-lg border border-[#d5dce6] bg-white p-4">
          <div className="mb-2 text-xs font-bold uppercase tracking-wider text-[#0b2e59]">
            {t.selectExercise} ({props.exercises.length})
          </div>
          <div className="flex flex-wrap gap-1.5">
            {props.exercises.map((ex) => {
              const active = ex.id === selectedExId;
              return (
                <button
                  key={ex.id}
                  type="button"
                  onClick={() => setSelectedExId(ex.id)}
                  className={`rounded-md border px-2.5 py-1.5 text-xs font-semibold transition ${
                    active
                      ? 'border-[#0b2e59] bg-[#0b2e59] text-white'
                      : 'border-[#cbd5e1] bg-[#f8fafc] text-[#334155] hover:border-[#1652a0] hover:bg-white'
                  }`}
                >
                  {ex.label[props.locale]}
                </button>
              );
            })}
          </div>
          {activeExercise && (
            <p className="mt-3 border-t border-[#e2e8f0] pt-3 text-sm text-[#334155]">
              {activeExercise.objective[props.locale]}
            </p>
          )}
        </div>
      )}

      <div className="overflow-hidden rounded-lg border border-[#d5dce6] bg-white">
        <div className="flex flex-wrap items-center justify-between gap-3 border-b border-[#d5dce6] bg-[#f8fafc] px-4 py-2.5">
          <div className="flex flex-wrap items-center gap-1.5">
            {(props.demoStatus !== 'cataloged' || (!hasBackendArtifact && !hasSqlSandbox)) && (
              <button
                type="button"
                onClick={() => setTab('preview')}
                className={`inline-flex items-center gap-1.5 rounded-md border px-3 py-1.5 text-xs font-semibold transition ${
                  tab === 'preview'
                    ? 'border-[#1652a0] bg-[#1652a0] text-white'
                    : 'border-transparent text-[#475569] hover:bg-white hover:text-[#0b2e59]'
                }`}
              >
                <Eye className="h-3.5 w-3.5" />
                {t.tabPreview}
              </button>
            )}
            {hasSqlSandbox && (
              <button
                type="button"
                onClick={() => setTab('sql')}
                className={`inline-flex items-center gap-1.5 rounded-md border px-3 py-1.5 text-xs font-semibold transition ${
                  tab === 'sql'
                    ? 'border-[#1652a0] bg-[#1652a0] text-white'
                    : 'border-transparent text-[#475569] hover:bg-white hover:text-[#0b2e59]'
                }`}
              >
                <Database className="h-3.5 w-3.5" />
                {t.tabSqlSandbox}
              </button>
            )}
            {hasBackendArtifact && (
              <button
                type="button"
                onClick={() => setTab('api-tests')}
                className={`inline-flex items-center gap-1.5 rounded-md border px-3 py-1.5 text-xs font-semibold transition ${
                  tab === 'api-tests'
                    ? 'border-[#1652a0] bg-[#1652a0] text-white'
                    : 'border-transparent text-[#475569] hover:bg-white hover:text-[#0b2e59]'
                }`}
              >
                <FlaskConical className="h-3.5 w-3.5" />
                {t.tabApiTests}
              </button>
            )}
            {props.codeIndexUrl && (
              <button
                type="button"
                onClick={() => setTab('code')}
                className={`inline-flex items-center gap-1.5 rounded-md border px-3 py-1.5 text-xs font-semibold transition ${
                  tab === 'code'
                    ? 'border-[#1652a0] bg-[#1652a0] text-white'
                    : 'border-transparent text-[#475569] hover:bg-white hover:text-[#0b2e59]'
                }`}
              >
                <Code2 className="h-3.5 w-3.5" />
                {t.tabCode}
              </button>
            )}
            <button
              type="button"
              onClick={() => setTab('notes')}
              className={`inline-flex items-center gap-1.5 rounded-md border px-3 py-1.5 text-xs font-semibold transition ${
                tab === 'notes'
                  ? 'border-[#1652a0] bg-[#1652a0] text-white'
                  : 'border-transparent text-[#475569] hover:bg-white hover:text-[#0b2e59]'
              }`}
            >
              <FileText className="h-3.5 w-3.5" />
              {t.tabNotes}
            </button>
          </div>

          <div className="flex items-center gap-2">
            {tab === 'preview' && props.supportsMobileToggle && activeDemoUrl && props.demoStatus !== 'cataloged' && (
              <div className="flex items-center rounded-md border border-[#cbd5e1] bg-white p-0.5">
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
                        ? 'bg-[#eff6ff] text-[#1652a0]'
                        : 'text-[#475569] hover:text-[#0b2e59]'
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
                className="inline-flex items-center gap-1 rounded-md border border-[#cbd5e1] bg-white px-2.5 py-1.5 text-xs font-semibold text-[#0b2e59] hover:border-[#1652a0]"
              >
                <ExternalLink className="h-3.5 w-3.5" />
                {t.openNewTab}
              </a>
            )}
          </div>
        </div>

        {tab === 'preview' && (
          <div className="flex justify-center bg-[#eef2f7] p-4">
            {props.demoStatus !== 'cataloged' && activeDemoUrl ? (
              <iframe
                key={activeDemoUrl}
                src={activeDemoUrl}
                title={props.title}
                style={frameStyle}
                className="max-w-full rounded-md border border-[#cbd5e1] bg-white transition-all duration-200"
                sandbox="allow-scripts allow-forms allow-same-origin"
              />
            ) : (
              <div className="max-w-lg py-16 text-center text-sm text-[#475569]">
                {t.noLiveDemoYet}
              </div>
            )}
          </div>
        )}

        {tab === 'sql' && props.sqlSandbox && (
          <SqlPlayground
            locale={props.locale}
            schemaName={props.sqlSandbox.schemaName}
            setupSql={props.sqlSandbox.setupSql}
            presets={props.sqlSandbox.presets}
          />
        )}

        {tab === 'api-tests' && hasBackendArtifact && (
          <div className="space-y-6 bg-white p-6">
            {props.testSummary && (
              <div className="rounded-lg border border-[#d5dce6] bg-[#f8fafc] p-4">
                <div className="flex flex-wrap items-center justify-between gap-2 border-b border-[#e2e8f0] pb-2.5">
                  <h3 className="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-[#0b2e59]">
                    <FlaskConical className="h-4 w-4 text-[#1652a0]" />
                    {t.testSuiteTitle}
                  </h3>
                  <span className="font-mono text-xs font-semibold text-[#1652a0]">
                    {t.testsRunnerLabel}: {props.testSummary.runner}
                  </span>
                </div>
                <div className="mt-3 grid grid-cols-2 gap-3 sm:grid-cols-4">
                  <div className="rounded border border-[#d5dce6] bg-white px-3 py-2">
                    <div className="text-[11px] font-medium text-[#64748b]">{t.testsTotalLabel}</div>
                    <div className="font-mono text-lg font-bold text-[#0b2e59]">
                      {props.testSummary.total}
                    </div>
                  </div>
                  <div className="rounded border border-[#a7f3d0] bg-[#ecfdf5] px-3 py-2">
                    <div className="text-[11px] font-medium text-[#065f46]">{t.testsPassedLabel}</div>
                    <div className="font-mono text-lg font-bold text-[#065f46]">
                      {props.testSummary.passed}
                    </div>
                  </div>
                  <div className="rounded border border-[#cbd5e1] bg-white px-3 py-2">
                    <div className="text-[11px] font-medium text-[#64748b]">{t.testsFailedLabel}</div>
                    <div className="font-mono text-lg font-bold text-[#334155]">
                      {props.testSummary.failed ?? 0}
                    </div>
                  </div>
                  <div className="rounded border border-[#cbd5e1] bg-white px-3 py-2">
                    <div className="text-[11px] font-medium text-[#64748b]">{t.testsErrorsLabel}</div>
                    <div className="font-mono text-lg font-bold text-[#334155]">
                      {props.testSummary.errors ?? 0}
                    </div>
                  </div>
                </div>
                {props.testSummary.note && (
                  <p className="mt-3 text-xs leading-relaxed text-[#475569]">
                    {props.testSummary.note[props.locale]}
                  </p>
                )}
              </div>
            )}

            {endpoints.length > 0 && (
              <div className="rounded-lg border border-[#d5dce6] bg-white p-4">
                <div className="flex flex-wrap items-center justify-between gap-2 border-b border-[#e2e8f0] pb-2.5">
                  <h3 className="text-xs font-bold uppercase tracking-wider text-[#0b2e59]">
                    {t.endpointsTitle}
                  </h3>
                  <span className="rounded border border-[#bfdbfe] bg-[#eff6ff] px-2 py-0.5 text-[11px] font-medium text-[#1e40af]">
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
                          ? 'border-[#0b2e59] bg-[#0b2e59] text-white'
                          : 'border-[#cbd5e1] bg-[#f8fafc] text-[#334155] hover:border-[#1652a0]'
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
                  <div className="mt-4 space-y-3 rounded-md border border-[#e2e8f0] bg-[#f8fafc] p-4">
                    <div className="flex flex-wrap items-center justify-between gap-2">
                      <p className="text-xs leading-relaxed text-[#334155]">
                        {endpoints[selectedEndpointIdx].description[props.locale]}
                      </p>
                      <button
                        type="button"
                        onClick={() => setSimulatedIdx(selectedEndpointIdx)}
                        className="inline-flex items-center gap-1.5 rounded-md bg-[#1652a0] px-3 py-1.5 text-xs font-semibold text-white transition hover:bg-[#0b2e59]"
                      >
                        <Play className="h-3.5 w-3.5" />
                        {t.simulateRequest}
                      </button>
                    </div>

                    {endpoints[selectedEndpointIdx].samplePayload && (
                      <div>
                        <div className="mb-1 text-[11px] font-bold uppercase tracking-wider text-[#475569]">
                          {t.requestPayloadLabel}
                        </div>
                        <pre className="overflow-auto rounded bg-[#0f172a] p-3 font-mono text-xs text-[#e2e8f0]">
                          <code>{endpoints[selectedEndpointIdx].samplePayload}</code>
                        </pre>
                      </div>
                    )}

                    {simulatedIdx === selectedEndpointIdx && (
                      <div>
                        <div className="mb-1 flex items-center gap-2 text-[11px] font-bold uppercase tracking-wider text-[#065f46]">
                          <span>{t.responseBodyLabel}</span>
                          <span className="rounded bg-[#ecfdf5] px-1.5 py-0.5 font-mono text-[#065f46]">
                            HTTP {endpoints[selectedEndpointIdx].statusCode ?? 200}
                          </span>
                        </div>
                        <pre className="overflow-auto rounded bg-[#0f172a] p-3 font-mono text-xs text-[#a7f3d0]">
                          <code>{endpoints[selectedEndpointIdx].sampleResponse}</code>
                        </pre>
                      </div>
                    )}
                  </div>
                )}
              </div>
            )}

            {props.consoleOutput && (
              <div className="rounded-lg border border-[#d5dce6] bg-white p-4">
                <h3 className="mb-2 flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-[#0b2e59]">
                  <Terminal className="h-4 w-4 text-[#1652a0]" />
                  {t.consoleOutputTitle}
                </h3>
                <pre className="max-h-[360px] overflow-auto rounded bg-[#0f172a] p-4 font-mono text-xs leading-relaxed text-[#e2e8f0]">
                  <code>{props.consoleOutput}</code>
                </pre>
              </div>
            )}
          </div>
        )}

        {tab === 'code' && (
          <div className="bg-white">
            {fileNames.length > 0 ? (
              <>
                <div className="flex flex-wrap items-center justify-between gap-2 border-b border-[#e2e8f0] bg-[#f8fafc] px-4 py-2">
                  <div className="flex flex-wrap gap-1.5">
                    {fileNames.map((fn) => (
                      <button
                        key={fn}
                        type="button"
                        onClick={() => setActiveFile(fn)}
                        className={`rounded border px-2.5 py-1 font-mono text-xs font-medium ${
                          activeFile === fn
                            ? 'border-[#0b2e59] bg-[#0b2e59] text-white'
                            : 'border-[#cbd5e1] bg-white text-[#334155] hover:border-[#1652a0]'
                        }`}
                      >
                        {fn}
                      </button>
                    ))}
                  </div>
                  <button
                    type="button"
                    onClick={handleCopy}
                    className="inline-flex items-center gap-1 rounded border border-[#cbd5e1] bg-white px-2.5 py-1 text-xs font-semibold text-[#0b2e59] hover:border-[#1652a0]"
                  >
                    {copied ? <Check className="h-3.5 w-3.5 text-[#059669]" /> : <Copy className="h-3.5 w-3.5" />}
                    {copied ? t.copied : t.copyCode}
                  </button>
                </div>
                <pre className="max-h-[540px] overflow-auto bg-[#0f172a] p-4 font-mono text-xs leading-relaxed text-[#e2e8f0]">
                  <code>{currentCode}</code>
                </pre>
              </>
            ) : (
              <div className="p-8 text-center text-sm text-[#64748b]">...</div>
            )}
          </div>
        )}

        {tab === 'notes' && (
          <div className="space-y-5 bg-white p-6">
            <div>
              <h3 className="text-xs font-bold uppercase tracking-wider text-[#1652a0]">
                {t.technicalObjective}
              </h3>
              <p className="mt-1.5 text-sm leading-relaxed text-[#0f172a]">{props.objective}</p>
            </div>
            <div>
              <h3 className="text-xs font-bold uppercase tracking-wider text-[#0b2e59]">
                {t.whatLearned}
              </h3>
              <p className="mt-1.5 text-sm leading-relaxed text-[#334155]">{props.learned}</p>
            </div>
            <div className="flex flex-wrap gap-6 border-t border-[#e2e8f0] pt-4 text-xs text-[#475569]">
              <span>
                {t.dateLabel}: <strong className="font-mono text-[#0b2e59]">{props.date}</strong>
              </span>
              <span>
                {t.sourceRepo}:{' '}
                <a
                  href={props.repoUrl}
                  target="_blank"
                  rel="noreferrer"
                  className="font-mono font-semibold text-[#1652a0] underline hover:text-[#0b2e59]"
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
