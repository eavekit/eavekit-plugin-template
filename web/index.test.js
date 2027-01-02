import assert from 'node:assert/strict'
import { register } from 'node:module'
import { test } from 'node:test'

// 检查时不装 eavekit-web，给最小的替身。认不认得由框架那边拿真的再查一遍
const code = (text) => 'data:text/javascript,' + encodeURIComponent(text)
const stubs = {
  'eavekit-web': code('export const definePlugin = x => x'),
  'eavekit-web/i18n.js': code('export const createT = (all, lang) => key => (all[lang()] ?? all["zh-CN"])[key]'),
  vue: code('export const h = (...x) => x, onMounted = () => {}, reactive = x => x')
}
register(code(`const stubs = ${JSON.stringify(stubs)}; export const resolve = (name, at, next) => stubs[name] ? { url: stubs[name], shortCircuit: true } : next(name, at)`))
const { createExample, examplePlugin } = await import('./index.js')
const { exampleBlocks } = await import('./page.js')

test('报名字、版本和菜单', () => {
  assert.deepEqual(examplePlugin({ blocks: [{ path: '/example' }] }), { name: 'example', protocol: '0.1', blocks: [{ path: '/example' }] })
})
test('页面的名字跟着语言变', () => {
  const host = {}, [block] = exampleBlocks(host)
  assert.deepEqual([block.title, block.label()], ['示例', '示例'])
  host.lang = 'en'
  assert.equal(block.label(), 'Example')
})
test('写的内容放在请求体里', async () => {
  const asked = [], host = { api: { get: async () => ({ rows: [1] }), post: async (...sent) => asked.push(sent) } }
  const it = createExample(host)
  await it.add('a&b')
  assert.deepEqual([await it.list(), asked], [[1], [['/example', { text: 'a&b' }]]])
})
