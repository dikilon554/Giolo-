import { atom, read, update } from 'claude-code'
import type { Register, SessionContextUsage, SessionRateLimit } from 'claude-code'

import type { Level, Usage } from '../types'

const usage = atom({ plugin: 'usage-band', key: 'usage' } as const, null)
const isHidden = atom({ plugin: 'usage-band', key: 'isHidden' } as const, false)

const color = (p: number) => (p >= 80 ? '#e5484d' : p >= 50 ? '#f5b800' : '#3b82f6')

const resetText = (iso?: string) => {
  if (!iso) return undefined
  const ms = Date.parse(iso) - Date.now()
  if (!(ms > 0)) return undefined
  const h = Math.floor(ms / 3600000)
  const m = Math.floor((ms % 3600000) / 60000)
  return h >= 24 ? `${Math.floor(h / 24)} дн ${h % 24} ч` : h > 0 ? `${h} ч ${m} мин` : `${m} мин`
}

const line = (u: Usage) => u.levels.map(l => `${Math.round(l.percent) >= 80 ? '🔴' : Math.round(l.percent) >= 50 ? '🟡' : '🔵'} ${l.label} ${Math.round(l.percent)}%`).join('  ')

const build = (context: SessionContextUsage, rateLimits: readonly SessionRateLimit[]): Usage => {
  const levels: Level[] = []
  if (context.percent !== undefined) levels.push({ label: 'Чат', percent: context.percent })
  for (const r of rateLimits) {
    const label = r.kind === 'five_hour' ? '5 часов' : r.kind === 'seven_day' ? 'Неделя' : r.kind
    levels.push({ label, percent: r.percentUsed, resets: resetText(r.resetsAt) })
  }
  return { levels }
}

export const register: Register = on => {
  on('session.start', async ($, e, next) => {
    const result = await next(e)
    await $.command.register({ name: 'usage-band', description: 'Сколько использовано: чат, 5 часов, неделя' })
    try {
      const u = await $.session.usage()
      await update($, usage, () => build(u.context, u.rateLimits))
    } catch {}
    return result
  })

  on('session.measure', async ($, e, next) => {
    const built = build(e.context, e.rateLimits)
    await update($, usage, () => built)
    if (built.levels.length) $.ui.status(line(built))
    const ctx = e.context.percent ?? 0
    if (e.changed.includes('context') && ctx >= 85) $.ui.toast(`Чат заполнен на ${ctx}%`)
    return next(e)
  })

  on('command.run', { command: 'usage-band' }, async ($, e, next) => {
    if ((e.args ?? '').trim() === 'скрыть') { await update($, isHidden, () => true); return { text: 'Плашка скрыта' } }
    await update($, isHidden, () => false)
    let u = await read($, usage)
    try { const x = await $.session.usage(); u = build(x.context, x.rateLimits) } catch {}
    return { text: u && u.levels.length ? line(u) + (u.levels.map(l => l.resets ? `\n${l.label}: сброс через ${l.resets}` : '').join('')) : 'Цифр пока нет — придут после ответа Claude' }
  })

  on('ui.render', { component: 'AbovePrompt' }, async ($, e, next) => {
    const u = await read($, usage)
    if (e.props.hasSurvey || u === null || u.levels.length === 0 || (await read($, isHidden))) return next(e)

    const { Box, Text } = $.ui.resolve(e)
    const isTerminal = e.surface === 'terminal'

    return (
      <Box flexDirection="column" gap="xs">
        {u.levels.map(l => (
          <Box key={l.label} flexDirection="column" gap="xs">
            <Box flexDirection="row" gap="sm">
              <Text bold color={color(l.percent)}>●</Text>
              <Text>{l.label}: {Math.round(l.percent)}%</Text>
              {l.resets ? <Text dimColor>сброс через {l.resets}</Text> : null}
            </Box>
            <Box width="100%" height={isTerminal ? 1 : 0.3} backgroundColor={isTerminal ? 'userMessageBackground' : 'promptBorder'}>
              <Box width={`${Math.max(1, Math.min(100, Math.round(l.percent)))}%`} height={isTerminal ? 1 : 0.3} backgroundColor={color(l.percent)} />
            </Box>
          </Box>
        ))}
      </Box>
    )
  })
}
