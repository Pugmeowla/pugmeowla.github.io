import React from 'react';
import useBaseUrl from '@docusaurus/useBaseUrl';
import styles from './styles.module.css';

const ITEMS = {
  iron_ingot: 'Iron Ingot',
  stick: 'Stick',
  gold_ingot: 'Gold Ingot',
  titanium_ingot: 'Titanium Ingot',
  hammer: 'Hammer',
  gold_dust: 'Gold Dust',
  titanium_dust: 'Titanium Dust',
  gold_titanium_alloy_dust: 'Gold-Titanium Alloy Dust',
  gold_titanium_alloy_ingot: 'Gold-Titanium Alloy Ingot',
  gold_titanium_alloy_plate: 'Gold-Titanium Alloy Plate',
  infinity_gauntlet_cast: 'Infinity Gauntlet Cast',
  infinity_gauntlet: 'Infinity Gauntlet',
};

const STATIONS = {
  crafting: 'Crafting Table',
  smelting: 'Furnace',
  anvil: 'Anvil',
};

function Slot({item, count, big}) {
  const src = useBaseUrl(item ? `/img/items/${item}.png` : '/');
  const name = item ? ITEMS[item] : undefined;
  return (
    <span className={`${styles.slot} ${big ? styles.big : ''}`} title={name}>
      {item && <img src={src} alt={name} draggable={false} />}
      {count > 1 && <span className={styles.count}>{count}</span>}
    </span>
  );
}

function Arrow() {
  return (
    <svg className={styles.arrow} viewBox="0 0 22 15" aria-hidden="true" shapeRendering="crispEdges">
      <path d="M0 5h14V0h1v1h1v1h1v1h1v1h1v1h1v1h1v1h1v1h-1v1h-1v1h-1v1h-1v1h-1v1h-1v1h-1v1h-1V10H0z" />
    </svg>
  );
}

function Flame() {
  return (
    <svg className={styles.flame} viewBox="0 0 14 14" aria-hidden="true" shapeRendering="crispEdges">
      <path d="M6 0h1v2h1v2h1v1h1v2h1v1h1v4h-1v1h-1v1H3v-1H2v-1H1V8h1V6h1V4h1V3h1V1h1z" />
    </svg>
  );
}

export function Recipe({type = 'crafting', grid, input, result, count, cost}) {
  const output = <Slot item={result} count={count} big />;
  let inputs;
  if (type === 'smelting') {
    inputs = (
      <span className={styles.furnace}>
        <Slot item={input} />
        <Flame />
        <Slot />
      </span>
    );
  } else if (type === 'anvil') {
    inputs = (
      <span className={styles.anvil}>
        <Slot item={input[0]} count={input[2]} />
        <span className={styles.plus}>+</span>
        <Slot item={input[1]} count={input[3]} />
      </span>
    );
  } else {
    const cells = (grid ?? []).flat();
    while (cells.length < 9) cells.push(null);
    inputs = (
      <span className={styles.grid}>
        {cells.map((item, i) => (
          <Slot key={i} item={item} />
        ))}
      </span>
    );
  }
  return (
    <figure className={styles.panel}>
      <figcaption className={styles.station}>{STATIONS[type]}</figcaption>
      <span className={styles.body}>
        {inputs}
        <Arrow />
        {output}
      </span>
      {cost && <span className={styles.cost}>Enchantment Cost: {cost}</span>}
    </figure>
  );
}

export function Step({children}) {
  return <div className={styles.step}>{children}</div>;
}

export function Down({label}) {
  return (
    <div className={styles.down} aria-hidden={!label}>
      <svg viewBox="0 0 15 22" shapeRendering="crispEdges">
        <path d="M5 0h5v14h5v1h-1v1h-1v1h-1v1h-1v1h-1v1h-1v1H8v1H7v-1H6v-1H5v-1H4v-1H3v-1H2v-1H1v-1H0v-1h5z" />
      </svg>
      {label && <span>{label}</span>}
    </div>
  );
}

export function Flow({children}) {
  return <div className={styles.flow}>{children}</div>;
}
