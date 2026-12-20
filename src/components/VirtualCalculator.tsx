import React, { useState } from 'react';
import { CornerDownLeft, Delete, X } from 'lucide-react';

interface VirtualCalculatorProps {
  onInsertResult?: (val: string) => void;
  onClose?: () => void;
}

/**
 * Safe JAM-style scientific calculator using a restricted math evaluator
 * (strictly whitelisted tokens — no arbitrary JS execution).
 */
function evaluateSafeExpr(raw: string): string {
  const cleaned = raw
    .replace(/×/g, '*')
    .replace(/÷/g, '/')
    .replace(/π/g, 'Math.PI')
    .replace(/(?<![a-zA-Z0-9_])e(?![a-zA-Z0-9_])/g, 'Math.E')
    .replace(/√\(/g, 'Math.sqrt(')
    .replace(/ln\(/g, 'Math.log(')
    .replace(/log\(/g, 'Math.log10(')
    .replace(/exp\(/g, 'Math.exp(')
    .replace(/sin\(/g, 'Math.sin(')
    .replace(/cos\(/g, 'Math.cos(')
    .replace(/tan\(/g, 'Math.tan(')
    .replace(/abs\(/g, 'Math.abs(')
    .replace(/\^/g, '**');

  // Verify only safe characters remain after replacing allowed Math.* identifiers
  const stripped = cleaned.replace(
    /Math\.(PI|E|sqrt|log|log10|exp|sin|cos|tan|abs)/g,
    ''
  );
  if (!/^[0-9+\-*/().\s]*$/.test(stripped) || !cleaned.trim()) {
    return 'Error';
  }
  try {
    // eslint-disable-next-line no-new-func
    const fn = new Function(`"use strict"; return (${cleaned});`);
    const result = fn() as unknown;
    if (typeof result !== 'number' || !Number.isFinite(result)) return 'Error';
    return Number(result.toPrecision(10)).toString();
  } catch {
    return 'Error';
  }
}

export const VirtualCalculator: React.FC<VirtualCalculatorProps> = ({
  onInsertResult,
  onClose,
}) => {
  const [expr, setExpr] = useState('');
  const [result, setResult] = useState('0');

  const append = (tok: string) => setExpr((prev) => prev + tok);
  const clear = () => {
    setExpr('');
    setResult('0');
  };
  const back = () => setExpr((prev) => prev.slice(0, -1));
  const compute = () => {
    const val = evaluateSafeExpr(expr);
    setResult(val);
  };

  const keys: Array<{ label: string; tok?: string; action?: () => void; cls?: string }> = [
    { label: 'sin', tok: 'sin(', cls: 'is-op' },
    { label: 'cos', tok: 'cos(', cls: 'is-op' },
    { label: 'tan', tok: 'tan(', cls: 'is-op' },
    { label: 'ln', tok: 'ln(', cls: 'is-op' },
    { label: 'C', action: clear, cls: 'is-op' },
    { label: 'e^x', tok: 'exp(', cls: 'is-op' },
    { label: '√', tok: '√(', cls: 'is-op' },
    { label: 'x^y', tok: '^', cls: 'is-op' },
    { label: '(', tok: '(' },
    { label: ')', tok: ')' },
    { label: '7', tok: '7' },
    { label: '8', tok: '8' },
    { label: '9', tok: '9' },
    { label: '÷', tok: '÷', cls: 'is-op' },
    { label: 'π', tok: 'π', cls: 'is-op' },
    { label: '4', tok: '4' },
    { label: '5', tok: '5' },
    { label: '6', tok: '6' },
    { label: '×', tok: '×', cls: 'is-op' },
    { label: 'e', tok: 'e', cls: 'is-op' },
    { label: '1', tok: '1' },
    { label: '2', tok: '2' },
    { label: '3', tok: '3' },
    { label: '-', tok: '-', cls: 'is-op' },
    { label: '⌫', action: back },
    { label: '0', tok: '0' },
    { label: '.', tok: '.' },
    { label: 'abs', tok: 'abs(', cls: 'is-op' },
    { label: '+', tok: '+', cls: 'is-op' },
    { label: '=', action: compute, cls: 'is-eq' },
  ];

  return (
    <div className="calc-panel" role="region" aria-label="Virtual scientific calculator">
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
        <span style={{ fontSize: '0.74rem', fontWeight: 700, color: 'var(--text-secondary)' }}>
          Virtual Calculator (rad)
        </span>
        {onClose && (
          <button
            type="button"
            className="btn-ghost"
            style={{ padding: '0.15rem', border: 0, borderRadius: '0.25rem', cursor: 'pointer' }}
            aria-label="Close calculator"
            onClick={onClose}
          >
            <X size={14} />
          </button>
        )}
      </div>

      <div className="calc-display">
        <div className="calc-expr">{expr || ' '}</div>
        <div className="calc-val">{result}</div>
      </div>

      <div className="calc-grid">
        {keys.map((k) => (
          <button
            key={k.label}
            type="button"
            className={`calc-key ${k.cls ?? ''}`}
            onClick={() => (k.action ? k.action() : append(k.tok ?? k.label))}
          >
            {k.label === '⌫' ? <Delete size={13} style={{ marginInline: 'auto' }} /> : k.label}
          </button>
        ))}
      </div>

      {onInsertResult && result !== 'Error' && result !== '0' && (
        <button
          type="button"
          className="btn btn-secondary"
          style={{ padding: '0.36rem 0.65rem', fontSize: '0.76rem' }}
          onClick={() => onInsertResult(result)}
        >
          <CornerDownLeft size={13} />
          Copy {result} to NAT input
        </button>
      )}
    </div>
  );
};
