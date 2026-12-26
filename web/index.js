// 示例的前端：只有逻辑，页面由站点写。界面上的几块由站点传进来
import { definePlugin } from 'eavekit-web'

export const examplePlugin = ({ blocks = [] } = {}) => definePlugin({ name: 'example', protocol: '0.1', blocks })

// host.api 见协议第 10 节
export const createExample = (host) => ({
  list: async () => (await host.api.get('/example')).rows,
  add: (text) => host.api.post('/example', { text })
})
