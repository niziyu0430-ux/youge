from question_authoring import SIGNALS, pack


PREFIX = 'RGT1843760'
NEWS = 'https://steamcommunity.com/app/1843760/allnews/'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('STORE', 'Die of Death Games Steam Windows 本体', 'https://store.steampowered.com/app/1843760/?l=schinese', 'developer', '单人肉鸽塔防、随机拓路、抽卡、局后经验和永久成长。', 'Steam 标题英文，无官方中文界面。'),
    reference('BUILD', 'Steam Windows public 10956742', 'https://steamdb.info/app/1843760/depots/', 'store_build_history', '2023-04-07 Windows 默认构建，独立版本。', '不混开发中的二代或过期的 beta。'),
    reference('FINAL', 'Die of Death Games 1.3.2.0 官方公告', NEWS, 'developer', '保留 Touch Grass 第一视角和回主菜单。', '只作为最近更新仍可体验的替换。'),
    reference('FOUR', 'Die of Death Games 四路与分岔正式公告', 'https://steamcommunity.com/app/1843760/announcements/', 'developer', '一到四路起点、Splitsville、地面块、可晚砍提高金币的树。', '不使用暂时的愚人节改价。'),
    reference('MARCH', 'Die of Death Games March of the Monsters 规则公告', NEWS, 'developer', '怪物强化卡、玩家双抽、鬼屋金币依主塔血量上限。', '较早鬼屋消耗魔力的说法已被覆盖。'),
    reference('FOREVER', 'Die of Death Games Rogue Tower Forever 发布', 'https://steamdb.info/patchnotes/10421999/', 'developer', '胜局后可接无尽、逐关统计模式、分列金币收支。', '用正式发布的模拟 UI。'),
    reference('UI', 'Die of Death Games 结算和界面缩放补丁', 'https://steamdb.info/patchnotes/8182690/', 'developer', '结算收入名单、HUD 及主菜单缩放、矿物和房屋开局出现。', '不使用早版塔属性。'),
    reference('MANA', 'Die of Death Games 魔力重做公告', 'https://steamdb.info/patchnotes/8217612/', 'developer', '法力银行产出估算、新魔力体系和大学升级按钮。', '不依赖早版精确花费。'),
    reference('PERM', 'Windows 永久升级实际卡表', 'https://rogue-tower.fandom.com/wiki/Permanent_Upgrades', 'firsthand_gameplay', 'Card Draw 扩大候选、开局金币、主塔修复等经验升级。', '只采用本体最新仍有的标签。'),
    reference('MAP', 'Windows 地形与资源繁简实录', 'https://rogue-tower.fandom.com/wiki/Map_features', 'firsthand_gameplay', '地势、道路、有房屋／魔力水晶／铁矿脉／秘法神龛的地块。', '鬼屋的旧耗蓝信息不采纳。'),
    reference('SIPHON', '玩家实录中的魔力汲取器和银行', 'https://rogue-tower.fandom.com/wiki/Mana_Bank', 'firsthand_gameplay', '法力银行增加容量，汲取器在法力水晶邻格，Saving Accounts 提高储量。', '与官方更新交叉核对。'),
    reference('MINE', 'Windows 铁矿场实录', 'https://rogue-tower.fandom.com/wiki/Mine', 'firsthand_gameplay', '建筑依铁矿脉，增加主塔最大生命并提供修复机会。', '只采用物品界面描述。'),
    reference('UNI', 'Windows 大学研究页实录', 'https://rogue-tower.fandom.com/wiki/University', 'firsthand_gameplay', '大学建在神龛邻格，三条研究用金币提高触发机会。', '不采用研究计算建议。'),
    reference('PLAY', 'Rogue Tower Forever Windows 版实机', 'https://www.youtube.com/watch?v=gRG1jVLHgN8', 'firsthand_gameplay', '本体最新大更新的卡牌、无尽与缩放地图。', '未用武器实战。'),
    reference('GRASS', 'Windows Touch Grass 第一人称实机', 'https://www.youtube.com/watch?v=X1vaRYPoGiA', 'firsthand_gameplay', '模式的视角和菜单。', '本体自带。'),
    reference('CN', 'Steam 中文使用与简中评测', 'https://store.steampowered.com/app/1843760/Rogue_Tower/?curator_clanid=30188381&l=schinese', 'store_build_history', '简中评测已有 53 条，明确称肉鸽塔防。', '肉鸽塔防是类型释义。'),
]


SLOTS = [
    ('先开几路的地图', '按原作开局分路与特殊挑战取舍。', [
        ('单路起步已经熟了。你下一局试双路开场，还是留在单路，想把它完整打过一次？', 'STORE FOUR PLAY',
         [('试双路，想看看同时有两个起点的感觉', 'i'), ('留单路，这个模式还想亲手通一次', 'p')]),
        ('今天可以试三路，也能直接开四路。你先把三路认熟，还是好奇四路的地图会长成啥样？', 'FOUR STORE',
         [('从三路开始，增加一项变化就够这局试', 'r'), ('直接四路，愿意先看一下更大的场面', 'k')]),
        ('Splitsville 会在能分岔时必分。你现在开它，还是继续玩分岔会随机出现的普通局？', 'FOUR STORE',
         [('开 Splitsville，想看看最早能分出几路', 'i'), ('留普通，喜欢慢慢等地图翻出变化', 't')]),
    ]),
    ('下一块地图往哪里翻', '以每波点一处扩张、随机地块与视角为锚点。', [
        ('地图已经冒出两个扩展箭头。你接着翻一直在开的这一路，还是换到还没看过的另一边？', 'STORE FOUR MAP',
         [('继续开这边，想先看一条路能变成什么样', 'p'), ('换边翻，另一头的格子都还没碰过', 'w')]),
        ('路旁刚翻出一块带法力水晶的地。你先用这一块的资源，还是再翻一格，看看地图还给什么？', 'STORE MAP SIPHON',
         [('先用水晶，已经有个地方能做事了', 'r'), ('继续翻，想看旁边是不是另有一种地块', 'w')]),
        ('扩展方向还有两处。你先缩远读一遍已铺的路，还是按自己最想看到的一头直接开？', 'STORE PLAY MAP',
         [('先看整张图，想清楚两边各走到哪了', 'q'), ('直接开另一头，地图自己长出来才好玩', 'i')]),
    ]),
    ('这一笔经验怎么花', '用局外进度和永久解锁区分当前与长期偏好。', [
        ('结算给了经验。你先开一张没用过的建筑卡，还是先点永久开局金币？', 'STORE PERM MAP',
         [('开建筑，下局抽到就能试一项新东西', 'i'), ('点开局金币，以后每一局都能多一点余地', 'y')]),
        ('经验够点多一张候选牌，也够提早买主塔修复。你现在先选哪项永久升级？', 'STORE PERM',
         [('候选牌，想让每次翻到的东西多一点', 'i'), ('主塔修复，喜欢开局先留一个补救机会', 'r')]),
        ('解锁页还差一点经验才能开大学。你再攒一局，还是先点眼下经验够的小升级？', 'STORE PERM UNI',
         [('把经验留着，想先试原来看中的那个项目', 'y'), ('先点小升级，下一把就能感到一点变化', 'g')]),
    ]),
    ('这一波金币先拿还是后拿', '使用树、房屋和鬼屋三个经济情境。', [
        ('前几波翻到一棵树，晚砍会更值钱。你现在换金币，还是让它再长几个回合？', 'FOUR STORE PLAY',
         [('现在收，正想补眼前的金币缺口', 'g'), ('留几回合，想把这棵树留到更值钱时', 'y')]),
        ('新路边有普通房屋，也有一格自己想先用的高地。金币只够先做一处，你把钱放哪里？', 'MAP STORE',
         [('房屋边，想让每波金币多一项来源', 'y'), ('先用高地，想试这一格独有的效果', 'i')]),
        ('路边翻出坟墓，手里也已经能造鬼屋。你先造来加每波金币，还是把那笔钱投入已经开的项目？', 'MARCH MAP STORE',
         [('造鬼屋，想让后面多一处金币进账', 'y'), ('投已有项目，做了一半的事先接着做', 't')]),
    ]),
    ('魔力表现在差的是哪项', '在虚构法力容量、产量和局内卡牌之间做取舍。', [
        ('想补魔力，地图旁刚好有水晶。你用汲取器加产量，还是先攒金币开能加容量的银行？', 'MANA SIPHON MAP',
         [('做汲取器，想先看到每秒回得多一点', 'g'), ('留给银行，想先把一整条容量做宽', 'y')]),
        ('法力银行面板显示的产量比想象中低。你先看银行的说明，还是开下一波确认实际涨得有多慢？', 'MANA SIPHON PLAY',
         [('看说明，想找到银行这一项究竟跟什么有关', 'q'), ('开下一波，实际看一会才知道够不够用', 'i')]),
        ('翻到能加法力银行容量的 Saving Accounts。你拿这一张，还是选这局原本想开的其他牌？', 'STORE SIPHON MANA',
         [('拿 Saving Accounts，前几波已经碰到容量不够', 'r'), ('照旧选，先把想试的牌组凑起来', 't')]),
    ]),
    ('给大学钱还是做眼前的事', '在秘法神龛、研究和虚拟主塔生命间分配。', [
        ('刚翻出秘法神龛，也有建大学的卡。你要现在投入研究，还是先把金币留给已经在用的设施？', 'UNI MANA FOREVER',
         [('先建大学，想多留几回合等研究出来', 'y'), ('先管已有设施，研究能等手头宽松些', 't')]),
        ('大学的几条研究都能投资。你把钱先集中在已经投过的一栏，还是分一点给另一栏碰碰运气？', 'UNI MANA FOREVER',
         [('继续同一栏，想看看集中以后多久出成果', 'p'), ('投另一栏，想多看一项研究的结果', 'i')]),
        ('铁矿脉旁的位置够建矿场，秘法神龛旁也空着。金币只够先起一边，你先顾哪个？', 'UNI MINE MAP',
         [('先矿场，这局主要想把主塔的生命上限做稳', 'r'), ('先大学，想给后几波的研究多留些时间', 'y')]),
    ]),
    ('翻牌页要新牌还是熟牌', '按随机升级、解锁和怪物双抽模式作不同选择。', [
        ('同一手牌里能开一种新设施，也能把已经有的升一下。你这波拿哪张？', 'STORE PLAY',
         [('开新设施，想让这轮还能试别的东西', 'i'), ('升级现有，刚好能继续用前面选过的牌', 't')]),
        ('开了怪物行军（March of the Monsters）。除了给怪物选强化，你这次还能拿两张。先想自己拿什么，还是先读怪物那栏？', 'MARCH STORE',
         [('先看自己拿的牌，已经想好要凑什么', 'g'), ('先读怪物的变化，知道规则再选更顺手', 'q')]),
        ('抽牌里有张一直没等到的大学，也有马上能用的熟牌，图上还没见到神龛。你赌后面会翻出一座，还是选熟牌？', 'STORE MAP UNI',
         [('选大学，想用这一局等一次机会', 'k'), ('拿熟牌，有用的地块已经在眼前', 'r')]),
    ]),
    ('这轮过后往哪里接', '用结算、无尽和正式第一视角入口安排续玩。', [
        ('终于过了这一轮，可以接着开无尽。你保留现在这张地图继续，还是收下结果换一把新的？', 'FOREVER STORE PLAY',
         [('接无尽，想知道这局走得最远能到哪儿', 'p'), ('开新的，想看看地图和卡牌会怎样重新发', 'i')]),
        ('金币统计能分开看不同来源。你留在这里翻一翻房屋收入，还是直接去用结算经验开新卡？', 'FOREVER UI STORE MAP',
         [('翻统计，想看房屋那一项究竟占多少', 'q'), ('去开卡，趁这局结束开始准备下局', 'g')]),
        ('现在回到主菜单。你点 Touch Grass 换第一人称看看世界，还是维持原本俯视开新一局？', 'FINAL GRASS STORE',
         [('去看第一人称，地图在身边时一定不一样', 'w'), ('照样开，喜欢俯视下一眼看清整张图', 't')]),
    ]),
    ('回想一张越长越大的图', '回顾第一处分岔、地标和程序地图带来的体验。', [
        ('一局地图第一次从一条路分成两条，你更记得形状突然变了，还是发现原来开的方向还能继续？', 'STORE FOUR PLAY',
         [('图形变了，那两条路在画面上特别显眼', 'w'), ('旧路还能接，喜欢把手头做了一半的接完', 't')]),
        ('第一次翻出带秘法神龛的格子，你更记得地上那个东西的样子，还是看到它就能做大学的惊喜？', 'MAP UNI STORE',
         [('记得它的样子，翻地块好玩就在经常有这种事', 'w'), ('记得开大学，手上的牌终于有用途了', 'g')]),
        ('玩过 Touch Grass 后，你更记得站在草地上的感觉，还是回到俯视后一眼看清道路的反差？', 'FINAL GRASS STORE',
         [('记得草地，突然有种进了小模型的感觉', 'w'), ('记得俯视，整张图一摆开更容易读', 'q')]),
    ]),
    ('算过一次的账最记得哪项', '回忆游戏的金币、魔力与主塔血量反馈。', [
        ('有棵树留了很久才砍掉。你更记得一下拿到金币的数额，还是好几次本来急用钱都忍住了？', 'FOUR STORE',
         [('记得数额，攒这么久看到结果很爽快', 'g'), ('记得忍住，那时就在猜还能留多久才合适', 'y')]),
        ('建了第一座法力银行之后，你更记得上限终于变大，还是法力一波里再也没像之前掉到底？', 'MANA SIPHON STORE',
         [('记得上限变大，面板一改就感觉到投入有效', 'g'), ('记得这一波够用，之前缺的东西终于稳定', 'r')]),
        ('有次矿场让主塔生命上限变高。你更在意那栏数字涨了，还是后来鬼屋带来的钱也变多？', 'MINE MARCH FOREVER',
         [('先记得主塔变了，手头能留一点自己的余地', 'r'), ('先记得鬼屋收入，两个建筑接在一起很有意思', 'q')]),
    ]),
    ('记得这一页牌还是那一次升级', '复盘局内卡序、永久解锁与大学研究的不同成就感。', [
        ('用了永久抽牌升级以后，你更喜欢每次多看一个选择，还是终于抽齐一直想连起来的两张牌？', 'STORE PERM PLAY',
         [('多一个选择，想换玩法的时候手里有余地', 'i'), ('抽齐两张，自己惦记的组合终于可以试', 'p')]),
        ('新解锁一项设施后，在下一局真的抽到了它。你更记得解锁页上的经验用完了，还是新设施第一次出现在地图上？', 'STORE PERM PLAY',
         [('记得解锁，我前面打的几轮终于攒够了', 'g'), ('记得它出现在图上，原来它安在这儿挺有趣', 'w')]),
        ('大学等了几轮终于出了研究。你更记得那项成功提示，还是自己下一局又留了一笔金币给大学？', 'UNI MANA FOREVER',
         [('记得提示，等那么久终于看到面板有变化', 'q'), ('记得留金币，后来想把同样的办法再试一次', 'y')]),
    ]),
    ('收了局之后还想试什么', '用后期统计与挑战规则回顾玩法。', [
        ('结算能切总统计和逐关统计。后来想起那一局，你会更在意整轮总数，还是中间变化最大的一波？', 'FOREVER UI PLAY',
         [('看总数，我更关心整局最后能做到什么', 'g'), ('看那一波，想认出数值到底从哪里变的', 'q')]),
        ('初次在怪物行军选过双方的牌。你印象更深的是能拿两张好用的牌，还是每一轮也亲手给怪物加了一项？', 'MARCH PLAY',
         [('两张牌，一轮能凑起以前要分两次拿的东西', 'i'), ('给怪物加东西，几次取舍让这局记得特别牢', 'k')]),
        ('把一局胜利接进无尽后，你先想起最早的通关结果，还是多出来的那几轮怎样走到了更远？', 'FOREVER PLAY STORE',
         [('第一次的胜利，先前想做到的已经完成了', 'g'), ('再往后推的几轮，想看极限到底在哪里', 'p')]),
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
            'interpretation_boundary': '按 Steam Windows Rogue Tower 初代游戏作答。没有体验过题中的卡牌、无尽或其他模式时可换题。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.rogue-tower', 'Rogue Tower（肉鸽塔防）', ['steam-1843760'],
    'Steam Windows 初代 v1.3.2.0（public 10956742）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('本作官方 Steam 名 Rogue Tower，英文界面，有 53 条简中评测。中文括注是类型，不是官译。',
           '题目用四路、分岔、局外升级、大学、资源、无尽和当前已保留的第一视角。',
           '原作和后续更新的内容可用，另售原声、早年临时测试与开发中的续作不在题面。'),
)]
