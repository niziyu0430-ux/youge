from question_authoring import SIGNALS, pack


PREFIX = 'SIL1236720'
RULES = 'https://cdn.meepletron.com/rulebooks/spirit-island/spirit_island-rulebook.pdf'
PLAY = 'https://www.youtube.com/watch?v=FMz0THcldxI'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('STORE', 'Handelabra Steam Windows 数字版简中商品', 'https://store.steampowered.com/app/1236720/?l=schinese', 'developer', '八位本体灵、四块平衡岛、原版主题岛、三个可调对手及四情景、三种显示模式。', '游戏官方英文，另购扩展均独列。'),
    reference('BUILD', 'Steam Windows public 25813385', 'https://steamdb.info/app/1236720/depots/', 'store_build_history', 'Windows 原生默认构建，2026-10-09 推送。', '非 Tabletop Simulator、实体桌游与手机。'),
    reference('PATCH', 'Handelabra v3.4.1 正式更新镜像', 'https://steamdb.info/patchnotes/25813385/', 'developer', '正式版本显示和最新数字修正。', '不引入当期另购的灵或机制。'),
    reference('LAUNCH', 'Handelabra Steam 1.0 正式发行说明', 'https://store.steampowered.com/news/posts/?appids=1236720&enddate=1617637600&feed=steam_community_announcements', 'developer', '主题岛、卡牌图鉴和快速开局、回看不同卡牌与统计。', '以数字版正式已有内容为准。'),
    reference('MAP', 'Handelabra 数字版地图与练习选项', 'https://store.steampowered.com/news/posts/?appids=1236720&enddate=1597338432&feed=steam_community_announcements', 'developer', '局内外换地图画法、地块编号、增益成长／有限或无限撤销。', '地图画法与玩法使用的实质板块不同。'),
    reference('ONLINE', 'Handelabra 正式线上合作和撤销公告', 'https://store.steampowered.com/news/posts/?appids=1236720&enddate=1665242015&feed=steam_community_announcements', 'developer', '线上同时行动、游戏聊天、投票及揭露新信息前可撤销。', '只用于玩家实际经历的合作。'),
    reference('DIG', 'Handelabra 和设计者的数码规则说明', 'https://handelabra.helpshift.com/hc/en/3-spirit-island/faq/383-how-is-the-digital-version-different-from-the-physical-version/', 'developer', '自动裁定与电子规则、岛之心等同名情景的电子判定。', '只看本体对应段落。'),
    reference('CONFIG', 'Handelabra 正式选局参数与已实现配置', 'https://www.handelabra.com/spirit-island-launch-url-specification', 'developer', 'Windows 可选板块、对手等级、情景、精灵进阶牌和练习开关。', '不用链接操作作为问卷玩法。'),
    reference('TUTOR', 'Handelabra 单人互动教学演示', 'https://www.youtube.com/watch?v=d2q9ZThCqrQ', 'developer', '单灵、成长、元素和入侵阶段的电子画面。', '不要求第三方版本。'),
    reference('RULES', 'Greater Than Games 初版规则书与常见问题', 'https://shop.greaterthangames.com/products/spirit-island', 'developer', '桌游原规则官方链接、灵能力和配套板块。', '与数字版并读而不把实体操作当 Steam 功能。'),
    reference('PHASE', 'Greater Than Games 原版回合规则第 8–10 页', RULES + '#page=8', 'developer', '成长、能量、出牌上限、快慢速顺序、恐惧、建设和探索。', '为游戏术语与规则内容核源。'),
    reference('POWERS', 'Greater Than Games 原版能力与拿牌规则', RULES + '#page=18', 'developer', '快速慢速、元素阈值、大小能力牌、主要能力需遗忘。', '用 Steam 自动执行已明确的选项。'),
    reference('PCMENU', 'Windows 实玩新局、选项、图鉴及统计', PLAY + '&t=124s', 'firsthand_gameplay', '新局选项、板块和图鉴、快速游戏、统计、菜单。', '只采用同一段的本体菜单。'),
    reference('PCPLAY', 'Windows 实玩能力、灵、入侵者与地图', PLAY + '&t=1067s', 'firsthand_gameplay', '成长、阈值预览、入侵牌位置、弃牌回收、主要力量和地图高亮。', '略过有扩展的事件段。'),
    reference('PCCOOP', 'Windows 实玩多人、地图标点和智慧之眼', PLAY + '&t=2071s', 'firsthand_gameplay', '地图 ping、规则资料与元素预览。', '不使用其他客户端的额外操作。'),
    reference('SPIRITS', '原版八灵中文实际用法与原文名', 'https://skypray.synology.me/blog/boardgame/spirit-island-natural-openings-base-branch-claw/', 'firsthand_gameplay', '基础闪击之雷、河流湿地、蔓生之林、掠食之潮等中文称呼及原版特性。', '只取原版灵能力与词义。'),
    reference('SCENE', 'Windows 数字版原篇 Blitz 和双灵实录', 'https://www.youtube.com/watch?v=AXKhGsC3RS0', 'firsthand_gameplay', '实装 Blitz、Ocean 与 Rampant Green 原版灵。', '避免整局玩法解说中的重复操作。'),
    reference('CN', 'Steam 用户《灵迹岛》数字版中文用名', 'https://store.steampowered.com/app/1236720/Spirit_Island/?l=schinese', 'firsthand_gameplay', '评论明确把此 Steam 数位版称灵迹岛，语言筛选可用。', '非游戏官方中文界面。'),
]


SLOTS = [
    ('新局怎么摆岛', '采用 Steam 本体新局的地图、速开和多灵配置。', [
        ('一个人开新局。你今天只控一个灵，用一块小岛，还是控两个灵试试把两块岛接起来？', 'STORE PCMENU CONFIG',
         [('先用单灵，想把每一轮都看清楚', 'r'), ('控双灵，想试试两张灵板怎么配合', 'i')]),
        ('快速开局可以随机精灵数量。你设成固定单灵，还是把数量交给随机？', 'LAUNCH PCMENU STORE',
         [('固定单灵，今天只想专注一套牌', 't'), ('随机数量，进局才知道要看几张灵板', 'i')]),
        ('新局能转动板块。你先沿用上次的 A、B 摆法，还是换一个方向看看地块怎样接起来？', 'CONFIG STORE PCMENU',
         [('照上次的，回头更容易比较同一套灵', 'q'), ('换方向，想看看这一块边界会接到什么', 'w')]),
    ]),
    ('这局用哪位原版灵', '围绕独有能力与原版灵对底图的依赖。', [
        ('开单灵新局。你选常把慢速变快的闪击之雷，还是想试一局在湿地就容易立圣域的河流？', 'RULES SPIRITS STORE',
         [('选雷，想让出牌先按自己的节奏结算', 'g'), ('选河流，想看地图哪些湿地能用得上', 'w')]),
        ('朋友想用河流。你配蔓生之林，给他额外放灵迹的机会，还是也换一个两个人都还没玩熟的灵？', 'SPIRITS STORE ONLINE',
         [('选蔓生之林，这次想看看能帮队友成长多快', 'o'), ('试别的灵，想知道这套新配法会怎样', 'i')]),
        ('地图有不少沿海格。你用掠食之潮试试它的沿海规则，还是继续练熟悉的大地之力？', 'SPIRITS STORE SCENE',
         [('选掠食之潮，正好试试沿海这片地图', 'w'), ('留大地之力，想把一套熟悉的牌玩顺', 'p')]),
    ]),
    ('成长页先揭哪个数字', '区分灵迹轨、能量、出牌数和回收。', [
        ('成长可以揭开能量轨，也能揭开出牌数那条。手里牌不少，你先加每轮能量，还是先加出牌位？', 'PHASE TUTOR PCPLAY',
         [('加能量，想让手里的高费牌早一点能用', 'y'), ('加出牌位，想一轮里多做一件事', 'g')]),
        ('上一轮打掉了想用的牌。本轮能用成长把弃牌收回，也能继续放灵迹。你先做哪一件？', 'PHASE PCPLAY SPIRITS',
         [('先收牌，想让已经看好的组合接着用', 't'), ('继续放灵迹，想先把还没到的地块用起来', 'w')]),
        ('河流能把灵迹放进湿地就当圣域。这轮能放进去，也能把灵迹往没去过的内陆摆。你先改哪块？', 'SPIRITS PHASE PCPLAY',
         [('先放湿地，想让现有能力早一点接上', 'g'), ('向内陆摆，想给后几轮留出更多位置', 'w')]),
    ]),
    ('这次拿次要还是主要能力', '用数字拿牌弹窗、遗忘和元素取舍。', [
        ('拿新能力时要先选牌堆。你拿次要牌补手牌，还是选更强的主要牌，再遗忘一张旧牌？', 'POWERS TUTOR PCPLAY',
         [('拿次要牌，现成的能力还都想留着', 'r'), ('选主要牌，愿意腾一个位置试新的', 'i')]),
        ('四张新牌里，一张元素刚好补齐天赋，另一张效果更对眼前。你拿哪张？', 'POWERS PHASE PCPLAY',
         [('拿补元素的，想更早让天赋的下一档亮起来', 'y'), ('拿效果合适的，先顾这一轮马上遇到的事', 'g')]),
        ('给低复杂度的灵开自定义局。你用固定能力进阶，让拿牌按表走，还是关闭它，自己从抽出的牌里选？', 'CONFIG LAUNCH RULES',
         [('用固定进阶，想先把这个灵本来的节奏学会', 'r'), ('自己选，想让手牌跟这张岛的局面变', 'c')]),
    ]),
    ('快牌和慢牌这一轮怎么用', '围绕虚构的阶段顺序、能量和元素阈值构造真实取舍。', [
        ('能量只够一张。你打快速牌现在帮一个地块，还是选慢速牌，等这轮入侵牌走完再处理？', 'PHASE POWERS PCPLAY',
         [('选快牌，有一处现在想先照顾到', 'r'), ('选慢牌，想等版图变化后再看能处理哪儿', 'y')]),
        ('用闪击之雷时，元素够让一张慢牌变快。你把它挪早，还是留待入侵行动后再看？', 'SPIRITS PHASE POWERS',
         [('变快，先把已经确定的事做掉', 'g'), ('留慢速，后面地块变了还有选择', 'i')]),
        ('这一轮已有足够元素点亮天赋第一档。你再付能量凑第二档，还是留能量下轮继续用？', 'PHASE POWERS PCPLAY',
         [('再打一张，想看看更高一档能做到什么', 'k'), ('留点能量，下一轮会多一点选择', 'y')]),
    ]),
    ('数字版这些信息先看哪里', '通过可撤销界面、岛面和卡牌库安排信息。', [
        ('成长位置刚点完，还没揭开新牌。你用界面撤销重选，还是照这个选择接着打？', 'ONLINE PCPLAY MAP',
         [('撤销，另一块地想过之后觉得更顺手', 'q'), ('接着打，想看看眼前这一手会走到哪', 'a')]),
        ('进 3D 岛后总认错边界。你换到 2D 经典俯视，还是先打开地块编号，留着 3D 的样子？', 'STORE MAP PCMENU',
         [('换 2D，一眼把哪格相邻看清更舒服', 'q'), ('留 3D，开地块编号已经能帮我找', 'c')]),
        ('结束后发现一张恐惧牌没读清。你去卡牌图鉴把字放大看看，还是先重开一局，从对局里学？', 'LAUNCH PCMENU STORE',
         [('查图鉴，想把刚才那条规则看清', 'q'), ('直接开局，下次再翻到就能跟场面一起记', 'p')]),
    ]),
    ('下局要换哪种挑战', '用本体对手、主题板块、练习开关和真实情景。', [
        ('已经玩熟无对手的基础局。下局加入低等级英格兰，还是仍不选对手，换一张主题岛？', 'STORE LAUNCH CONFIG',
         [('加英格兰，想看看换一张对手板有什么变化', 'k'), ('换主题岛，想先看看地形摆成了什么样', 'w')]),
        ('打过原版不设情景的几局。你先试规则节奏变化的 Blitz，还是保留原规则，只调高一档对手？', 'STORE CONFIG SCENE',
         [('试 Blitz，好奇同一个岛换玩法会差多大', 'i'), ('调对手档，想一点点把熟规则打上去', 'p')]),
        ('朋友刚开始学。今天你在数字版开额外开局成长，还是用原来开局，让他先玩互动教学？', 'MAP TUTOR CONFIG',
         [('一起开额外成长，想和他边做边认牌', 'o'), ('先教学，等他摸清基本步骤再正式开', 'r')]),
    ]),
    ('岛面有变化先照顾哪里', '以已亮出的入侵栏、枯萎和数字合作标记安排回合。', [
        ('入侵栏显示湿地下轮会遇到肆虐。你先回岛面查看涉及哪几格，还是先把准备出的牌放到预览区？', 'PHASE PCPLAY TUTOR',
         [('先回岛面，想知道变化会落在哪些格', 'q'), ('先看出牌，想知道手上选择够不够用', 'r')]),
        ('两人都在选成长位置。你先标记想去的地块问朋友，还是让各自先选，等出完牌再一起看？', 'ONLINE PCCOOP PCPLAY',
         [('先标地块，想让我们两边的打算接起来', 'o'), ('先各选，等牌摆好了再聊会更具体', 'i')]),
        ('有一块枯萎很显眼，入侵牌列也快换下一张。你先查枯萎卡剩多少，还是先确认已知的下一轮地形？', 'STORE PHASE PCPLAY',
         [('先查余量，想知道岛还能留多少余地', 'r'), ('先看地形，想知道下一行提示落在哪儿', 'q')]),
    ]),
    ('数字岛给你留下的第一眼', '回顾三种实机画风、编号与动态背景音乐。', [
        ('你试过 3D 岛面和 2D 经典。后来想起这局，你记得的是能认清整板编号，还是岛在画面里真的像一座小岛？', 'STORE MAP PCMENU',
         [('更记得编号，想一个地块时不用来回找', 'q'), ('更记得小岛，山和海在画面里有层次', 'w')]),
        ('数字版会随着精灵和进程变换音乐。你更记得那段声音慢慢变了，还是最后记住的那个灵的画面？', 'STORE TUTOR PCPLAY',
         [('记得声音，开始没留意，后来听得出变化', 'c'), ('记得角色画面，选下一局时又想点开它', 's')]),
        ('你在主题岛和均衡岛各玩过一把。更想再看主题岛特殊的地形，还是回均衡岛试新精灵、留着熟地形？', 'STORE LAUNCH PCMENU',
         [('想回主题岛，同类地形挤在一起挺有意思', 'w'), ('想留均衡岛，地图熟了更容易看懂精灵的变化', 'r')]),
    ]),
    ('哪一轮的手牌你还记得', '回想真实的遗忘、成长轨及天赋预览。', [
        ('第一次拿主要能力丢掉一张旧牌时，你更记得终于摸到新能力，还是一直惦记那张被遗忘的牌？', 'POWERS PCPLAY TUTOR',
         [('新能力，看到新牌就想看看下轮能做什么', 'i'), ('被遗忘那张，少了它以后玩法也得跟着变', 't')]),
        ('你靠几张牌把天赋元素凑齐。之后更记得界面多亮了一档，还是那几张原本普通的牌正好能凑到一起？', 'PHASE POWERS PCPLAY',
         [('记得亮起来，第一次看懂这格要什么', 'q'), ('记得那几张牌，想下次自己再找个组合', 'c')]),
        ('把出牌轨推上去后，有一轮终于多打一张。你更记得那一格成长选择，还是多打这张以后整轮做了不同的事？', 'PHASE TUTOR PCPLAY',
         [('记得成长那格，几轮前就打算往这里走', 'y'), ('记得多做的事，手里选项多了挺有趣', 'i')]),
    ]),
    ('记得单控还是和人搭手', '复盘原版局单控多灵与同步交流。', [
        ('一个人控过两个灵后，你更记得两套牌恰好接上，还是一个人慢慢把成长、能量、出牌三步走顺？', 'STORE PHASE PCPLAY',
         [('记得两套牌接上，原来能凑出之前没想到的配合', 'c'), ('记得走顺，第二套也能自己照着想清楚', 'p')]),
        ('线上时你和队友都想点同一块地。后来更记得是谁先标出那一格，还是商量后两个人各改了什么？', 'ONLINE PCCOOP',
         [('记得标点，岛上那一下亮起来比打字直观', 'q'), ('记得彼此改了什么，话说开就能配上了', 'o')]),
        ('蔓生之林帮友方放下额外的灵迹。你更记得那个灵长起来的一刻，还是自己以后也想换过去试那套牌？', 'SPIRITS ONLINE PCPLAY',
         [('记得队友成长，那轮两个人从这里配合起来', 'o'), ('想试他的那套，原来另一张灵板有这么多事可做', 'i')]),
    ]),
    ('这局结束后还想看什么', '回顾自动结算、恐惧层级和游戏统计的意义。', [
        ('恐惧条推到下一档，数字版把岛的胜利条件更新了。你印象更深的是条跳过去，还是看懂新一档还要做什么？', 'STORE PHASE PCPLAY',
         [('记得条跳过去，那一轮突然觉得这局有希望', 'a'), ('记得新条件，点开核对以后才知道剩下什么', 'q')]),
        ('通关后数字版保留了记录。你最想留的是那个对手等级已经过了，还是回想一路选牌时临时改主意的地方？', 'LAUNCH PCMENU STORE',
         [('记得完成等级，之前定的那项总算过了', 'b'), ('记得改主意，一局下来好几次和开头想得不一样', 'i')]),
        ('没过的一局里，最后几个枯萎格很快连了起来。回头更想去看规则解释，还是重开一把试另一种成长顺序？', 'PHASE PCPLAY LAUNCH',
         [('先看规则，把哪一步让枯萎继续扩散弄清楚', 'q'), ('先重开，同一个灵还有一种成长没试过', 'p')]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (prompt, source_keys, choices) in enumerate(rows):
        key = 'primary' if index == 0 else f'alt-{index}'
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': key,
            'text': prompt,
            'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{source_key}' for source_key in source_keys.split()],
            'modes': [],
            'options': [{'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                        for letter, (label, signal) in zip('ABCD', ordered)],
            'design_purpose': purpose,
            'interpretation_boundary': '按 Steam Windows《灵迹岛》数字版的基础本体作答；没用过联机、进阶或题中精灵时可换题。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.spirit-island', '灵迹岛', ['steam-1236720'],
    'Handelabra Steam Windows 数字本体 v3.4.1（public 25813385）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('Steam 英文原名 Spirit Island，Windows 内置英文；《灵迹岛》为 Steam 同作中文玩家及中文桌游社群用名。',
           '只按数字基础本体八灵、主题岛、入侵者面板和游戏内选项。未纳入付费扩展、实体或模拟器附加操作。',
           '能力和选项对照规则书及官方或玩家实机。单人基础功能为主，合作场景限玩家经历。'),
)]
