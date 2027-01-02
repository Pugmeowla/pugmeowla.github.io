import Layout from '@theme/Layout';
import Head from '@docusaurus/Head';
import Link from '@docusaurus/Link';
import useBaseUrl from '@docusaurus/useBaseUrl';
import styles from './index.module.css';

const LINKS = [
  {label: 'CurseForge', href: 'https://www.curseforge.com/members/pugmeowla/projects', icon: 'curseforge.svg', tone: 'curseforge'},
  {label: 'Modrinth', href: 'https://modrinth.com/user/Pugmeowla', icon: 'modrinth.svg', tone: 'modrinth'},
  {label: 'Discord', href: 'https://discord.gg/jRZnRFabKP', icon: 'discord.png'},
  {label: 'YouTube', href: 'https://www.youtube.com/@pugmeowla936/featured', icon: 'youtube.png'},
  {label: 'Patreon', href: 'https://www.patreon.com/cw/Pugmeowla', icon: 'patreon.png'},
  {label: 'Ko-fi', href: 'https://ko-fi.com/pugmeowla', icon: 'kofi.png', badge: 'Preferred'},
];

function Tile({label, href, icon, tone, badge}) {
  const src = useBaseUrl(`/img/social/${icon}`);
  return (
    <a
      className={`${styles.tile} ${tone ? styles[tone] : ''}`}
      href={href}
      target="_blank"
      rel="noopener noreferrer"
      title={label}
      aria-label={label}>
      <img src={src} alt="" />
      {badge && <span className={styles.badge}>{badge}</span>}
    </a>
  );
}

export default function Home() {
  return (
    <Layout title="Home" description="Pugmeowla's Wiki">
      <Head>
        <link rel="apple-touch-icon" href={useBaseUrl('/img/apple-touch-icon.png')} />
      </Head>
      <main className={styles.main}>
        <section className={styles.about}>
          <img className={styles.pfp} src={useBaseUrl('/img/pfp.png')} alt="Pugmeowla" />
          <div>
            <h1>Who I am</h1>
            <p>
              I'm Pugmeowla, an Australian who makes Minecraft mods. You can find all of my mods on my
              profiles below, and my socials are linked on each mod page too.
            </p>
          </div>
        </section>

        <div className={styles.grid}>
          {LINKS.map((link) => (
            <Tile key={link.label} {...link} />
          ))}
        </div>

        <div className={styles.cards}>
          <Link className={styles.card} to="/core/">
            <img src={useBaseUrl('/img/core/logo.jpg')} alt="Pugmeowla's Core" />
            <span className={styles.label}>Pugmeowla's Core Wiki</span>
          </Link>
          <Link className={styles.card} to="/isc/">
            <img src={useBaseUrl('/img/isc_banner.jpg')} alt="Pugmeowla's Infinity Stone Core" />
            <span className={styles.label}>Infinity Stone Core Addon Wiki</span>
          </Link>
          <Link className={styles.card} to="/blades-of-chaos/">
            <img src={useBaseUrl('/img/gow/banner.webp')} alt="Blades of Chaos" />
            <span className={styles.label}>Blades of Chaos Addon Wiki</span>
          </Link>
          <Link className={styles.card} to="/mjolnir/">
            <img src={useBaseUrl('/img/mjolnir/banner.webp')} alt="Mjolnir" />
            <span className={styles.label}>Mjolnir Addon Wiki</span>
          </Link>
        </div>
      </main>
    </Layout>
  );
}
