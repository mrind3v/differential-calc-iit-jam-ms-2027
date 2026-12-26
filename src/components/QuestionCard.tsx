import React, { useEffect, useRef, useState } from 'react';
import {
  Calculator,
  CheckCircle2,
  ChevronLeft,
  ChevronRight,
  Clock,
  Flag,
  Lightbulb,
  RotateCcw,
  XCircle,
} from 'lucide-react';
import type {
  AttemptRecord,
  OptionKey,
  PatternMeta,
  Problem,
  UserResponse,
} from '../types/trainer';
import {
  formatAnswerSummary,
  formatScore,
  isResponseAnswered,
} from '../utils/grading';
import { MathText } from './MathText';
import { VirtualCalculator } from './VirtualCalculator';

interface QuestionCardProps {
  problem: Problem;
  pattern: PatternMeta;
  response: UserResponse;
  onChangeResponse: (next: UserResponse) => void;
  attempt?: AttemptRecord;
  negativeMarking: boolean;
  isFlagged: boolean;
  onToggleFlag: () => void;
  onCheckAnswer?: () => void;
  onClearResponse?: () => void;
  onOpenSolution?: () => void;
  onPrev?: () => void;
  onNext?: () => void;
  hasPrev?: boolean;
  hasNext?: boolean;
  /** When true (during active Timed Mock), hides instant feedback & solution button */
  examMode?: boolean;
  displayNumber?: number;
  /** Increment to toggle the NAT virtual calculator via keyboard shortcut */
  calcToggleSignal?: number;
}

export const QuestionCard: React.FC<QuestionCardProps> = ({
  problem,
  pattern,
  response,
  onChangeResponse,
  attempt,
  negativeMarking,
  isFlagged,
  onToggleFlag,
  onCheckAnswer,
  onClearResponse,
  onOpenSolution,
  onPrev,
  onNext,
  hasPrev = false,
  hasNext = false,
  examMode = false,
  displayNumber,
  calcToggleSignal,
}) => {
  const [showCalc, setShowCalc] = useState(false);
  const lastCalcSignalRef = useRef(calcToggleSignal);

  useEffect(() => {
    if (calcToggleSignal === lastCalcSignalRef.current) return;
    lastCalcSignalRef.current = calcToggleSignal;
    if (problem.format === 'NAT') {
      setShowCalc((s) => !s);
    }
  }, [calcToggleSignal, problem.format]);

  const revealed = !examMode && Boolean(attempt);
  const diffClass =
    problem.difficulty === 'Core'
      ? 'badge-core'
      : problem.difficulty === 'Trap-Heavy'
        ? 'badge-trap'
        : 'badge-standard';

  const handleMcqChange = (key: OptionKey) => {
    onChangeResponse({ type: 'MCQ', value: key });
  };

  const handleMsqToggle = (key: OptionKey) => {
    if (response.type !== 'MSQ') return;
    const exists = response.value.includes(key);
    const next = exists
      ? response.value.filter((k) => k !== key)
      : [...response.value, key].sort();
    onChangeResponse({ type: 'MSQ', value: next });
  };

  const getOptionClass = (key: OptionKey): string => {
    const classes = ['option-label'];
    if (problem.format === 'MCQ') classes.push('is-radio');

    const selected =
      response.type === 'MCQ'
        ? response.value === key
        : response.type === 'MSQ'
          ? response.value.includes(key)
          : false;

    if (selected) classes.push('is-selected');

    if (revealed && attempt) {
      const correctKeys =
        problem.answer.type === 'MCQ'
          ? [problem.answer.correct]
          : problem.answer.type === 'MSQ'
            ? problem.answer.correct
            : [];
      const isRightOpt = correctKeys.includes(key);
      if (isRightOpt) classes.push('is-correct-choice');
      else if (selected && !isRightOpt) classes.push('is-wrong-choice');
    }

    return classes.join(' ');
  };

  return (
    <article className="card question-card" aria-label={`Question ${displayNumber ?? problem.number}`}>
      <div className="q-meta-bar">
        <div className="q-badges">
          <span className="q-num">Q{displayNumber ?? problem.number}</span>
          {!examMode && (
            <span className="badge badge-pattern" title={pattern.title}>
              {problem.patternId}
              {pattern.underRepresented ? ' ★' : ''}
            </span>
          )}
          <span className="badge badge-format">{problem.format}</span>
          {!examMode && (
            <span className={`badge ${diffClass}`}>{problem.difficulty}</span>
          )}
          {!examMode && problem.isHybridTwist && (
            <span className="badge badge-hybrid">Hybrid / Twist</span>
          )}
        </div>

        <div className="q-marks">
          <span title="Marks for correct / penalty for wrong">
            +{problem.marks}M
            {problem.format === 'MCQ' && negativeMarking
              ? ` / −${problem.marks === 1 ? '⅓' : '⅔'}`
              : ' / 0'}
          </span>
          <span style={{ display: 'inline-flex', alignItems: 'center', gap: '0.2rem' }}>
            <Clock size={13} aria-hidden="true" />
            {problem.targetTimeMin}m
          </span>
        </div>
      </div>

      <div className="q-statement">
        <MathText text={problem.statement} />
      </div>

      {problem.format === 'MCQ' && (
        <fieldset className="options-fieldset">
          <legend className="sr-only">Choose one option for Q{problem.number}</legend>
          {problem.options.map((opt) => (
            <label key={opt.key} className={getOptionClass(opt.key)}>
              <input
                type="radio"
                name={`q-${problem.id}-${examMode ? 'mock' : 'practice'}`}
                value={opt.key}
                checked={response.type === 'MCQ' && response.value === opt.key}
                onChange={() => handleMcqChange(opt.key)}
              />
              <span className="option-key">({opt.key})</span>
              <span className="option-body">
                <MathText text={opt.text} inline />
              </span>
            </label>
          ))}
        </fieldset>
      )}

      {problem.format === 'MSQ' && (
        <fieldset className="options-fieldset">
          <legend
            style={{
              fontSize: '0.78rem',
              fontWeight: 600,
              color: 'var(--text-muted)',
              marginBlockEnd: '0.35rem',
            }}
          >
            MSQ — Select one or more options (no negative marking, no partial credit)
          </legend>
          {problem.options.map((opt) => (
            <label key={opt.key} className={getOptionClass(opt.key)}>
              <input
                type="checkbox"
                checked={response.type === 'MSQ' && response.value.includes(opt.key)}
                onChange={() => handleMsqToggle(opt.key)}
              />
              <span className="option-key">({opt.key})</span>
              <span className="option-body">
                <MathText text={opt.text} inline />
              </span>
            </label>
          ))}
        </fieldset>
      )}

      {problem.format === 'NAT' && problem.answer.type === 'NAT' && (
        <div className="nat-box">
          <label htmlFor={`nat-${problem.id}`} className="filter-label" style={{ fontSize: '0.82rem' }}>
            Numerical Answer ({problem.answer.roundingNote})
          </label>
          <div className="nat-row">
            <input
              id={`nat-${problem.id}`}
              type="text"
              inputMode="decimal"
              className={`nat-input ${
                revealed && attempt
                  ? attempt.isCorrect
                    ? 'is-correct-choice'
                    : 'is-wrong-choice'
                  : ''
              }`}
              placeholder="Enter numeric value (e.g. -0.5, 5.33)"
              value={response.type === 'NAT' ? response.value : ''}
              onChange={(e) => onChangeResponse({ type: 'NAT', value: e.target.value })}
              onKeyDown={(e) => {
                if (e.key === 'Enter' && !examMode && onCheckAnswer && isResponseAnswered(response)) {
                  onCheckAnswer();
                }
              }}
            />
            <button
              type="button"
              className="btn btn-secondary"
              onClick={() => setShowCalc((s) => !s)}
              aria-expanded={showCalc}
              title="Toggle Virtual Calculator (V)"
            >
              <Calculator size={15} aria-hidden="true" />
              {showCalc ? 'Hide Calc' : 'Virtual Calc'}
              <kbd className="kbd-hint">V</kbd>
            </button>
          </div>
          <span className="nat-hint">
            No negative marking on NAT.
            {problem.answer.min !== problem.answer.max
              ? ' Rounded values are graded against a JAM-style tolerance window.'
              : ' Exact numeric match required.'}
          </span>
          {showCalc && (
            <VirtualCalculator
              onInsertResult={(val) => onChangeResponse({ type: 'NAT', value: val })}
              onClose={() => setShowCalc(false)}
            />
          )}
        </div>
      )}

      {revealed && attempt && (
        <div
          className={`feedback-banner ${attempt.isCorrect ? 'is-correct' : 'is-incorrect'}`}
          role="status"
          aria-live="polite"
        >
          <div>
            <div className="feedback-title">
              {attempt.isCorrect ? (
                <>
                  <CheckCircle2 size={18} aria-hidden="true" />
                  Correct! (+{formatScore(attempt.scoreAwarded)}M)
                </>
              ) : (
                <>
                  <XCircle size={18} aria-hidden="true" />
                  Incorrect ({formatScore(attempt.scoreAwarded)}M)
                </>
              )}
            </div>
            <div className="feedback-meta">
              Answer: <strong>{formatAnswerSummary(problem)}</strong>
            </div>
          </div>
          {onOpenSolution && (
            <button type="button" className="btn btn-secondary" onClick={onOpenSolution}>
              <Lightbulb size={15} aria-hidden="true" />
              Open Solution & Trap
            </button>
          )}
        </div>
      )}

      <div className="q-actions">
        <div className="btn-row">
          {!examMode && onCheckAnswer && (
            <button
              type="button"
              className="btn btn-primary"
              disabled={!isResponseAnswered(response)}
              onClick={onCheckAnswer}
              title="Check Answer (Enter)"
            >
              Check Answer
              <kbd className="kbd-hint is-primary">↵</kbd>
            </button>
          )}
          {onClearResponse && isResponseAnswered(response) && (
            <button
              type="button"
              className="btn btn-ghost"
              onClick={onClearResponse}
              title="Clear response (X)"
            >
              <RotateCcw size={15} aria-hidden="true" />
              Clear
            </button>
          )}
          <button
            type="button"
            className={`btn btn-secondary btn-flag ${isFlagged ? 'is-flagged' : ''}`}
            onClick={onToggleFlag}
            title="Flag / unflag question (F)"
          >
            <Flag size={14} aria-hidden="true" />
            {isFlagged ? 'Flagged' : 'Flag'}
            <kbd className="kbd-hint">F</kbd>
          </button>
          {!examMode && onOpenSolution && (
            <button
              type="button"
              className="btn btn-secondary"
              onClick={onOpenSolution}
              title="Open / close Solution Drawer (S)"
            >
              <Lightbulb size={15} aria-hidden="true" />
              Solution Drawer
              <kbd className="kbd-hint">S</kbd>
            </button>
          )}
        </div>

        <div className="btn-row">
          {onPrev && (
            <button
              type="button"
              className="btn btn-secondary"
              disabled={!hasPrev}
              onClick={onPrev}
              title="Previous question (P or ←)"
            >
              <ChevronLeft size={16} aria-hidden="true" />
              Prev
              <kbd className="kbd-hint">P</kbd>
            </button>
          )}
          {onNext && (
            <button
              type="button"
              className="btn btn-secondary"
              disabled={!hasNext}
              onClick={onNext}
              title="Next question (N or →)"
            >
              Next
              <kbd className="kbd-hint">N</kbd>
              <ChevronRight size={16} aria-hidden="true" />
            </button>
          )}
        </div>
      </div>
    </article>
  );
};
