import { defineConfig } from 'vitepress'
import mapsSidebar from './maps-sidebar.json'

export default defineConfig({
  title: 'BMS46 Wiki',
  description: 'BMW BMS46 (M43TU) DME: memory map, maps, checksums, pinout, DS2, TunerPro XDF',
  lang: 'en-US',
  cleanUrls: true,
  lastUpdated: true,
  // downloadable files in docs/public aren't pages; everything else must resolve
  ignoreDeadLinks: [/\.(xdf|py)$/],
  head: [['meta', { name: 'theme-color', content: '#1c6ef2' }]],
  themeConfig: {
    nav: [
      { text: 'Layout', link: '/layout/memory-map' },
      { text: 'Maps', link: '/maps/' },
      { text: 'Pinout', link: '/pinout' },
      { text: 'XDF', link: '/tuning/xdf' },
      { text: 'nfsx', link: '/tools/nfsx' },
      { text: 'nfsx app ↗', link: 'https://nfsx.bimmerz.app' },
    ],
    sidebar: [
      { text: 'ECU', items: [
        { text: 'Hardware', link: '/hardware' },
        { text: 'Pinout', link: '/pinout' },
      ] },
      { text: 'Binary layout', items: [
        { text: 'Memory map', link: '/layout/memory-map' },
        { text: 'Map structures', link: '/layout/map-structures' },
        { text: 'Checksums', link: '/layout/checksums' },
        { text: 'Variants', link: '/layout/variants' },
      ] },
      { text: 'Maps', collapsed: false, items: [{ text: 'Catalogue', link: '/maps/' }, ...mapsSidebar, { text: 'RAM variables', link: '/variables' }] },
      { text: 'Communication', items: [{ text: 'DS2 protocol', link: '/communication/ds2' }, { text: 'Fault codes', link: '/communication/fault-codes' }, { text: 'Flashing (write path)', link: '/communication/flashing' }] },
      { text: 'Tools & tuning', items: [
        { text: 'Reading with nfsx', link: '/tools/nfsx' },
        { text: 'TunerPro XDF', link: '/tuning/xdf' },
        { text: 'EWS delete', link: '/tuning/ews-delete' },
      ] },
      { text: 'About', items: [
        { text: 'Research notes', link: '/research/notes' },
        { text: 'Credits', link: '/credits' },
      ] },
    ],
    socialLinks: [{ icon: 'github', link: 'https://github.com/emdzej/bms46-wiki' }],
    search: { provider: 'local' },
    editLink: { pattern: 'https://github.com/emdzej/bms46-wiki/edit/main/docs/:path' },
    footer: {
      message: 'Built on <a href="https://github.com/Bartek0x00/BMS46-Wiki">Bartek0x00/BMS46-Wiki</a> and <a href="https://github.com/XeTK/BMW-BMS46-Flasher">XeTK/BMW-BMS46-Flasher</a>. Not affiliated with BMW.',
      copyright: '© Michał Jaskólski · <a href="https://emdzej.pl">emdzej.pl</a>',
    },
  },
})
