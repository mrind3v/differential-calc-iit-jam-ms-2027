import React from 'react';
import type {
  AttemptRecord,
  DifficultyLevel,
  FilterState,
  Problem,
  QuestionFormat,
  UnitDataset,
} from '../types/trainer';

interface FilterSidebarProps {
  unit: UnitDataset;
  filters: FilterState;
  onChangeFilters: (next: FilterState) => void;
  onResetFilters: () => void;
  filteredProblems: Problem[];
  currentProblemId: string | null;
  onSelectProblem: (problemId: string) => void;
  attempts: Record<string, AttemptRecord>;
  flaggedSet: Set<string>;
}

function plainPatternTitle(raw: string): string {
  return raw
    .replace(/\\mathbb\{R\}/g, 'ℝ')
    .replace(/\\mathbb\{Q\}\^c/g, 'ℚᶜ')
    .replace(/\\mathbb\{Q\}/g, 'ℚ')
    .replace(/\\infty/g, '∞')
    .replace(/\\times/g, '×')
    .replace(/\\neq/g, '≠')
    .replace(/\\ne/g, '≠')
    .replace(/\\theta/g, 'θ')
    .replace(/\\Delta/g, 'Δ')
    .replace(/\\sqrt\{([^}]+)\}/g, '√($1)')
    .replace(/\\frac\{([^}]+)\}\{([^}]+)\}/g, '($1)/($2)')
    .replace(/\\to/g, '→')
    .replace(/\$/g, '')
    .replace(/\s+/g, ' ')
    .trim();
}

export const FilterSidebar: React.FC<FilterSidebarProps> = ({
  unit,
  filters,
  onChangeFilters,
  onResetFilters,
  filteredProblems,
  currentProblemId,
  onSelectProblem,
  attempts,
  flaggedSet,
}) => {
  const attemptedCount = unit.problems.filter((p) => attempts[p.id]).length;
  const correctCount = unit.problems.filter((p) => attempts[p.id]?.isCorrect).length;

  const update = <K extends keyof FilterState>(key: K, val: FilterState[K]) => {
    onChangeFilters({ ...filters, [key]: val });
  };

  const hasActiveFilters =
    filters.patternId !== 'ALL' ||
    filters.format !== 'ALL' ||
    filters.difficulty !== 'ALL' ||
    filters.status !== 'ALL' ||
    filters.hybridOnly ||
    filters.underRepOnly ||
    filters.search.trim() !== '';

  return (
    <aside className="card sidebar" aria-label="Filters and question palette">
      <div className="sidebar-header">
        <h2 className="sidebar-title">Filters</h2>
        {hasActiveFilters && (
          <button type="button" className="link-btn" onClick={onResetFilters}>
            Reset
          </button>
        )}
      </div>

      <div className="filter-group">
        <label htmlFor="filter-search" className="filter-label">
          Search (Q#, keyword, pattern)
        </label>
        <input
          id="filter-search"
          type="search"
          className="filter-input"
          placeholder="e.g. Rolle, Hessian, Q35..."
          value={filters.search}
          onChange={(e) => update('search', e.target.value)}
        />
      </div>

      <div className="filter-group">
        <label htmlFor="filter-pattern" className="filter-label">
          Pattern ({unit.patterns.length})
        </label>
        <select
          id="filter-pattern"
          className="filter-select"
          value={filters.patternId}
          onChange={(e) => update('patternId', e.target.value)}
        >
          <option value="ALL">All Patterns</option>
          {unit.patterns.map((pat) => {
            const label = plainPatternTitle(pat.title);
            return (
              <option key={pat.id} value={pat.id}>
                {pat.id}: {label.slice(0, 38)}
                {label.length > 38 ? '…' : ''}
                {pat.underRepresented ? ' ★' : ''}
              </option>
            );
          })}
        </select>
      </div>

      <div className="filter-row-2">
        <div className="filter-group">
          <label htmlFor="filter-format" className="filter-label">
            Format
          </label>
          <select
            id="filter-format"
            className="filter-select"
            value={filters.format}
            onChange={(e) => update('format', e.target.value as 'ALL' | QuestionFormat)}
          >
            <option value="ALL">All</option>
            <option value="MCQ">MCQ</option>
            <option value="MSQ">MSQ</option>
            <option value="NAT">NAT</option>
          </select>
        </div>
        <div className="filter-group">
          <label htmlFor="filter-difficulty" className="filter-label">
            Difficulty
          </label>
          <select
            id="filter-difficulty"
            className="filter-select"
            value={filters.difficulty}
            onChange={(e) => update('difficulty', e.target.value as 'ALL' | DifficultyLevel)}
          >
            <option value="ALL">All</option>
            <option value="Core">Core</option>
            <option value="Exam-Standard">Exam-Std</option>
            <option value="Trap-Heavy">Trap-Heavy</option>
          </select>
        </div>
      </div>

      <div className="filter-group">
        <label htmlFor="filter-status" className="filter-label">
          Status
        </label>
        <select
          id="filter-status"
          className="filter-select"
          value={filters.status}
          onChange={(e) =>
            update('status', e.target.value as FilterState['status'])
          }
        >
          <option value="ALL">All Questions</option>
          <option value="UNATTEMPTED">Unattempted</option>
          <option value="CORRECT">Correct</option>
          <option value="INCORRECT">Incorrect</option>
          <option value="FLAGGED">Flagged for Review</option>
        </select>
      </div>

      <div className="filter-checks">
        <label>
          <input
            type="checkbox"
            checked={filters.hybridOnly}
            onChange={(e) => update('hybridOnly', e.target.checked)}
          />
          <span>Hybrid / Twist</span>
        </label>
        <label>
          <input
            type="checkbox"
            checked={filters.underRepOnly}
            onChange={(e) => update('underRepOnly', e.target.checked)}
          />
          <span>★ Syllabus Gaps</span>
        </label>
      </div>

      <hr style={{ border: 0, borderBlockStart: '1px solid var(--border-subtle)', margin: '0.1rem 0' }} />

      <div className="palette-meta">
        <span>Showing {filteredProblems.length} / {unit.problems.length}</span>
        <span>{correctCount}/{attemptedCount} right</span>
      </div>

      <div className="palette-grid" role="navigation" aria-label="Question palette">
        {filteredProblems.map((prob) => {
          const att = attempts[prob.id];
          const isFlagged = flaggedSet.has(prob.id);
          const isCurrent = prob.id === currentProblemId;
          const classes = ['palette-btn'];
          if (isCurrent) classes.push('is-current');
          if (att) classes.push(att.isCorrect ? 'is-correct' : 'is-incorrect');
          if (isFlagged) classes.push('is-flagged');

          return (
            <button
              key={prob.id}
              type="button"
              className={classes.join(' ')}
              aria-current={isCurrent ? 'true' : undefined}
              title={`Q${prob.number} · ${prob.patternId} · ${prob.format} · ${prob.difficulty}`}
              onClick={() => onSelectProblem(prob.id)}
            >
              {prob.number}
            </button>
          );
        })}
      </div>

      <div className="legend-row">
        <span><span className="legend-dot" style={{ background: 'var(--success)' }} />Correct</span>
        <span><span className="legend-dot" style={{ background: 'var(--danger)' }} />Wrong</span>
        <span><span className="legend-dot" style={{ background: 'var(--warning)' }} />Flagged</span>
      </div>
    </aside>
  );
};
