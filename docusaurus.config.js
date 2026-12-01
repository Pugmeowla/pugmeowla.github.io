// @ts-check
import {themes as prismThemes} from 'prism-react-renderer';

/** @type {import('@docusaurus/types').Config} */
const config = {
  title: "Pugmeowla's Wiki",
  tagline: "The wiki for Pugmeowla's Infinity Stone Core",
  favicon: 'img/favicon.png',

  future: {
    v4: true,
  },

  url: 'https://pugmeowla.github.io',
  baseUrl: '/',

  onBrokenLinks: 'throw',

  i18n: {
    defaultLocale: 'en',
    locales: ['en'],
  },

  presets: [
    [
      'classic',
      /** @type {import('@docusaurus/preset-classic').Options} */
      ({
        docs: {
          path: 'docs',
          routeBasePath: 'isc',
          sidebarPath: './sidebars.js',
          lastVersion: 'current',
          versions: {
            current: {label: 'ISC 26.1.2 Version 0.1'},
          },
        },
        blog: false,
        theme: {
          customCss: './src/css/custom.css',
        },
      }),
    ],
  ],

  themeConfig:
    /** @type {import('@docusaurus/preset-classic').ThemeConfig} */
    ({
      colorMode: {
        respectPrefersColorScheme: true,
      },
      navbar: {
        title: "Pugmeowla's Wiki",
        logo: {
          alt: 'Infinity Stone Core',
          src: 'img/logo.png',
        },
        items: [
          {
            type: 'docSidebar',
            sidebarId: 'isc',
            position: 'left',
            label: 'Infinity Stone Core',
          },
          {
            type: 'docsVersionDropdown',
            position: 'right',
            dropdownItemsAfter: [
              {
                href: 'https://pugmeowla.github.io/pugmeowla_website/wiki/infinity/index.html',
                label: 'ISC 1.20.1 Version 8.0',
              },
            ],
          },
        ],
      },
      footer: {
        style: 'dark',
        copyright: `Copyright © ${new Date().getFullYear()} Pugmeowla. Built with Docusaurus.`,
      },
      prism: {
        theme: prismThemes.github,
        darkTheme: prismThemes.dracula,
        additionalLanguages: ['json'],
      },
    }),
};

export default config;
