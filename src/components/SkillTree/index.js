import React, {useState} from 'react';
import Link from '@docusaurus/Link';
import useBaseUrl from '@docusaurus/useBaseUrl';
import trees from '@site/src/data/skillTrees.json';
import styles from './styles.module.css';

const MORE = {
  'soul/snap': {to: '/isc/gauntlet/snap', label: 'Read more about the Snap'},
};

export default function SkillTree({stone}) {
  const tree = trees[stone];
  const [selected, setSelected] = useState(tree.nodes[0].id);
  const base = useBaseUrl('/');
  const url = (path) => base + path.replace(/^\//, '');
  const pct = (value, total) => `${(value / total) * 100}%`;
  const node = tree.nodes.find((n) => n.id === selected);
  const more = MORE[`${stone}/${node.id}`];

  return (
    <div className={styles.tree}>
      <div
        className={styles.window}
        style={{aspectRatio: `${tree.width} / ${tree.height}`, maxWidth: tree.width * 2}}>
        <img className={styles.background} src={url(tree.window)} alt="" draggable={false} />
        {tree.nodes.map((n) => (
          <button
            key={n.id}
            type="button"
            title={n.title}
            aria-label={n.title}
            aria-pressed={n.id === selected}
            className={`${styles.node} ${n.id === selected ? styles.selected : ''}`}
            style={{
              left: pct(n.x, tree.width),
              top: pct(n.y, tree.height),
              width: pct(tree.nodeSize, tree.width),
              height: pct(tree.nodeSize, tree.height),
              backgroundImage: `url(${url(tree.frame)})`,
            }}
            onClick={() => setSelected(n.id)}>
            <img
              src={url(n.icon)}
              alt=""
              draggable={false}
              className={n.smooth ? styles.smooth : undefined}
            />
          </button>
        ))}
      </div>
      <div className={styles.details} aria-live="polite">
        <img src={url(node.icon)} alt="" className={node.smooth ? styles.smooth : undefined} />
        <div>
          <h3>{node.title}</h3>
          {node.cost && (
            <p className={styles.needs}>
              {[node.cost, node.level > 0 && `blade level ${node.level}`, node.toggle && 'toggle'].filter(Boolean).join(' · ')}
            </p>
          )}
          <p className={styles.description}>{node.description}</p>
          {more && <Link to={more.to}>{more.label}</Link>}
        </div>
      </div>
      <p className={styles.hint}>Click an ability to see what it does.</p>
    </div>
  );
}
