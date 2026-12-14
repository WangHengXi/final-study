(() => {
  const timer = document.querySelector('[data-study-timer]');
  const form = document.querySelector('[data-timer-start-form]');

  if (form) {
    const mode = form.querySelector('[name="mode"]');
    const settings = form.querySelector('[data-pomodoro-settings]');
    const updateSettings = () => { settings.hidden = mode.value !== 'pomodoro'; };
    mode.addEventListener('change', updateSettings);
    updateSettings();
  }

  if (!timer) return;
  const clock = timer.querySelector('[data-timer-clock]');
  const summary = timer.querySelector('[data-timer-summary]');
  const phase = timer.querySelector('[data-timer-phase]');
  const standardActions = timer.querySelector('[data-timer-standard-actions]');
  const continueActions = timer.querySelector('[data-timer-continue-actions]');
  const startedAt = new Date(timer.dataset.phaseStartedAt).getTime();
  const mode = timer.dataset.mode;
  const phaseName = timer.dataset.phase;
  const focusSeconds = Number(timer.dataset.focusMinutes || 0) * 60;
  const breakSeconds = Number(timer.dataset.breakMinutes || 0) * 60;
  const format = (seconds) => {
    const safeSeconds = Math.max(0, Math.floor(seconds));
    const hours = String(Math.floor(safeSeconds / 3600)).padStart(2, '0');
    const minutes = String(Math.floor((safeSeconds % 3600) / 60)).padStart(2, '0');
    const remainingSeconds = String(safeSeconds % 60).padStart(2, '0');
    return `${hours}:${minutes}:${remainingSeconds}`;
  };
  const showContinuePrompt = () => {
    clock.textContent = '00:00:00';
    phase.textContent = '休息結束';
    summary.textContent = '要繼續讀書嗎？';
    standardActions.hidden = true;
    continueActions.hidden = false;
  };
  const render = () => {
    let elapsed = Math.max(0, (Date.now() - startedAt) / 1000);
    if (mode === 'count_up') {
      clock.textContent = format(Number(timer.dataset.accumulatedFocusSeconds) + elapsed);
      summary.textContent = '已讀書時間';
      return;
    }
    let currentPhase = phaseName;
    if (timer.dataset.awaitingContinue === 'true') {
      showContinuePrompt();
      return;
    }
    if (currentPhase === 'focus' && elapsed >= focusSeconds) {
      elapsed -= focusSeconds;
      currentPhase = 'break';
    }
    if (currentPhase === 'break' && elapsed >= breakSeconds) {
      showContinuePrompt();
      return;
    }
    const duration = currentPhase === 'focus' ? focusSeconds : breakSeconds;
    clock.textContent = format(duration - elapsed);
    phase.textContent = currentPhase === 'focus' ? '讀書中' : '休息中';
    summary.textContent = currentPhase === 'focus' ? '本輪讀書剩餘時間' : '現在是休息時間，好好休息一下。';
  };
  render();
  window.setInterval(render, 1000);
})();
