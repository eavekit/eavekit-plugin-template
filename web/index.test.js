import assert from 'node:assert/strict'
import { register } from 'node:module'
import { test } from 'node:test'

// 检查时不装 eavekit-web，给最小的替身。认不认得由框架那边拿真的再查一遍
const stub = 'data:text/javascript,' + encodeURIComponent('export const definePlugin = x => x')
register('data:text/javascript,' + encodeURIComponent(`export const resolve = (name, at, next) => name === 'eavekit-web' ? { url: ${JSON.stringify(stub)}, shortCircuit: true } : next(name, at)`))
const { createExample, examplePlugin } = await import('./index.js')

test('报名字、版本和菜单', () => {
  assert.deepEqual(examplePlugin({ blocks: [{ path: '/example' }] }), { name: 'example', protocol: '0.1', blocks: [{ path: '/example' }] })
})
test('写的内容放在请求体里', async () => {
  const asked = [], host = { api: { get: async () => ({ rows: [1] }), post: async (...sent) => asked.push(sent) } }
  const it = createExample(host)
  await it.add('a&b')
  assert.deepEqual([await it.list(), asked], [[1], [['/example', { text: 'a&b' }]]])
})
