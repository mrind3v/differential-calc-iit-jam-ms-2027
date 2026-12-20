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
  const nodes: React.ReactNode[] = [];
  const protectedStr = segment.replace(/\\\$/g, '\uE000');
  const pat = /(\$([^$]+)\$|\*\*([^*]+)\*\*|`([^`]+)`|\*([^*]+)\*)/g;

  let lastIndex = 0;
  let match: RegExpExecArray | null;
  let idx = 0;

  while ((match = pat.exec(protectedStr)) !== null) {
    if (match.index > lastIndex) {
      nodes.push(protectedStr.slice(lastIndex, match.index).replace(/\uE000/g, '$'));
    }
    if (match[2] !== undefined) {
      const expr = match[2].replace(/\uE000/g, '\\$');
      nodes.push(
        <span
          key={`${keyPrefix}-m-${idx++}`}
          dangerouslySetInnerHTML={{ __html: renderLatex(expr, false) }}
        />
      );
    } else if (match[3] !== undefined) {
      nodes.push(
        <strong key={`${keyPrefix}-b-${idx++}`}>
          {renderInlineMarkdown(match[3].replace(/\uE000/g, '\\$'), `${keyPrefix}-bi-${idx}`)}
        </strong>
      );
    } else if (match[4] !== undefined) {
      nodes.push(<code key={`${keyPrefix}-c-${idx++}`}>{match[4]}</code>);
    } else if (match[5] !== undefined) {
      nodes.push(
        <em key={`${keyPrefix}-i-${idx++}`}>
          {renderInlineMarkdown(match[5].replace(/\uE000/g, '\\$'), `${keyPrefix}-ii-${idx}`)}
        </em>
      );
    }
    lastIndex = pat.lastIndex;
  }

  if (lastIndex < protectedStr.length) {
    nodes.push(protectedStr.slice(lastIndex).replace(/\uE000/g, '$'));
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
      let listItems: React.ReactNode[] = [];
      let listKey = 0;

      const flushList = () => {
        if (listItems.length > 0 && listType) {
          if (listType === 'ol') {
            blocks.push(<ol key={`ol-${pIdx}-${listKey++}`}>{listItems}</ol>);
          } else {
            blocks.push(<ul key={`ul-${pIdx}-${listKey++}`}>{listItems}</ul>);
          }
          listItems = [];
          listType = null;
        }
      };

      lines.forEach((rawLine, lIdx) => {
        const line = rawLine.trim();
        if (!line) {
          flushList();
          return;
        }
        const orderedMatch = line.match(/^\d+\.\s+(.*)$/);
        if (orderedMatch) {
          if (listType !== 'ol') flushList();
          listType = 'ol';
          listItems.push(
            <li key={`li-${pIdx}-${lIdx}`}>
              {renderInlineMarkdown(orderedMatch[1], `ol-${pIdx}-${lIdx}`)}
            </li>
          );
        } else if (line.startsWith('- ')) {
          if (listType !== 'ul') flushList();
          listType = 'ul';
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
