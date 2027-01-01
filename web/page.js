// 现成的一页，站点可以不用，自己写。不写模板：浏览器当场编译模板要放宽内容安全策略，所以用 h()
import { h, onMounted, reactive } from 'vue'
import { createExample } from './index.js'
import { words } from './text.js'

const LONGEST = 200 // 和后端的 store.py 一样

const page = (host) => {
  const it = createExample(host), t = words(host)
  return {
    name: 'ExamplePage',
    setup() {
      const s = reactive({ rows: null, text: '', busy: false, wrong: '', added: false })
      const run = async (what) => {
        if (s.busy) return
        Object.assign(s, { busy: true, wrong: '', added: false })
        try { await what() } catch (e) { s.wrong = e.message } // 后端已经按语言写好了
        s.busy = false
      }
      const load = async () => { s.rows = await it.list() }
      const add = async () => {
        await it.add(s.text)
        Object.assign(s, { text: '', added: true })
        await load()
      }
      onMounted(() => run(load))
      return () => h('div', { 'data-plugin': 'example' }, [
        h('h2', t('page.title')),
        h('form', { onSubmit: (e) => { e.preventDefault(); run(add) } }, [
          h('label', [h('span', t('form.text')), h('input', { value: s.text, maxlength: LONGEST, required: true, onInput: (e) => { s.text = e.target.value } })]),
          h('small', t('form.hint', { most: LONGEST })),
          h('button', { type: 'submit', disabled: s.busy }, t('form.add'))
        ]),
        h('p', { role: 'alert' }, [s.wrong, s.wrong && !s.rows && h('button', { type: 'button', onClick: () => run(load) }, t('retry'))]),
        h('p', { role: 'status' }, s.added ? t('form.added') : ''),
        !s.rows ? !s.wrong && h('p', t('list.loading')) : !s.rows.length ? h('p', t('list.empty')) : [
          h('p', t('list.count', { n: s.rows.length })),
          h('ul', s.rows.map((x) => h('li', { key: x.id }, x.text)))
        ]
      ])
    }
  }
}

/** 交给 examplePlugin 的 blocks。title 给旧版框架看，新版用 label，跟着语言变。 */
export const exampleBlocks = (host) => [{
  id: 'page', path: '/example', fits: ['page'], component: page(host),
  title: '示例', label: () => words(host)('page.title') // i18n: 旧版框架只认 title
}]
