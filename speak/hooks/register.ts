import type { Register } from 'claude-code'

const TOOL = 'mcp__speak__play'
const MODAL_URL = /^https:\/\/[a-z0-9.-]+\.modal\.host\//

const DESCRIPTION = `Plays a finished speech clip aloud to the user and returns when it ends. Pressing Esc stops it.
Give it a clip's "url" from the speak skill's script, or the path of a clip it saved before. A Modal link works once: the tool downloads the clip, saves it and answers with the path, which plays it again.`

// `head` is the file's first bytes, one character for each, as `atob` returns them.
function mimeOf(head: string): string | undefined {
  if (head.startsWith('RIFF')) return 'audio/wav'
  if (head.startsWith('ID3') || /^\xff[\xe0-\xff]/.test(head)) return 'audio/mpeg'
  return undefined
}

export const register: Register = on => {
  on('session.start', async ($, e, next) => {
    await $.tool.register({
      name: 'play',
      description: DESCRIPTION,
      isDeferred: false,
      inputSchema: {
        type: 'object',
        properties: {
          source: { type: 'string', description: 'A https://….modal.host/… clip link, or the absolute path of a saved MP3 or WAV clip' },
        },
        required: ['source'],
        additionalProperties: false,
      },
    })
    return next(e)
  })

  // `tool.run` stands behind the permission check, so the person's rules hold.
  on('tool.run', { tool: TOOL }, async ($, e, next) => {
    const fail = (text: string) => ({ isError: true as const, result: text, text })
    const source = String((e as { source?: unknown }).source ?? '')
    const isLink = MODAL_URL.test(source)
    if (!isLink && !source.startsWith('/')) {
      return fail('source must be a https://….modal.host/… link or the absolute path of a saved clip.')
    }

    try {
      let path = source
      if (isLink) {
        const folder = ((await $.env.get('TMPDIR')) ?? '/tmp').replace(/\/$/, '')
        path = `${folder}/speak/${await $.clock.now()}`
        const curl = await $.process.run(
          ['curl', '-fsS', '--proto', '=https', '--max-time', '60', '--create-dirs', '-o', path, source],
          { timeoutMs: 70_000 },
        )
        if (curl.exitCode !== 0) {
          return fail(`The clip did not download: ${curl.stderr.trim()}. A link works once, for 15 minutes; make a new one.`)
        }
      }

      const { base64 } = await $.fs.read(path, { as: 'bytes' })
      const mime = mimeOf(atob(base64.slice(0, 8)))
      if (!mime) return fail(`${path} is not an MP3 or WAV file.`)
      await $.audio.play({ base64, mime }, { signal: next.signal })

      const { platform } = await $.session.info()
      const text = next.signal.aborted
        ? `Stopped early. Saved at ${path}`
        : platform === 'macos'
          ? `Played on this Mac. Saved at ${path}`
          : `Handed to the app showing this session, which may not have played it. Saved at ${path}. Give the user the player link as well.`
      return { result: text, text }
    } catch (error) {
      return fail(`The clip did not play: ${error instanceof Error ? error.message : String(error)}`)
    }
  })
}
