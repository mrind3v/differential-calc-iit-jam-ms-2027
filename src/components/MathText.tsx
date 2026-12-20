import React, { useMemo } from 'react';
import katex from 'katex';

interface MathTextProps {
  text: string;
  className?: string;
  inline?: boolean;
  breakLongEquations?: boolean;
}

interface MathToken {
  expr: string;
  promoted: boolean;
  punct: string;
}

const RELATION_EQ_RE = /=|\\implies\b|\\Rightarrow\b|\\iff\b|\\le\b|\\ge\b|\\neq\b|\\to\b/;

function shouldPromoteEquation(expr: string): boolean {
  const trimmed = expr.trim();
  if (trimmed.includes('\\begin{')) return true;
  return trimmed.length >= 34 && RELATION_EQ_RE.test(trimmed);
}

function renderLatex(expr: string, displayMode: boolean): string {
  try {
    return katex.renderToString(expr.trim(), {
      displayMode,
      throwOnError: false,
      strict: false,
    });
  } catch {
    return expr;
  }
}

function renderTextWithBreaks(text: string, keyPrefix: string): React.ReactNode[] {
  const unescaped = text.replace(/\uE000/g, '$');
  if (!unescaped.includes('\n')) return [unescaped];
  const parts = unescaped.split('\n');
  const out: React.ReactNode[] = [];
  parts.forEach((part, idx) => {
    if (idx > 0) out.push(<br key={`${keyPrefix}-br-${idx}`} />);
    if (part) out.push(part);
  });
  return out;
}

function renderInlineMarkdown(
  segment: string,
  keyPrefix: string,
  breakLongEquations = false
): React.ReactNode[] {
  // Mask escaped \$ and ALL inline $...$ math FIRST so '*' inside math (like $x^*$)
  // can never collide with Markdown **bold** or *italic* markers.
  const mathTokens: MathToken[] = [];
  const escaped = segment.replace(/\\\$/g, '\uE000');
  let masked = escaped.replace(/\$([^$]+)\$([.,:;])?/g, (_, expr: string, punct?: string) => {
    const cleanExpr = expr.replace(/\uE000/g, '\\$');
    const promoted = breakLongEquations && shouldPromoteEquation(cleanExpr);
    const idx = mathTokens.length;
    if (promoted) {
      mathTokens.push({ expr: cleanExpr, promoted: true, punct: punct ?? '' });
      return `\uE001${idx}\uE002`;
    }
    mathTokens.push({ expr: cleanExpr, promoted: false, punct: '' });
    return `\uE001${idx}\uE002${punct ?? ''}`;
  });

  if (breakLongEquations) {
    // Strip horizontal spaces immediately following any promoted equation token
    masked = masked.replace(/\uE001(\d+)\uE002[ \t]+/g, (full, idxStr: string) =>
      mathTokens[Number(idxStr)]?.promoted ? `\uE001${idxStr}\uE002` : full
    );
  }

  const renderAtom = (s: string, kp: string): React.ReactNode[] => {
    const out: React.ReactNode[] = [];
    const atomPat = /\uE001(\d+)\uE002|`([^`]+)`/g;
    let last = 0;
    let m: RegExpExecArray | null;
    let c = 0;
    while ((m = atomPat.exec(s)) !== null) {
      if (m.index > last) {
        out.push(...renderTextWithBreaks(s.slice(last, m.index), `${kp}-tx-${c++}`));
      }
      if (m[1] !== undefined) {
        const token = mathTokens[Number(m[1])];
        if (token.promoted) {
          out.push(
            <span key={`${kp}-m-${c++}`} className="math-block-line">
              <span dangerouslySetInnerHTML={{ __html: renderLatex(token.expr, false) }} />
              {token.punct && <span className="math-block-punct">{token.punct}</span>}
            </span>
          );
        } else {
          out.push(
            <span
              key={`${kp}-m-${c++}`}
              dangerouslySetInnerHTML={{ __html: renderLatex(token.expr, false) }}
            />
          );
        }
      } else if (m[2] !== undefined) {
        out.push(<code key={`${kp}-c-${c++}`}>{m[2]}</code>);
      }
      last = atomPat.lastIndex;
    }
    if (last < s.length) {
      out.push(...renderTextWithBreaks(s.slice(last), `${kp}-tx-${c++}`));
    }
    return out;
  };

  const nodes: React.ReactNode[] = [];
  const mdPat = /(\*\*([\s\S]+?)\*\*|\*([^*\n]+?)\*)/g;
  let lastIndex = 0;
  let match: RegExpExecArray | null;
  let idx = 0;

  while ((match = mdPat.exec(masked)) !== null) {
    if (match.index > lastIndex) {
      nodes.push(...renderAtom(masked.slice(lastIndex, match.index), `${keyPrefix}-t-${idx++}`));
    }
    if (match[2] !== undefined) {
      nodes.push(
        <strong key={`${keyPrefix}-b-${idx++}`}>
          {renderAtom(match[2], `${keyPrefix}-bi-${idx}`)}
        </strong>
      );
    } else if (match[3] !== undefined) {
      nodes.push(
        <em key={`${keyPrefix}-i-${idx++}`}>
          {renderAtom(match[3], `${keyPrefix}-ii-${idx}`)}
        </em>
      );
    }
    lastIndex = mdPat.lastIndex;
  }

  if (lastIndex < masked.length) {
    nodes.push(...renderAtom(masked.slice(lastIndex), `${keyPrefix}-end-${idx++}`));
  }

  return nodes;
}

function stripIndent(line: string): string {
  return line.replace(/^ {1,3}/, '');
}

function renderBlocks(
  rawLines: string[],
  keyPrefix: string,
  breakLongEquations: boolean
): React.ReactNode[] {
  const blocks: React.ReactNode[] = [];
  let i = 0;
  let bIdx = 0;

  while (i < rawLines.length) {
    const raw = rawLines[i];
    const trimmed = raw.trim();

    if (!trimmed) {
      i += 1;
      continue;
    }

    // Standalone or multi-line display math $$...$$
    if (trimmed.startsWith('$$')) {
      let expr = '';
      if (trimmed.endsWith('$$') && trimmed.length > 4) {
        expr = trimmed.slice(2, -2);
        i += 1;
      } else {
        const buf: string[] = [trimmed.slice(2)];
        i += 1;
        while (i < rawLines.length) {
          const cur = rawLines[i].trim();
          if (cur.endsWith('$$')) {
            buf.push(cur.slice(0, -2));
            i += 1;
            break;
          }
          buf.push(cur);
          i += 1;
        }
        expr = buf.join('\n');
      }
      blocks.push(
        <div
          key={`${keyPrefix}-dm-${bIdx++}`}
          className="math-block-line is-display"
          dangerouslySetInnerHTML={{ __html: renderLatex(expr, true) }}
        />
      );
      continue;
    }

    // Top-level ordered step items -> flex cards with 22x22px .step-num badge
    const orderedMatch = raw.match(/^(\d+)\.\s+(.*)$/);
    if (orderedMatch) {
      const steps: { num: number; lines: string[] }[] = [];
      while (i < rawLines.length) {
        const curRaw = rawLines[i];
        const curMatch = curRaw.match(/^(\d+)\.\s+(.*)$/);
        if (!curMatch) break;
        const stepLines: string[] = [curMatch[2]];
        i += 1;
        while (i < rawLines.length) {
          const nextRaw = rawLines[i];
          const nextTrim = nextRaw.trim();
          if (!nextTrim) {
            // Keep blank lines only if followed by an indented continuation line
            let peek = i + 1;
            while (peek < rawLines.length && !rawLines[peek].trim()) peek += 1;
            if (peek < rawLines.length && /^\s+\S/.test(rawLines[peek])) {
              stepLines.push('');
              i = peek;
              continue;
            }
            break;
          }
          if (/^\s+\S/.test(nextRaw)) {
            stepLines.push(stripIndent(nextRaw));
            i += 1;
          } else {
            break;
          }
        }
        steps.push({ num: Number(curMatch[1]), lines: stepLines });
        // Skip blank lines between consecutive top-level ordered steps
        let peek = i;
        while (peek < rawLines.length && !rawLines[peek].trim()) peek += 1;
        if (peek < rawLines.length && /^(\d+)\.\s+/.test(rawLines[peek])) {
          i = peek;
        }
      }
      const olKey = `${keyPrefix}-ol-${bIdx++}`;
      blocks.push(
        <ol key={olKey} className="step-list">
          {steps.map((step, sIdx) => (
            <li key={`${olKey}-s-${sIdx}`} className="step-item">
              <span className="step-num" aria-hidden="true">
                {step.num}
              </span>
              <div className="step-body">
                {renderBlocks(step.lines, `${olKey}-sb-${sIdx}`, breakLongEquations)}
              </div>
            </li>
          ))}
        </ol>
      );
      continue;
    }

    // Bullet items -> flex cards with 6px ::before dot
    if (trimmed.startsWith('- ')) {
      const items: string[] = [];
      while (i < rawLines.length) {
        const curTrim = rawLines[i].trim();
        if (!curTrim.startsWith('- ')) break;
        items.push(curTrim.slice(2));
        i += 1;
      }
      const ulKey = `${keyPrefix}-ul-${bIdx++}`;
      blocks.push(
        <ul key={ulKey} className="readable-list">
          {items.map((itemText, uIdx) => (
            <li key={`${ulKey}-li-${uIdx}`} className="readable-item">
              <div className="list-item-body">
                {renderInlineMarkdown(itemText, `${ulKey}-it-${uIdx}`, breakLongEquations)}
              </div>
            </li>
          ))}
        </ul>
      );
      continue;
    }

    // Regular paragraph line (may contain embedded $$...$$)
    if (trimmed.includes('$$')) {
      const segs = trimmed.split(/(\$\$[\s\S]*?\$\$)/g);
      segs.forEach((seg, sIdx) => {
        if (!seg) return;
        if (seg.startsWith('$$') && seg.endsWith('$$') && seg.length >= 4) {
          blocks.push(
            <div
              key={`${keyPrefix}-edm-${bIdx++}-${sIdx}`}
              className="math-block-line is-display"
              dangerouslySetInnerHTML={{ __html: renderLatex(seg.slice(2, -2), true) }}
            />
          );
        } else if (seg.trim()) {
          blocks.push(
            <p key={`${keyPrefix}-ep-${bIdx++}-${sIdx}`}>
              {renderInlineMarkdown(seg, `${keyPrefix}-epi-${bIdx}-${sIdx}`, breakLongEquations)}
            </p>
          );
        }
      });
    } else {
      blocks.push(
        <p key={`${keyPrefix}-p-${bIdx++}`}>
          {renderInlineMarkdown(trimmed, `${keyPrefix}-pi-${bIdx}`, breakLongEquations)}
        </p>
      );
    }
    i += 1;
  }

  return blocks;
}

export const MathText: React.FC<MathTextProps> = React.memo(
  ({ text, className, inline, breakLongEquations = false }) => {
    const rendered = useMemo(() => {
      if (!text) return null;
      if (inline) {
        return renderInlineMarkdown(text, 'in', breakLongEquations);
      }
      return renderBlocks(text.split('\n'), 'blk', breakLongEquations);
    }, [text, inline, breakLongEquations]);

    if (inline) {
      return <span className={className}>{rendered}</span>;
    }
    return <div className={className ? `math-text ${className}` : 'math-text'}>{rendered}</div>;
  }
);

MathText.displayName = 'MathText';
