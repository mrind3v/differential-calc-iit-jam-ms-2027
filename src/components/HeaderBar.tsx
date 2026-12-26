import React from 'react';
import {
  BarChart3,
  BookOpen,
  Clock,
  Compass,
  Keyboard,
  Monitor,
  Moon,
  NotebookPen,
  Sun,
} from 'lucide-react';
import type { AppSettings, AppView, ThemePreference, UnitDataset } from '../types/trainer';

interface HeaderBarProps {
  units: UnitDataset[];
  activeUnit: UnitDataset;
  onSelectUnit: (unitId: string) => void;
  activeView: AppView;
  onChangeView: (view: AppView) => void;
  settings: AppSettings;
  onToggleNegativeMarking: () => void;
  onCycleTheme: () => void;
  onOpenShortcuts: () => void;
  unresolvedMistakeCount: number;
}

const THEME_LABEL: Record<ThemePreference, string> = {
  system: 'Theme: System',
  light: 'Theme: Light',
  dark: 'Theme: Dark',
};

export const HeaderBar: React.FC<HeaderBarProps> = ({
  units,
  activeUnit,
  onSelectUnit,
  activeView,
  onChangeView,
  settings,
  onToggleNegativeMarking,
  onCycleTheme,
  onOpenShortcuts,
  unresolvedMistakeCount,
}) => {
  const themeIcon =
    settings.theme === 'light' ? (
      <Sun size={15} aria-hidden="true" />
    ) : settings.theme === 'dark' ? (
      <Moon size={15} aria-hidden="true" />
    ) : (
      <Monitor size={15} aria-hidden="true" />
    );

  return (
    <header className="topbar">
      <div className="topbar-inner">
        <div className="brand-group">
          <div className="brand-mark" aria-hidden="true">
            ∂
          </div>
          <div>
            <h1 className="brand-title">IIT JAM MS 2027 Trainer</h1>
            <div className="brand-subtitle">
              {units.length > 1 ? (
                <select
                  aria-label="Select unit"
                  className="unit-select"
                  value={activeUnit.id}
                  onChange={(e) => onSelectUnit(e.target.value)}
                >
                  {units.map((u) => (
                    <option key={u.id} value={u.id}>
                      {u.title} ({u.problems.length} Q)
                    </option>
                  ))}
                </select>
              ) : (
                <span>
                  {activeUnit.title} · {activeUnit.problems.length} Q · {activeUnit.patterns.length} Patterns
                </span>
              )}
            </div>
          </div>
        </div>

        <nav className="nav-tabs" aria-label="Workspace views">
          <button
            type="button"
            className={`nav-tab ${activeView === 'practice' ? 'is-active' : ''}`}
            onClick={() => onChangeView('practice')}
          >
            <BookOpen size={15} aria-hidden="true" />
            Practice
          </button>
          <button
            type="button"
            className={`nav-tab ${activeView === 'mock' ? 'is-active' : ''}`}
            onClick={() => onChangeView('mock')}
          >
            <Clock size={15} aria-hidden="true" />
            Timed Mock
          </button>
          <button
            type="button"
            className={`nav-tab ${activeView === 'audit' ? 'is-active' : ''}`}
            onClick={() => onChangeView('audit')}
          >
            <Compass size={15} aria-hidden="true" />
            Pattern Audit
          </button>
          <button
            type="button"
            className={`nav-tab ${activeView === 'analytics' ? 'is-active' : ''}`}
            onClick={() => onChangeView('analytics')}
          >
            <BarChart3 size={15} aria-hidden="true" />
            Analytics
          </button>
          <button
            type="button"
            className={`nav-tab ${activeView === 'mistakes' ? 'is-active' : ''}`}
            onClick={() => onChangeView('mistakes')}
          >
            <NotebookPen size={15} aria-hidden="true" />
            Mistake Log
            {unresolvedMistakeCount > 0 && (
              <span className="tab-count" aria-label={`${unresolvedMistakeCount} unresolved`}>
                {unresolvedMistakeCount}
              </span>
            )}
          </button>
        </nav>

        <div className="topbar-controls">
          <label className="neg-toggle" title="Apply JAM MS negative marking (-1/3 on 1M MCQ, -2/3 on 2M MCQ)">
            <input
              type="checkbox"
              checked={settings.negativeMarking}
              onChange={onToggleNegativeMarking}
            />
            <span>Neg. Marking</span>
          </label>
          <button
            type="button"
            className="icon-btn"
            onClick={onOpenShortcuts}
            aria-label="Keyboard shortcuts"
            title="Keyboard shortcuts (?)"
          >
            <Keyboard size={15} aria-hidden="true" />
          </button>
          <button
            type="button"
            className="icon-btn theme-toggle"
            onClick={onCycleTheme}
            aria-label={`${THEME_LABEL[settings.theme]}. Click to switch theme.`}
            title={THEME_LABEL[settings.theme]}
          >
            {themeIcon}
          </button>
        </div>
      </div>
    </header>
  );
};
