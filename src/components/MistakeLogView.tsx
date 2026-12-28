import React, { useMemo, useRef, useState } from 'react';
import {
  CheckCircle2,
  Download,
  ExternalLink,
  NotebookPen,
  Trash2,
  Upload,
} from 'lucide-react';
import type { MistakeCategory, MistakeEntry, UnitDataset } from '../types/trainer';
import { exportMistakesCsv, exportMistakesJson } from '../utils/storage';
import { MathText } from './MathText';

interface MistakeLogViewProps {
  unit: UnitDataset;
  mistakes: MistakeEntry[];
  onToggleResolved: (id: string) => void;
  onDeleteMistake: (id: string) => void;
  onJumpToProblem: (problemId: string) => void;
  onImportMistakes: (entries: MistakeEntry[]) => void;
}

export const MistakeLogView: React.FC<MistakeLogViewProps> = ({
  unit,
  mistakes,
  onToggleResolved,
  onDeleteMistake,
  onJumpToProblem,
  onImportMistakes,
}) => {
  const [catFilter, setCatFilter] = useState<'ALL' | MistakeCategory>('ALL');
  const [patFilter, setPatFilter] = useState<string>('ALL');
  const [showResolved, setShowResolved] = useState(true);
  const [importStatus, setImportStatus] = useState('');
  const fileRef = useRef<HTMLInputElement>(null);

  const problemNumberById = useMemo(
    () => new Map(unit.problems.map((p) => [p.id, p.number])),
    [unit.problems]
  );

  const unitMistakes = useMemo(
    () => mistakes.filter((m) => m.unitId === unit.id && problemNumberById.has(m.problemId)),
    [mistakes, unit.id, problemNumberById]
  );

  const filtered = useMemo(
    () =>
      unitMistakes.filter((m) => {
        if (!showResolved && m.resolved) return false;
        if (catFilter !== 'ALL' && m.category !== catFilter) return false;
        if (patFilter !== 'ALL' && m.patternId !== patFilter) return false;
        return true;
      }),
    [unitMistakes, showResolved, catFilter, patFilter]
  );

  const handleImportFile = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;
    try {
      const text = await file.text();
      const parsed = JSON.parse(text) as { mistakes?: MistakeEntry[] } | MistakeEntry[];
      const list = Array.isArray(parsed) ? parsed : parsed.mistakes;
      if (!Array.isArray(list)) {
        setImportStatus('Invalid JSON format.');
        return;
      }
      onImportMistakes(list);
      setImportStatus(`Imported ${list.length} entries.`);
    } catch {
      setImportStatus('Could not parse JSON file.');
    } finally {
      e.target.value = '';
    }
  };

  return (
    <div className="stack-lg">
      <div className="section-header">
        <div>
          <h2>Persistent Mistake Log ({unitMistakes.length})</h2>
          <span style={{ fontSize: '0.82rem', color: 'var(--text-muted)' }}>
            Stored locally in your browser. Wrong answers are auto-logged; export JSON or CSV before switching devices.
          </span>
        </div>
        <div className="btn-row">
          <button
            type="button"
            className="btn btn-secondary"
            disabled={mistakes.length === 0}
            onClick={() => exportMistakesCsv(mistakes)}
          >
            <Download size={14} aria-hidden="true" />
            Export CSV
          </button>
          <button
            type="button"
            className="btn btn-secondary"
            disabled={mistakes.length === 0}
            onClick={() => exportMistakesJson(mistakes)}
          >
            <Download size={14} aria-hidden="true" />
            Export JSON
          </button>
          <button
            type="button"
            className="btn btn-secondary"
            onClick={() => fileRef.current?.click()}
          >
            <Upload size={14} aria-hidden="true" />
            Import JSON
          </button>
          <input
            ref={fileRef}
            type="file"
            accept="application/json,.json"
            className="sr-only"
            onChange={handleImportFile}
          />
        </div>
      </div>

      {importStatus && (
        <div style={{ fontSize: '0.82rem', color: 'var(--info)', fontWeight: 600 }}>
          {importStatus}
        </div>
      )}

      <div className="card" style={{ padding: '0.9rem 1.1rem', display: 'flex', flexWrap: 'wrap', gap: '0.75rem 1rem', alignItems: 'center' }}>
        <select
          aria-label="Filter by category"
          className="filter-select"
          style={{ inlineSize: 'auto' }}
          value={catFilter}
          onChange={(e) => setCatFilter(e.target.value as 'ALL' | MistakeCategory)}
        >
          <option value="ALL">All Categories</option>
          <option value="Trap / Edge Case">Trap / Edge Case</option>
          <option value="Boundary / Domain">Boundary / Domain</option>
          <option value="Concept Gap">Concept Gap</option>
          <option value="Sign / Algebra Slip">Sign / Algebra Slip</option>
          <option value="Misread Prompt">Misread Prompt</option>
          <option value="Time Pressure">Time Pressure</option>
        </select>

        <select
          aria-label="Filter by pattern"
          className="filter-select"
          style={{ inlineSize: 'auto' }}
          value={patFilter}
          onChange={(e) => setPatFilter(e.target.value)}
        >
          <option value="ALL">All Patterns</option>
          {unit.patterns.map((p) => (
            <option key={p.id} value={p.id}>
              {p.id}
            </option>
          ))}
        </select>

        <label style={{ display: 'inline-flex', alignItems: 'center', gap: '0.4rem', fontSize: '0.82rem', cursor: 'pointer' }}>
          <input
            type="checkbox"
            checked={showResolved}
            onChange={(e) => setShowResolved(e.target.checked)}
          />
          Show resolved
        </label>
      </div>

      {filtered.length === 0 ? (
        <div className="card empty-state">
          <NotebookPen size={32} color="var(--text-muted)" aria-hidden="true" />
          <h3>No matching mistake log entries</h3>
          <p style={{ margin: 0, fontSize: '0.88rem' }}>
            {unitMistakes.length === 0
              ? 'Any question you miss or save from the Solution Drawer will appear here automatically.'
              : 'Try adjusting the category, pattern, or resolved filter.'}
          </p>
        </div>
      ) : (
        <div tabIndex={0} role="region" aria-label="Mistake log table" className="table-wrapper">
          <table className="data-table">
            <thead>
              <tr>
                <th>Question</th>
                <th>Pattern</th>
                <th>Category</th>
                <th>Revision Note</th>
                <th>Status</th>
                <th>Actions</th>
              </tr>
            </thead>
            <tbody>
              {filtered.map((m) => (
                <tr key={m.id}>
                  <th>Q{problemNumberById.get(m.problemId) ?? m.problemNumber}</th>
                  <td data-label="Pattern">
                    <span className="badge badge-pattern">{m.patternId}</span>
                  </td>
                  <td data-label="Category">{m.category}</td>
                  <td data-label="Note" style={{ maxInlineSize: '400px' }}>
                    <MathText text={m.note} />
                  </td>
                  <td data-label="Status">
                    <span
                      className={`badge ${m.resolved ? 'badge-core' : 'badge-trap'}`}
                    >
                      {m.resolved ? 'Resolved' : 'Open'}
                    </span>
                  </td>
                  <td data-label="Actions">
                    <div className="btn-row">
                      <button
                        type="button"
                        className="btn btn-secondary"
                        style={{ padding: '0.26rem 0.55rem', fontSize: '0.75rem' }}
                        onClick={() => onJumpToProblem(m.problemId)}
                      >
                        <ExternalLink size={12} aria-hidden="true" />
                        Open
                      </button>
                      <button
                        type="button"
                        className="btn btn-ghost"
                        style={{ padding: '0.26rem 0.5rem' }}
                        title={m.resolved ? 'Mark open' : 'Mark resolved'}
                        onClick={() => onToggleResolved(m.id)}
                      >
                        <CheckCircle2
                          size={15}
                          color={m.resolved ? 'var(--success)' : 'var(--text-muted)'}
                        />
                      </button>
                      <button
                        type="button"
                        className="btn btn-ghost"
                        style={{ padding: '0.26rem 0.5rem' }}
                        title="Delete entry"
                        onClick={() => onDeleteMistake(m.id)}
                      >
                        <Trash2 size={15} color="var(--danger)" />
                      </button>
                    </div>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
};
