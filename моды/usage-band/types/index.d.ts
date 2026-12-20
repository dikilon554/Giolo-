export type Level = { label: string; percent: number; resets?: string }
export type Usage = { levels: Level[] }

declare module 'claude-code' {
  interface PluginState {
    'usage-band': { usage: Usage | null; isHidden: boolean }
  }
}
