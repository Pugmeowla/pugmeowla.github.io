import io
import json
import os
import sys
import zipfile

from PIL import Image, ImageDraw

MOD = sys.argv[1]
GAME_JAR = sys.argv[2]
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(MOD, 'run/palladium/addonpacks/infinity')
CORE = os.path.join(MOD, 'src/main/resources/assets/pugmeowla')
ASSETS = os.path.join(RES, 'assets/infinity')
OUT_IMG = os.path.join(SITE, 'static/img/tree')
OUT_DATA = os.path.join(SITE, 'src/data/skillTrees.json')
STONES = ['power', 'space', 'reality', 'soul', 'time', 'mind']

game = zipfile.ZipFile(GAME_JAR)
lang = json.load(open(os.path.join(ASSETS, 'lang/en_us.json')))


def vanilla(path):
    return Image.open(io.BytesIO(game.read('assets/minecraft/' + path))).convert('RGBA')


def mod(path):
    return Image.open(os.path.join(ASSETS, path)).convert('RGBA')


def text(value):
    if isinstance(value, dict):
        return lang.get(value.get('translate'), value.get('translate', ''))
    return value or ''


def first_frame(image):
    return image.crop((0, 0, image.width, image.width)) if image.height > image.width else image


def iso(top, left, right, size=64, height=1.0):
    k = size / 2
    cx, sy = 0.8660254 * k, 0.5 * k
    ox, oy = size / 2, 0

    def project(x, y, z):
        return ox + (x - z) * cx, oy + (x + z) * sy + (1 - y) * k

    faces = [
        (top, project(0, height, 0), project(1, height, 0), project(0, height, 1), 1.0, 0.0),
        (left, project(0, height, 1), project(1, height, 1), project(0, 0, 1), 0.8, 1 - height),
        (right, project(1, height, 1), project(1, height, 0), project(1, 0, 1), 0.6, 1 - height),
    ]
    out = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    px = out.load()
    for face, origin, u_end, v_end, shade, v_start in faces:
        ux, uy = u_end[0] - origin[0], u_end[1] - origin[1]
        vx, vy = v_end[0] - origin[0], v_end[1] - origin[1]
        det = ux * vy - uy * vx
        src = face.load()
        for y in range(size):
            for x in range(size):
                dx, dy = x + 0.5 - origin[0], y + 0.5 - origin[1]
                a = (dx * vy - dy * vx) / det
                b = (ux * dy - uy * dx) / det
                if 0 <= a < 1 and 0 <= b < 1:
                    r, g, bl, al = src[int(a * face.width), int((v_start + b * (1 - v_start)) * face.height)]
                    if al:
                        px[x, y] = (int(r * shade), int(g * shade), int(bl * shade), al)
    return out


def sculk_sensor(size=64):
    import math
    block = iso(vanilla('textures/block/sculk_sensor_top.png'), vanilla('textures/block/sculk_sensor_side.png'), vanilla('textures/block/sculk_sensor_side.png'), size=size, height=0.5)
    tendril = vanilla('textures/block/sculk_sensor_tendril_inactive.png').crop((4, 8, 12, 16))
    k = size / 2
    cx, sy = 0.8660254 * k, 0.5 * k

    def project(x, y, z):
        return size / 2 + (x - z) * cx, (x + z) * sy + (1 - y) * k

    def turn(x, z, ox, oz, angle):
        a = math.radians(-angle)
        return ox + (x - ox) * math.cos(a) + (z - oz) * math.sin(a), oz - (x - ox) * math.sin(a) + (z - oz) * math.cos(a)

    quads = []
    for x0, x1, z, angle, ox, oz in [(-1, 7, 3, 45, 3, 3), (9, 17, 3, -45, 13, 3), (9, 17, 13, 45, 13, 13), (-1, 7, 13, -45, 3, 13)]:
        a = turn(x0, z, ox, oz, angle)
        b = turn(x1, z, ox, oz, angle)
        corners = [(a[0] / 16, 1.0, a[1] / 16), (b[0] / 16, 1.0, b[1] / 16), (a[0] / 16, 0.5, a[1] / 16)]
        depth = (a[0] + b[0] + a[1] + b[1]) / 4
        quads.append((depth, corners))
    px = block.load()
    src = tendril.load()
    for _, (o, u, v) in sorted(quads):
        origin, u_end, v_end = project(*o), project(*u), project(*v)
        ux, uy = u_end[0] - origin[0], u_end[1] - origin[1]
        vx, vy = v_end[0] - origin[0], v_end[1] - origin[1]
        det = ux * vy - uy * vx
        if abs(det) < 1e-6:
            continue
        for y in range(size):
            for x in range(size):
                dx, dy = x + 0.5 - origin[0], y + 0.5 - origin[1]
                p = (dx * vy - dy * vx) / det
                q = (ux * dy - uy * dx) / det
                if 0 <= p < 1 and 0 <= q < 1:
                    c = src[int(p * tendril.width), int(q * tendril.height)]
                    if c[3]:
                        px[x, y] = c
    return block


def head(skin):
    s = skin.width // 64
    crop = lambda x, y: skin.crop((x * s, y * s, (x + 8) * s, (y + 8) * s))
    return iso(crop(8, 0), crop(8, 8), crop(16, 8))


def shield():
    base = vanilla('textures/entity/shield/shield_base_nopattern.png')
    s = base.width // 64
    return base.crop((1 * s, 1 * s, 13 * s, 23 * s))


BLOCKS = [
    ('stone', 'stone', 'stone'),
    ('oak_planks', 'oak_planks', 'oak_planks'),
    ('bricks', 'bricks', 'bricks'),
    ('oak_log_top', 'oak_log', 'oak_log'),
    ('crafting_table_top', 'crafting_table_front', 'crafting_table_side'),
    ('tnt_top', 'tnt_side', 'tnt_side'),
    ('gold_block', 'gold_block', 'gold_block'),
    ('oak_planks', 'bookshelf', 'bookshelf'),
    ('diamond_block', 'diamond_block', 'diamond_block'),
    ('sand', 'sand', 'sand'),
    ('obsidian', 'obsidian', 'obsidian'),
]


def changing_blocks(path):
    block = lambda name: first_frame(vanilla(f'textures/block/{name}.png'))
    frames = [iso(block(t), block(l), block(r)) for t, l, r in BLOCKS]
    key = (255, 0, 255)
    flats = []
    for frame in frames:
        flat = Image.new('RGB', frame.size, key)
        flat.paste(frame, mask=frame.split()[3].point(lambda a: 255 if a > 127 else 0))
        flats.append(flat)
    strip = Image.new('RGB', (frames[0].width * len(flats), frames[0].height), key)
    for i, flat in enumerate(flats):
        strip.paste(flat, (i * frames[0].width, 0))
    palette = strip.quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    out = [flat.quantize(palette=palette, dither=Image.Dither.NONE) for flat in flats]
    colors = palette.getpalette()
    index = min(range(len(colors) // 3), key=lambda i: sum(abs(colors[i * 3 + c] - key[c]) for c in range(3)))
    out[0].save(path, save_all=True, append_images=out[1:], duration=700, loop=0, disposal=2, transparency=index)
    return frames[0]


def stone_render(name):
    return Image.open(os.path.join(SITE, f'static/img/stones/{name}.png')).convert('RGBA')


SPECIAL = {
    'minecraft:player_head': lambda: head(vanilla('textures/entity/player/wide/steve.png')),
    'minecraft:zombie_head': lambda: head(vanilla('textures/entity/zombie/zombie.png')),
    'minecraft:shield': shield,
    'minecraft:respawn_anchor': lambda: iso(vanilla('textures/block/respawn_anchor_top_off.png'), vanilla('textures/block/respawn_anchor_side0.png'), vanilla('textures/block/respawn_anchor_side0.png')),
    'minecraft:sculk_sensor': sculk_sensor,
    'minecraft:clock': lambda: vanilla('textures/item/clock_00.png'),
}


def icon_image(icon):
    if isinstance(icon, dict):
        if icon.get('type') == 'pugmeowla:snap':
            return Image.open(os.path.join(SITE, 'static/img/infinity_gauntlet.png')).convert('RGBA')
        if icon.get('type') == 'pugmeowla:reality_saved_block':
            return stone_render('reality_stone')
        raise ValueError(icon)
    if icon in SPECIAL:
        return SPECIAL[icon]()
    namespace, path = icon.split(':', 1)
    if path.startswith('textures/'):
        return first_frame(vanilla(path) if namespace == 'minecraft' else mod(path))
    if namespace == 'infinity' and path.endswith('_stone'):
        return stone_render(path)
    return first_frame(vanilla(f'textures/item/{path}.png'))


os.makedirs(OUT_IMG, exist_ok=True)
data = {}
for stone in STONES:
    name = f'{stone}_stone'
    power = json.load(open(os.path.join(RES, f'data/infinity/palladium/power/{name}.json')))
    tree = json.load(open(os.path.join(ASSETS, f'palladium/power_trees/{name}.json')))
    layout = json.load(open(os.path.join(ASSETS, f'palladium/ui_layouts/power/{name}.json')))

    width, height = layout['width'], layout['height']
    pad = layout['padding']
    decor = layout['widgets'][0]['properties']
    left, top = min(0, pad['left'] + decor['x']), min(0, pad['top'] + decor['y'])
    right = max(width, pad['left'] + decor['x'] + decor['width'])
    bottom = max(height, pad['top'] + decor['y'] + decor['height'])
    canvas = Image.new('RGBA', (right - left, bottom - top), (0, 0, 0, 0))
    window = mod(layout['background']['texture'].split(':', 1)[1]).crop((0, 0, width, height))
    canvas.alpha_composite(window, (-left, -top))
    canvas.alpha_composite(mod(layout['widgets'][0]['texture'].split(':', 1)[1]), (pad['left'] + decor['x'] - left, pad['top'] + decor['y'] - top))
    trim = canvas.getbbox()
    canvas = canvas.crop(trim)
    left, top = left + trim[0], top + trim[1]
    os.makedirs(os.path.join(OUT_IMG, stone), exist_ok=True)
    canvas.save(os.path.join(OUT_IMG, stone, 'window.png'))
    mod(f'textures/gui/sprites/powers/{name}_frame_unlocked.png').save(os.path.join(OUT_IMG, stone, 'frame.png'))

    grid = tree['grid_size']
    size = tree['node_styles']['default']['size']
    area = layout['widgets'][1]['properties']
    nodes = []
    for key, node in tree['nodes'].items():
        ability = power['abilities'][key]
        props = ability.get('properties', {})
        raw = props.get('icon')
        if isinstance(raw, dict) and raw.get('type') == 'pugmeowla:reality_saved_block':
            icon_file = f'{key}.gif'
            icon = changing_blocks(os.path.join(OUT_IMG, stone, icon_file))
        else:
            icon = icon_image(raw)
            icon_file = f'{key}.png'
            icon.save(os.path.join(OUT_IMG, stone, icon_file))
        nodes.append({
            'id': key,
            'x': node['pos'][0] * grid,
            'y': node['pos'][1] * grid,
            'title': text(props.get('title')),
            'description': text(props.get('description')),
            'icon': f'/img/tree/{stone}/{icon_file}',
            'smooth': icon.width > 32 and not icon_file.endswith('.gif'),
        })
    min_x = min(n['x'] for n in nodes)
    min_y = min(n['y'] for n in nodes)
    span_x = max(n['x'] for n in nodes) - min_x + size
    span_y = max(n['y'] for n in nodes) - min_y + size
    shift_x = pad['left'] - left + (area['width'] - span_x) / 2 - min_x
    shift_y = pad['top'] - top + (area['height'] - span_y) / 2 - min_y
    for n in nodes:
        n['x'] += shift_x
        n['y'] += shift_y
    nodes.sort(key=lambda n: (n['y'], n['x']))
    data[stone] = {
        'name': text(power.get('name')),
        'width': canvas.width,
        'height': canvas.height,
        'window': f'/img/tree/{stone}/window.png',
        'frame': f'/img/tree/{stone}/frame.png',
        'nodeSize': size,
        'nodes': nodes,
    }


def font_text(canvas, x, y, words, color):
    font = vanilla('textures/font/ascii.png')
    for char in words:
        code = ord(char)
        glyph = font.crop((code % 16 * 8, code // 16 * 8, code % 16 * 8 + 8, code // 16 * 8 + 8))
        box = glyph.getbbox()
        width = box[2] if box else 3
        for shift, paint in ((1, tuple(c // 4 for c in color)), (0, color)):
            canvas.paste(paint + (255,), (x + shift, y + shift), glyph.split()[3])
        x += width + 1


def weapon_level(state):
    """The blade level that an ability needs, from its conditions."""
    if isinstance(state, dict):
        if state.get('type') == 'infinity:weapon_level':
            return state['min']
        return max((weapon_level(v) for v in state.values()), default=0)
    if isinstance(state, list):
        return max((weapon_level(v) for v in state), default=0)
    return 0


def blades_tree():
    """The full skill tree of the Blades of Chaos, with the look that it has in the game."""
    addon = os.path.join(MOD, 'run/palladium/addonpacks/GoW')
    if not os.path.isdir(addon):
        old = json.load(open(OUT_DATA)).get('blades')
        return old
    power = json.load(open(os.path.join(addon, 'data/gow/palladium/power/blades_of_chaos.json')))
    tree = json.load(open(os.path.join(addon, 'assets/gow/palladium/power_trees/blades_of_chaos.json')))
    lang.update(json.load(open(os.path.join(addon, 'assets/gow/lang/en_us.json'))))
    out = os.path.join(OUT_IMG, 'blades')
    os.makedirs(out, exist_ok=True)
    grid = tree['grid_size']
    size = tree['node_styles']['default']['size']
    pos = {k: (n['pos'] if isinstance(n, dict) else n) for k, n in tree['nodes'].items()}
    left, top = 14, 22
    width = int(max(p[0] for p in pos.values()) * grid) + size + left * 2
    height = int(max(p[1] for p in pos.values()) * grid) + size + top + 14
    canvas = Image.new('RGBA', (width, height))
    brick = vanilla('textures/block/polished_blackstone_bricks.png')
    for x in range(0, width, brick.width):
        for y in range(0, height, brick.height):
            canvas.paste(brick, (x, y))
    canvas = Image.blend(canvas, Image.new('RGBA', canvas.size, (0, 0, 0, 255)), 0.35)

    def middle(point):
        return left + point[0] * grid + size / 2, top + point[1] * grid + size / 2

    lines = [[pos[c['from']], *c['via'], pos[c['to']]] for c in tree['connections']]
    linked = {c['to'] for c in tree['connections']}
    for key, ability in power['abilities'].items():
        if key not in pos or key in linked:
            continue
        needs = json.dumps(ability.get('state', {}).get('unlocking', {}))
        for other, place in pos.items():
            if other != key and f'"ability": "{other}"' in needs and place[1] == pos[key][1]:
                lines.append([place, pos[key]])
    draw = ImageDraw.Draw(canvas)
    for color, extra in (((12, 8, 8, 255), 1), ((232, 84, 24, 255), 0)):
        for line in lines:
            for a, b in zip(line, line[1:]):
                (ax, ay), (bx, by) = middle(a), middle(b)
                draw.rectangle((min(ax, bx) - extra, min(ay, by) - extra, max(ax, bx) + extra, max(ay, by) + extra), fill=color)
    for region in tree['regions']:
        font_text(canvas, int(left + region['pos'][0] * grid) - 2, int(top + region['pos'][1] * grid) + 1, text(region['label']), (255, 208, 128))
    canvas.save(os.path.join(out, 'window.png'))
    first_frame(mod('textures/gui/sprites/powers/soul_stone_frame_unlocked.png')).save(os.path.join(out, 'frame.png'))

    nodes = []
    for key, place in pos.items():
        ability = power['abilities'][key]
        props, state = ability['properties'], ability.get('state', {})
        icon = blade_icon(props['icon'])
        icon.save(os.path.join(out, f'{key}.png'))
        cost = state.get('unlocking', {}).get('cost', {}).get('xp_level', 0)
        nodes.append({
            'id': key,
            'x': left + place[0] * grid,
            'y': top + place[1] * grid,
            'title': text(props.get('title')),
            'description': text(props.get('description')).replace(' Click to turn this off or on.', ''),
            'icon': f'/img/tree/blades/{key}.png',
            'smooth': icon.width > 32,
            'cost': f'{cost} levels' if cost else 'Kill the Wither' if key == 'break_the_chains' else 'Free',
            'level': weapon_level(state),
            'toggle': 'enabling' in state,
        })
    nodes.sort(key=lambda n: (n['y'], n['x']))
    return {
        'name': text(power.get('name')),
        'width': width,
        'height': height,
        'window': '/img/tree/blades/window.png',
        'frame': '/img/tree/blades/frame.png',
        'nodeSize': size,
        'nodes': nodes,
    }


def blade_icon(icon):
    name = icon.split(':', 1)[1]
    if name in ('magma_block', 'blue_ice'):
        side = first_frame(vanilla(f'textures/block/{ {"magma_block": "magma"}.get(name, name)}.png'))
        return iso(side, side, side)
    if name == 'tnt':
        return iso(vanilla('textures/block/tnt_top.png'), vanilla('textures/block/tnt_side.png'), vanilla('textures/block/tnt_side.png'))
    if name == 'heavy_core':
        return heavy_core()
    if name in ('ladder', 'torch', 'tripwire_hook'):
        return vanilla(f'textures/block/{name}.png')
    return icon_image(icon)


def heavy_core():
    core = vanilla('textures/block/heavy_core.png')
    small = iso(core.crop((0, 0, 8, 8)), core.crop((0, 8, 8, 16)), core.crop((0, 8, 8, 16)), size=40)
    out = Image.new('RGBA', (64, 64), (0, 0, 0, 0))
    out.alpha_composite(small, (12, 12))
    return out


blades = blades_tree()
if blades:
    data['blades'] = blades

os.makedirs(os.path.dirname(OUT_DATA), exist_ok=True)
json.dump(data, open(OUT_DATA, 'w'), indent=2, ensure_ascii=False)
print('built', ', '.join(f'{k}: {len(v["nodes"])} nodes' for k, v in data.items()))
