import React from 'react';
import useBaseUrl from '@docusaurus/useBaseUrl';
import styles from './styles.module.css';

// images: [file name in static/img/gow/shots, caption]
export default function Shots({images}) {
  const base = useBaseUrl('/img/gow/shots/');
  return (
    <div className={styles.shots} style={{'--columns': Math.min(images.length, 2)}}>
      {images.map(([name, caption]) => (
        <figure key={name}>
          <a href={`${base}${name}.webp`} target="_blank" rel="noopener noreferrer">
            <img src={`${base}${name}.webp`} alt={caption} width="1280" height="720" loading="lazy" />
          </a>
          <figcaption>{caption}</figcaption>
        </figure>
      ))}
    </div>
  );
}
