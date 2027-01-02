// @ts-check
import {themes as prismThemes} from 'prism-react-renderer';

/** @type {import('@docusaurus/types').Config} */
const config = {
  title: "Pugmeowla's Wiki",
  tagline: "The wiki for Pugmeowla's Core and its addons",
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

  plugins: [
    [
      '@docusaurus/plugin-content-docs',
      /** @type {import('@docusaurus/plugin-content-docs').Options} */
      ({
        id: 'core',
        path: 'core',
        routeBasePath: 'core',
        sidebarPath: './sidebars-core.js',
        versions: {
          current: {label: "Pugmeowla's Core 26.1.2 Version 0.1"},
        },
      }),
    ],
    [
      '@docusaurus/plugin-content-docs',
      /** @type {import('@docusaurus/plugin-content-docs').Options} */
      ({
        id: 'blades-of-chaos',
        path: 'blades-of-chaos',
        routeBasePath: 'blades-of-chaos',
        sidebarPath: './sidebars-blades-of-chaos.js',
        lastVersion: 'current',
        versions: {
          current: {label: 'Blades of Chaos Beta 0.2'},
          'beta-0.1': {label: 'Blades of Chaos Beta 0.1'},
        },
      }),
    ],
    [
      '@docusaurus/plugin-content-docs',
      /** @type {import('@docusaurus/plugin-content-docs').Options} */
      ({
        id: 'mjolnir',
        path: 'mjolnir',
        routeBasePath: 'mjolnir',
        sidebarPath: './sidebars-mjolnir.js',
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
          alt: 'Pugmeowla',
          src: 'img/pfp.png',
        },
        items: [
          {
            type: 'docSidebar',
            docsPluginId: 'core',
            sidebarId: 'core',
            position: 'left',
            label: "Pugmeowla's Core",
          },
          {
            type: 'docSidebar',
            sidebarId: 'isc',
            position: 'left',
            label: 'Infinity Stone Core',
          },
          {
            type: 'docSidebar',
            docsPluginId: 'blades-of-chaos',
            sidebarId: 'bladesOfChaos',
            position: 'left',
            label: 'Blades of Chaos',
          },
          {
            type: 'docSidebar',
            docsPluginId: 'mjolnir',
            sidebarId: 'mjolnir',
            position: 'left',
            label: 'Mjolnir',
          },
          {
            type: 'docsVersion',
            docsPluginId: 'core',
            position: 'right',
            className: 'core-version',
          },
          {
            type: 'docsVersionDropdown',
            docsPluginId: 'blades-of-chaos',
            position: 'right',
            className: 'blades-versions',
          },
          {
            type: 'docsVersionDropdown',
            position: 'right',
            className: 'isc-versions',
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
