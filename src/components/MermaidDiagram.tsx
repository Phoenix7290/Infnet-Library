import React, { useEffect, useRef, useState } from 'react';
import { Maximize2, Minus, Plus, RotateCcw, X, Network } from 'lucide-react';
import { ui, type Locale } from '../i18n/ui';

export interface ErDiagramItem {
  id: string;
  kind?: 'er' | 'dfd' | 'architecture' | 'sequence';
  label: { pt: string; en: string };
  description?: { pt: string; en: string };
  mermaid: string;
}

interface MermaidDiagramProps {
  locale: Locale;
  diagrams: ErDiagramItem[];
  heading?: string;
}

export default function MermaidDiagram({ locale, diagrams, heading }: MermaidDiagramProps) {
  const t = ui[locale];
  const [activeIdx, setActiveIdx] = useState(0);
  const [zoom, setZoom] = useState(1);
  const [expanded, setExpanded] = useState(false);
  const [svgHtml, setSvgHtml] = useState<string>('');
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [isDark, setIsDark] = useState(false);
  const renderCounter = useRef(0);

  const activeDiagram = diagrams[activeIdx] ?? diagrams[0];

  useEffect(() => {
    const syncTheme = () => {
      setIsDark(document.documentElement.classList.contains('dark'));
    };
    syncTheme();
    const observer = new MutationObserver(syncTheme);
    observer.observe(document.documentElement, {
      attributes: true,
      attributeFilter: ['class'],
    });
    return () => observer.disconnect();
  }, []);

  useEffect(() => {
    if (!expanded) return;
    const onKeyDown = (e: KeyboardEvent) => {
      if (e.key === 'Escape') setExpanded(false);
    };
    window.addEventListener('keydown', onKeyDown);
    return () => window.removeEventListener('keydown', onKeyDown);
  }, [expanded]);

  useEffect(() => {
    if (!activeDiagram) return;
    let cancelled = false;
    setLoading(true);
    setError(null);

    (async () => {
      try {
        const mermaid = (await import('mermaid')).default;
        mermaid.initialize({
          startOnLoad: false,
          theme: isDark ? 'dark' : 'default',
          securityLevel: 'strict',
        });
        const id = `mermaid-er-${activeDiagram.id}-${renderCounter.current++}`;
        const { svg } = await mermaid.render(id, activeDiagram.mermaid);
        if (!cancelled) {
          setSvgHtml(svg);
          setLoading(false);
        }
      } catch (e: any) {
        if (!cancelled) {
          setError(e?.message || String(e));
          setLoading(false);
        }
      }
    })();

    return () => {
      cancelled = true;
    };
  }, [activeDiagram, isDark]);

  if (!activeDiagram) return null;

  const zoomOut = () => setZoom((z) => Math.max(0.5, Number((z - 0.15).toFixed(2))));
  const zoomIn = () => setZoom((z) => Math.min(2.0, Number((z + 0.15).toFixed(2))));
  const zoomReset = () => setZoom(1);

  const renderDiagramCanvas = (modalMode: boolean) => (
    <div
      className={`overflow-auto rounded-md border border-[#d5dce6] bg-[#f8fafc] p-4 dark:border-[#334155] dark:bg-[#020617] ${
        modalMode ? 'flex-1' : 'max-h-[600px] min-h-[340px]'
      }`}
    >
      {loading && (
        <div className="flex h-64 items-center justify-center text-xs text-[#475569] dark:text-[#94a3b8]">
          {t.erLoading}
        </div>
      )}
      {error && (
        <div className="rounded border border-[#fecaca] bg-[#fef2f2] p-3 font-mono text-xs text-[#991b1b] dark:border-[#7f1d1d] dark:bg-[#450a0a] dark:text-[#fca5a5]">
          {error}
        </div>
      )}
      {!loading && !error && (
        <div
          className="inline-block min-w-full origin-top-left transition-transform duration-150"
          style={{ transform: `scale(${zoom})` }}
          dangerouslySetInnerHTML={{ __html: svgHtml }}
        />
      )}
    </div>
  );

  return (
    <div className="space-y-4 bg-white p-6 dark:bg-[#0f172a]">
      <div className="flex flex-wrap items-center justify-between gap-3 border-b border-[#e2e8f0] pb-3 dark:border-[#1e293b]">
        <div className="flex flex-wrap items-center gap-2">
          <span className="inline-flex items-center gap-1.5 text-xs font-bold uppercase tracking-wider text-[#0b2e59] dark:text-[#e2e8f0]">
            <Network className="h-4 w-4 text-[#1652a0] dark:text-[#60a5fa]" />
            {heading || t.erSelectSchema}:
          </span>
          {diagrams.map((d, idx) => (
            <button
              key={d.id}
              type="button"
              onClick={() => {
                setActiveIdx(idx);
                setZoom(1);
              }}
              className={`rounded-md border px-2.5 py-1 text-xs font-semibold transition ${
                idx === activeIdx
                  ? 'border-[#1652a0] bg-[#1652a0] text-white'
                  : 'border-[#cbd5e1] bg-[#f8fafc] text-[#334155] hover:border-[#1652a0] hover:bg-white dark:border-[#334155] dark:bg-[#1e293b] dark:text-[#cbd5e1] dark:hover:border-[#60a5fa]'
              }`}
            >
              {d.label[locale]}
            </button>
          ))}
        </div>

        <div className="flex items-center gap-1.5">
          <button
            type="button"
            title={t.erZoomOut}
            onClick={zoomOut}
            className="inline-flex h-8 w-8 items-center justify-center rounded-md border border-[#cbd5e1] bg-white text-[#334155] hover:border-[#1652a0] dark:border-[#334155] dark:bg-[#1e293b] dark:text-[#e2e8f0] dark:hover:border-[#60a5fa]"
          >
            <Minus className="h-3.5 w-3.5" />
          </button>
          <button
            type="button"
            title={t.erZoomReset}
            onClick={zoomReset}
            className="inline-flex h-8 items-center gap-1 rounded-md border border-[#cbd5e1] bg-white px-2.5 font-mono text-xs font-semibold text-[#0b2e59] hover:border-[#1652a0] dark:border-[#334155] dark:bg-[#1e293b] dark:text-[#e2e8f0] dark:hover:border-[#60a5fa]"
          >
            <RotateCcw className="h-3 w-3" />
            {Math.round(zoom * 100)}%
          </button>
          <button
            type="button"
            title={t.erZoomIn}
            onClick={zoomIn}
            className="inline-flex h-8 w-8 items-center justify-center rounded-md border border-[#cbd5e1] bg-white text-[#334155] hover:border-[#1652a0] dark:border-[#334155] dark:bg-[#1e293b] dark:text-[#e2e8f0] dark:hover:border-[#60a5fa]"
          >
            <Plus className="h-3.5 w-3.5" />
          </button>
          <button
            type="button"
            title={t.erExpand}
            onClick={() => setExpanded(true)}
            className="inline-flex h-8 items-center gap-1.5 rounded-md border border-[#cbd5e1] bg-white px-2.5 text-xs font-semibold text-[#0b2e59] hover:border-[#1652a0] dark:border-[#334155] dark:bg-[#1e293b] dark:text-[#e2e8f0] dark:hover:border-[#60a5fa]"
          >
            <Maximize2 className="h-3.5 w-3.5" />
            <span className="hidden sm:inline">{t.erExpand}</span>
          </button>
        </div>
      </div>

      {activeDiagram.description && (
        <p className="text-xs leading-relaxed text-[#475569] dark:text-[#94a3b8]">
          {activeDiagram.description[locale]}
        </p>
      )}

      {renderDiagramCanvas(false)}

      {expanded && (
        <div
          className="fixed inset-0 z-50 flex flex-col bg-[#020617]/80 p-4 backdrop-blur-xs sm:p-6"
          role="dialog"
          aria-modal="true"
        >
          <div className="mx-auto flex h-full w-full max-w-7xl flex-col gap-3 rounded-lg border border-[#334155] bg-white p-4 shadow-2xl dark:bg-[#0f172a]">
            <div className="flex flex-wrap items-center justify-between gap-2 border-b border-[#e2e8f0] pb-3 dark:border-[#1e293b]">
              <h4 className="flex items-center gap-2 text-sm font-bold text-[#0b2e59] dark:text-[#f1f5f9]">
                <Network className="h-4 w-4 text-[#1652a0] dark:text-[#60a5fa]" />
                {activeDiagram.label[locale]}
              </h4>
              <div className="flex items-center gap-1.5">
                <button
                  type="button"
                  title={t.erZoomOut}
                  onClick={zoomOut}
                  className="inline-flex h-8 w-8 items-center justify-center rounded-md border border-[#cbd5e1] bg-white text-[#334155] hover:border-[#1652a0] dark:border-[#334155] dark:bg-[#1e293b] dark:text-[#e2e8f0]"
                >
                  <Minus className="h-3.5 w-3.5" />
                </button>
                <button
                  type="button"
                  title={t.erZoomReset}
                  onClick={zoomReset}
                  className="inline-flex h-8 items-center gap-1 rounded-md border border-[#cbd5e1] bg-white px-2.5 font-mono text-xs font-semibold text-[#0b2e59] dark:border-[#334155] dark:bg-[#1e293b] dark:text-[#e2e8f0]"
                >
                  {Math.round(zoom * 100)}%
                </button>
                <button
                  type="button"
                  title={t.erZoomIn}
                  onClick={zoomIn}
                  className="inline-flex h-8 w-8 items-center justify-center rounded-md border border-[#cbd5e1] bg-white text-[#334155] hover:border-[#1652a0] dark:border-[#334155] dark:bg-[#1e293b] dark:text-[#e2e8f0]"
                >
                  <Plus className="h-3.5 w-3.5" />
                </button>
                <button
                  type="button"
                  onClick={() => setExpanded(false)}
                  className="ml-2 inline-flex h-8 items-center gap-1 rounded-md bg-[#0b2e59] px-3 text-xs font-semibold text-white hover:bg-[#1652a0] dark:bg-[#1d4ed8] dark:hover:bg-[#2563eb]"
                >
                  <X className="h-3.5 w-3.5" />
                  {t.erClose}
                </button>
              </div>
            </div>
            {renderDiagramCanvas(true)}
          </div>
        </div>
      )}
    </div>
  );
}
