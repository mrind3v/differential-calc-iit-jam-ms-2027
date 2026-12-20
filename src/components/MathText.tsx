import React, { useMemo } from 'react';
import katex from 'katex';

interface MathTextProps {
  text: string;
  className?: string;
  inline?: boolean;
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

function renderInlineMarkdown(segment: string, keyPrefix: string): React.ReactNode[] {
  // Mask escaped \$ and ALL inline $...$ math FIRST so '*' inside math (like $x^*$)
  // can never collide with Markdown **bold** or *italic* markers.
  const mathTokens: string[] = [];
  const escaped = segment.replace(/\\\$/g, '\uE000');
  const masked = escaped.replace(/\$([^$]+)\$/g, (_, expr: string) => {
    const idx = mathTokens.length;
    mathTokens.push(expr.replace(/\uE000/g, '\\$'));
    return `\uE001${idx}\uE002`;
  });

  const renderAtom = (s: string, kp: string): React.ReactNode[] => {
    const out: React.ReactNode[] = [];
    const atomPat = /\uE001(\d+)\uE002|`([^`]+)`/g;
    let last = 0;
    let m: RegExpExecArray | null;
    let c = 0;
    while ((m = atomPat.exec(s)) !== null) {
      if (m.index > last) {
        out.push(s.slice(last, m.index).replace(/\uE000/g, '$'));
      }
      if (m[1] !== undefined) {
        const expr = mathTokens[Number(m[1])];
        out.push(
          <span
            key={`${kp}-m-${c++}`}
            dangerouslySetInnerHTML={{ __html: renderLatex(expr, false) }}
          />
        );
      } else if (m[2] !== undefined) {
        out.push(<code key={`${kp}-c-${c++}`}>{m[2]}</code>);
      }
      last = atomPat.lastIndex;
    }
    if (last < s.length) {
      out.push(s.slice(last).replace(/\uE000/g, '$'));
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

export const MathText: React.FC<MathTextProps> = React.memo(({ text, className, inline }) => {
  const rendered = useMemo(() => {
    if (!text) return null;
    if (inline) {
      return renderInlineMarkdown(text, 'in');
    }

    const parts = text.split(/(\$\$[\s\S]*?\$\$)/g);
    const blocks: React.ReactNode[] = [];

    parts.forEach((part, pIdx) => {
      if (!part) return;
      if (part.startsWith('$$') && part.endsWith('$$') && part.length >= 4) {
        const expr = part.slice(2, -2);
        blocks.push(
          <div
            key={`dm-${pIdx}`}
            dangerouslySetInnerHTML={{ __html: renderLatex(expr, true) }}
          />
        );
        return;
      }

      const lines = part.split('\n');
      let listType: 'ul' | 'ol' | null = null;
      let listStart = 1;
      let listItems: React.ReactNode[] = [];
      let listKey = 0;

      const flushList = () => {
        if (listItems.length > 0 && listType) {
          if (listType === 'ol') {
            blocks.push(
              <ol key={`ol-${pIdx}-${listKey++}`} start={listStart}>
                {listItems}
              </ol>
            );
          } else {
            blocks.push(<ul key={`ul-${pIdx}-${listKey++}`}>{listItems}</ul>);
          }
          listItems = [];
          listType = null;
          listStart = 1;
        }
      };

      lines.forEach((rawLine, lIdx) => {
        const line = rawLine.trim();
        if (!line) {
          flushList();
          return;
        }
        const orderedMatch = line.match(/^(\d+)\.\s+(.*)$/);
        if (orderedMatch) {
          const itemNum = Number(orderedMatch[1]);
          if (listType !== 'ol') {
            flushList();
            listType = 'ol';
            listStart = itemNum;
          }
          listItems.push(
            <li key={`li-${pIdx}-${lIdx}`}>
              {renderInlineMarkdown(orderedMatch[2], `ol-${pIdx}-${lIdx}`)}
            </li>
          );
        } else if (line.startsWith('- ')) {
          if (listType !== 'ul') {
            flushList();
            listType = 'ul';
          }
          listItems.push(
            <li key={`li-${pIdx}-${lIdx}`}>
              {renderInlineMarkdown(line.slice(2), `ul-${pIdx}-${lIdx}`)}
            </li>
          );
        } else {
          flushList();
          blocks.push(
            <p key={`p-${pIdx}-${lIdx}`}>
              {renderInlineMarkdown(line, `p-${pIdx}-${lIdx}`)}
            </p>
          );
        }
      });
      flushList();
    });

    return blocks;
  }, [text, inline]);

  if (inline) {
    return <span className={className}>{rendered}</span>;
  }
  return <div className={className ? `math-text ${className}` : 'math-text'}>{rendered}</div>;
});

MathText.displayName = 'MathText';
