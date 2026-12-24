import React, { useEffect, useState } from 'react';
import { BookOpen, Check, Code2, Copy } from 'lucide-react';
import { ui, type Locale } from '../i18n/ui';

export interface StaticNotebookOutput {
  kind: 'text' | 'image' | 'table';
  text?: string;
  imageUrl?: string;
  alt?: string;
}

export interface StaticNotebookCell {
  index: number;
  type: 'markdown' | 'code';
  source: string;
  outputs?: StaticNotebookOutput[];
}

export interface StaticNotebookBundle {
  title?: string;
  kernel?: string;
  cells: StaticNotebookCell[];
}

function renderInlineMarkdown(text: string): React.ReactNode[] {
  const parts: React.ReactNode[] = [];
  const regex = /(`[^`]+`|\*\*[^*]+\*\*)/g;
  let lastIndex = 0;
  let match: RegExpExecArray | null;
  let keyIdx = 0;

  while ((match = regex.exec(text)) !== null) {
    if (match.index > lastIndex) {
      parts.push(text.slice(lastIndex, match.index));
    }
    const token = match[0];
    if (token.startsWith('`') && token.endsWith('`')) {
      parts.push(
        <code
          key={`c-${keyIdx++}`}
          className="rounded bg-[#e2e8f0] px-1 py-0.5 font-mono text-[11px] text-[#0b2e59] dark:bg-[#1e293b] dark:text-[#93c5fd]"
        >
          {token.slice(1, -1)}
        </code>,
      );
    } else if (token.startsWith('**') && token.endsWith('**')) {
      parts.push(
        <strong key={`b-${keyIdx++}`} className="font-semibold text-[#0b2e59] dark:text-[#f1f5f9]">
          {token.slice(2, -2)}
        </strong>,
      );
    }
    lastIndex = regex.lastIndex;
  }

  if (lastIndex < text.length) {
    parts.push(text.slice(lastIndex));
  }
  return parts;
}

function SafeMarkdownBlock({ source }: { source: string }) {
  const lines = source.split('\n');
  const elements: React.ReactNode[] = [];
  let listItems: string[] = [];

  const flushList = (keyBase: string) => {
    if (listItems.length === 0) return;
    elements.push(
      <ul key={keyBase} className="list-disc space-y-1 pl-5 text-xs leading-relaxed text-[#334155] dark:text-[#cbd5e1]">
        {listItems.map((item, idx) => (
          <li key={`${keyBase}-${idx}`}>{renderInlineMarkdown(item)}</li>
        ))}
      </ul>,
    );
    listItems = [];
  };

  lines.forEach((rawLine, idx) => {
    const line = rawLine.trim();
    if (!line) {
      flushList(`ul-${idx}`);
      return;
    }

    if (line.startsWith('- ') || line.startsWith('* ')) {
      listItems.push(line.slice(2));
      return;
    }

    flushList(`ul-pre-${idx}`);

    if (line.startsWith('### ')) {
      elements.push(
        <h4 key={`h4-${idx}`} className="pt-1 text-sm font-bold text-[#0b2e59] dark:text-[#e2e8f0]">
          {renderInlineMarkdown(line.slice(4))}
        </h4>,
      );
    } else if (line.startsWith('## ')) {
      elements.push(
        <h3 key={`h3-${idx}`} className="pt-2 text-base font-bold text-[#0b2e59] dark:text-[#f1f5f9]">
          {renderInlineMarkdown(line.slice(3))}
        </h3>,
      );
    } else if (line.startsWith('# ')) {
      elements.push(
        <h2 key={`h2-${idx}`} className="pt-1 text-lg font-bold text-[#0b2e59] dark:text-[#f1f5f9]">
          {renderInlineMarkdown(line.slice(2))}
        </h2>,
      );
    } else {
      elements.push(
        <p key={`p-${idx}`} className="text-xs leading-relaxed text-[#334155] dark:text-[#cbd5e1]">
          {renderInlineMarkdown(line)}
        </p>,
      );
    }
  });

  flushList('ul-end');

  return <div className="space-y-1.5">{elements}</div>;
}

export default function NotebookViewer({
  locale,
  notebookUrl,
}: {
  locale: Locale;
  notebookUrl: string;
}) {
  const t = ui[locale];
  const [bundle, setBundle] = useState<StaticNotebookBundle | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(false);
  const [codeOnly, setCodeOnly] = useState(false);
  const [copiedCell, setCopiedCell] = useState<number | null>(null);

  useEffect(() => {
    let cancelled = false;
    setLoading(true);
    setError(false);

    fetch(notebookUrl)
      .then((res) => {
        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        return res.json();
      })
      .then((data: StaticNotebookBundle) => {
        if (!cancelled) {
          setBundle(data);
          setLoading(false);
        }
      })
      .catch(() => {
        if (!cancelled) {
          setError(true);
          setLoading(false);
        }
      });

    return () => {
      cancelled = true;
    };
  }, [notebookUrl]);

  const handleCopy = async (cellIdx: number, source: string) => {
    try {
      await navigator.clipboard.writeText(source);
      setCopiedCell(cellIdx);
      setTimeout(() => setCopiedCell(null), 1500);
    } catch {}
  };

  if (loading) {
    return (
      <div className="bg-white p-10 text-center text-xs text-[#475569] dark:bg-[#0f172a] dark:text-[#94a3b8]">
        {t.notebookLoading}
      </div>
    );
  }

  if (error || !bundle) {
    return (
      <div className="bg-white p-8 text-center text-xs text-[#991b1b] dark:bg-[#0f172a] dark:text-[#fca5a5]">
        {t.notebookError}
      </div>
    );
  }

  const visibleCells = codeOnly
    ? bundle.cells.filter((c) => c.type === 'code')
    : bundle.cells;

  return (
    <div className="space-y-4 bg-white p-6 dark:bg-[#0f172a]">
      <div className="flex flex-wrap items-center justify-between gap-3 border-b border-[#e2e8f0] pb-3 dark:border-[#1e293b]">
        <div className="flex flex-wrap items-center gap-2">
          <BookOpen className="h-4 w-4 text-[#1652a0] dark:text-[#60a5fa]" />
          <span className="text-sm font-bold text-[#0b2e59] dark:text-[#f1f5f9]">
            {bundle.title || 'Notebook'}
          </span>
          {bundle.kernel && (
            <span className="rounded border border-[#cbd5e1] bg-[#f8fafc] px-2 py-0.5 font-mono text-[11px] font-medium text-[#334155] dark:border-[#334155] dark:bg-[#1e293b] dark:text-[#cbd5e1]">
              {bundle.kernel}
            </span>
          )}
          <span className="font-mono text-xs text-[#64748b] dark:text-[#94a3b8]">
            {bundle.cells.length} {t.notebookCellsLabel}
          </span>
        </div>

        <div className="flex items-center gap-1 rounded-md border border-[#cbd5e1] bg-[#f8fafc] p-0.5 dark:border-[#334155] dark:bg-[#1e293b]">
          <button
            type="button"
            onClick={() => setCodeOnly(false)}
            className={`rounded px-2.5 py-1 text-[11px] font-semibold transition ${
              !codeOnly
                ? 'bg-[#1652a0] text-white'
                : 'text-[#475569] hover:text-[#0b2e59] dark:text-[#94a3b8] dark:hover:text-[#f1f5f9]'
            }`}
          >
            All
          </button>
          <button
            type="button"
            onClick={() => setCodeOnly(true)}
            className={`inline-flex items-center gap-1 rounded px-2.5 py-1 text-[11px] font-semibold transition ${
              codeOnly
                ? 'bg-[#1652a0] text-white'
                : 'text-[#475569] hover:text-[#0b2e59] dark:text-[#94a3b8] dark:hover:text-[#f1f5f9]'
            }`}
          >
            <Code2 className="h-3 w-3" />
            Code
          </button>
        </div>
      </div>

      <div className="space-y-4">
        {visibleCells.map((cell) => {
          if (cell.type === 'markdown') {
            return (
              <div
                key={`md-${cell.index}`}
                className="rounded-md border border-[#e2e8f0] bg-[#f8fafc]/70 px-4 py-3 dark:border-[#1e293b] dark:bg-[#1e293b]/40"
              >
                <SafeMarkdownBlock source={cell.source} />
              </div>
            );
          }

          return (
            <div
              key={`code-${cell.index}`}
              className="overflow-hidden rounded-lg border border-[#d5dce6] bg-white dark:border-[#334155] dark:bg-[#0f172a]"
            >
              <div className="flex items-center justify-between gap-2 border-b border-[#e2e8f0] bg-[#f8fafc] px-3 py-1.5 dark:border-[#1e293b] dark:bg-[#1e293b]/70">
                <span className="font-mono text-[11px] font-bold text-[#1652a0] dark:text-[#60a5fa]">
                  In [{cell.index}]
                </span>
                <button
                  type="button"
                  onClick={() => handleCopy(cell.index, cell.source)}
                  className="inline-flex items-center gap-1 rounded border border-[#cbd5e1] bg-white px-2 py-0.5 text-[11px] font-semibold text-[#0b2e59] hover:border-[#1652a0] dark:border-[#334155] dark:bg-[#0f172a] dark:text-[#e2e8f0]"
                >
                  {copiedCell === cell.index ? (
                    <Check className="h-3 w-3 text-[#059669] dark:text-[#34d399]" />
                  ) : (
                    <Copy className="h-3 w-3" />
                  )}
                  {copiedCell === cell.index ? t.copied : t.copyCode}
                </button>
              </div>
              <pre className="max-h-[420px] overflow-auto bg-[#0f172a] p-3.5 font-mono text-xs leading-relaxed text-[#e2e8f0] dark:bg-[#020617]">
                <code>{cell.source}</code>
              </pre>

              {cell.outputs && cell.outputs.length > 0 && (
                <div className="space-y-2 border-t border-[#e2e8f0] bg-[#f8fafc] p-3 dark:border-[#1e293b] dark:bg-[#0f172a]">
                  <div className="font-mono text-[10px] font-bold uppercase tracking-wider text-[#64748b] dark:text-[#94a3b8]">
                    {t.notebookOutputLabel} [{cell.index}]
                  </div>
                  {cell.outputs.map((out, oIdx) => {
                    if (out.kind === 'image' && out.imageUrl && out.imageUrl.startsWith('/') && !out.imageUrl.startsWith('//')) {
                      return (
                        <div key={`img-${oIdx}`} className="overflow-auto rounded border border-[#e2e8f0] bg-white p-2 dark:border-[#334155] dark:bg-[#1e293b]/50">
                          <img
                            src={out.imageUrl}
                            alt={out.alt || `Plot output ${cell.index}`}
                            loading="lazy"
                            className="max-w-full rounded"
                          />
                        </div>
                      );
                    }
                    if (out.text) {
                      return (
                        <pre
                          key={`txt-${oIdx}`}
                          className="max-h-[320px] overflow-auto rounded border border-[#e2e8f0] bg-white p-3 font-mono text-[11px] leading-relaxed text-[#0f172a] dark:border-[#334155] dark:bg-[#020617] dark:text-[#cbd5e1]"
                        >
                          <code>{out.text}</code>
                        </pre>
                      );
                    }
                    return null;
                  })}
                </div>
              )}
            </div>
          );
        })}
      </div>
    </div>
  );
}
