import type { On } from 'claude-code'
import { expect, test } from 'claude-code/testing'

const LINK = 'https://ta-01abc-8080-xyz.w.modal.host/token'
const SAVED = '/tmp/t/speak/42'
const MP3 = 'ID3 pretend clip'
const call = (source: string) => ({ tool: 'mcp__speak__play', source }) as const

function engine(on: On, platform: 'macos' | 'linux', body = MP3, curlError = '') {
  const played: unknown[] = []
  const commands: string[][] = []
  on('session.info', () => ({ value: { platform } }) as never)
  on('env.get', () => ({ value: '/tmp/t/' }))
  on('clock.now', () => ({ value: 42 }))
  on('process.run', (_, e) => {
    commands.push([...e.argv])
    return {
      value: { exitCode: curlError ? 22 : 0, stdout: '', stderr: curlError, isStdoutTruncated: false, isStderrTruncated: false },
    }
  })
  on('fs.read', () => ({ value: { base64: btoa(body) } }))
  on('audio.play', (_, e) => {
    played.push(e)
    return { value: undefined }
  })
  return { played, commands }
}

test('a Modal link is downloaded, saved and played on a Mac', async ($, on) => {
  const { played, commands } = engine(on, 'macos')
  const ran = await $.tool.call(call(LINK))
  expect(ran.text).toBe(`Played on this Mac. Saved at ${SAVED}`)
  expect(commands.length).toBe(1)
  expect(commands[0]?.slice(-3)).toEqual(['-o', SAVED, LINK])
  expect(JSON.stringify(played)).toContain('audio/mpeg')
  expect(JSON.stringify(played)).toContain(btoa(MP3))
})

test('a saved clip plays again with no download', async ($, on) => {
  const { played, commands } = engine(on, 'macos', 'RIFF pretend clip')
  const ran = await $.tool.call(call(SAVED))
  expect(ran.text).toBe(`Played on this Mac. Saved at ${SAVED}`)
  expect(JSON.stringify(played)).toContain('audio/wav')
  expect(commands).toEqual([])
})

test('off a Mac it does not claim the clip was heard', async ($, on) => {
  engine(on, 'linux')
  const ran = await $.tool.call(call(LINK))
  expect(ran.text).toContain('may not have played it')
})

test('a used link says to make a new one', async ($, on) => {
  const { played } = engine(on, 'macos', MP3, 'curl: (22) The requested URL returned error: 404')
  const ran = await $.tool.call(call(LINK))
  expect(ran.isError).toBe(true)
  expect(ran.text).toContain('make a new one')
  expect(played).toEqual([])
})

test('other hosts and files that are not clips are refused', async ($, on) => {
  const { played, commands } = engine(on, 'macos', '<html>')
  for (const source of ['https://example.com/a.mp3', 'https://evil.com/x.modal.host/', 'a.mp3', '/etc/hosts']) {
    const ran = await $.tool.call(call(source))
    expect(ran.isError).toBe(true)
  }
  expect(commands).toEqual([])
  expect(played).toEqual([])
})
