from question_authoring import SIGNALS, pack


PREFIX = 'DOW13556750'
NEWS = 'https://steamcommunity.com/app/3556750/allnews/'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('STEAM', 'Relic Steam 简中终极版商品页', 'https://store.steampowered.com/app/3556750/Warhammer_40000_Dawn_of_War__Definitive_Edition/?l=schinese', 'developer', '初代重制，四个战役、九个阵营、简中界面和字幕、宽屏和重制光影。', '商店标题用英文，简中正文使用终极版。'),
    reference('BUILD', '终极版 Windows public 25304646', 'https://steamdb.info/app/3556750/depots/', 'store_build_history', '2026-09-17 Steam Windows 正式分支。', '旧周年版 4570 另有构建。'),
    reference('PATCH', 'Relic Steam 正式终极版 2.10.3 及历次更新', NEWS, 'developer', '2.10.3 修复旧战役错误，2.9.0 更新编组选项，2.7.0 重载恢复环境乐。', '仅使用非战术性界面和音画更新。'),
    reference('INTERVIEW', 'Warhammer 官方访问终极版设计总监', 'https://www.warhammer-community.com/en-gb/articles/ju2lidts/interview-with-design-director-of-dawn-of-war-definitive-edition/', 'developer', '旧镜头距离仍在、靠近细节与放远的空间、各战役集中。', '作为重制版实装来源，不引用武器细节。'),
    reference('TRAIN', 'Relic 初代 Windows 说明书', 'https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4570/manuals/DOW1_ESD_MANUAL_UK.pdf?t=1750948362', 'developer', '教程、单人剧情、遭遇战、简报、涂装与资源。', '只用终极版保留在界面的内容。'),
    reference('BASESCENE', 'Steam 终极版塔尔塔罗斯剧情录屏', 'https://www.youtube.com/watch?v=5Qcfog6wp6E', 'firsthand_gameplay', '加百列、血鸦、伊萨多、塔尔塔罗斯主线镜头和角色变化。', '不描述任何暴力过程。'),
    reference('WINTER', '终极版冬季突击 PC 剧情实录', 'https://www.youtube.com/watch?v=NBD6qWpQy48', 'firsthand_gameplay', '洛恩五号，秩序和混乱的两套角色，史特恩及塔尔迪尔的结尾。', '只问剧情选择和演出。'),
    reference('BRANCH', '冬季突击战役分支实玩资料', 'https://www.warhammer-guide.ru/wiki/Dawn_of_War_Campaign.html', 'firsthand_gameplay', '冬季突击后段可在同阵营两族之间换视角，末章由走成的路线决定。', '不问分支中的战斗操作。'),
    reference('DARK', 'Relic 黑暗圣战官方 Windows 手册', 'https://shared.fastly.steamstatic.com/store_item_assets/steam/apps/4580/manuals/DOW1DC_ESD_MANUAL_UK.pdf?t=1769189234', 'developer', '克诺诺斯、指挥官、行星征用资源、荣誉卫队列表、领区说明。', '只使用终极版继续实装的菜单。'),
    reference('ARCHIVE', 'PC 实玩：克诺诺斯地图档案和开场', 'https://warhammer40k.wiki.gg/wiki/Dawn_of_War%3A_Dark_Crusade', 'firsthand_gameplay', '区域档案、七方开场、太空死灵与钛星人在同一地图。', '仅问角色和档案。'),
    reference('DARKPLAY', '终极版《黑暗圣战》PC 实玩', 'https://www.pcgamer.com/games/strategy/dawn-of-war-definitive-edition-is-the-best-way-to-play-the-best-rts-today/', 'firsthand_gameplay', '重制版仍含七方克诺诺斯战役、区域变化与新镜头。', '只问地图页、故事和视觉表现。'),
    reference('SOUL', 'Relic 灵魂风暴官方 Windows 手册', 'https://shared.fastly.steamstatic.com/store_item_assets/steam/apps/9450/manuals/DOW1SS_ESD_MANUAL_UK.pdf?t=1726775179', 'developer', '单人和遭遇战、战斗修女、黑暗灵族、涂装器、信仰。', '仅用虚构资源和选择面板。'),
    reference('SOULMAP', 'PC 灵魂风暴行星和分支面板实录', 'https://www.warhammer-guide.ru/wiki/Dawn_of_War_Campaign.html#Soulstorm_Campaign', 'firsthand_gameplay', '考拉瓦的多行星图、行星征用和领袖装备。', '采用战役界面，排除跨图进攻方法。'),
    reference('DEPLAY', 'PC Gamer 终极版实玩和四战役菜单', 'https://www.pcgamer.com/games/strategy/dawn-of-war-definitive-edition-may-be-a-sparing-remaster-but-its-still-the-best-way-to-revisit-one-of-the-greatest-rts-series-ever-created/', 'firsthand_gameplay', '统一战役菜单、重制后视野、细节、影子、伊萨多。', '只问实见功能，不要求玩过旧版。'),
    reference('PAINT', '终极版涂装与镜头 PC 实机', 'https://www.youtube.com/watch?v=c4IGlm3XgvE', 'firsthand_gameplay', '涂装器中的徽记、旗帜和颜色预览，镜头能再拉远。', '不要求导入文件或改模组。'),
    reference('KEYS', '终极版 PC 玩家按键预设实测', 'https://steamcommunity.com/app/3556750/discussions/0/605290412319505645/', 'firsthand_gameplay', '经典、现代和网格预设；Classic 在设置可选。', '不使用手改配置。'),
    reference('ACH', 'Relic Steam 终极版成就', 'https://steamcommunity.com/stats/3556750/achievements/', 'developer', '各战役不同结局和篇章成就，终极版单独统计。', '只从成就确认可回看的内容。'),
]


SLOTS = [
    ('一张菜单先开哪篇', '用终极版四战役和单人入口做三种开局选择。', [
        ('第一次打开终极版的战役菜单，你先看塔尔塔罗斯的血鸦原篇，还是洛恩五号的《冬季突击》？', 'STEAM DEPLAY TRAIN WINTER',
         [('看血鸦，想从加百列的故事开始', 's'), ('看冬季突击，想先看看冰雪星球', 'w')]),
        ('《黑暗圣战》和《灵魂风暴》都能直接选。你先看克诺诺斯的区域地图，还是考拉瓦的多行星图？', 'STEAM DARK SOULMAP DEPLAY',
         [('开克诺诺斯，想把一个地方慢慢认熟', 't'), ('去考拉瓦，一档里能看到几个星球更有意思', 'w')]),
        ('第一次接触初代终极版，想先弄懂征用和电力。你开教程，还是进一局单人遭遇战自己试？', 'TRAIN DEPLAY STEAM',
         [('开教程，有人介绍这两栏比较容易记', 'q'), ('开遭遇战，想自己试几种建筑看到变化', 'i')]),
    ]),
    ('塔尔塔罗斯这段先看哪里', '用血鸦原篇的角色、任务简报和重制存档演出。', [
        ('读完塔尔塔罗斯的关卡简报，画面又回到基地。你先确认这一关的目标，还是点开基地看看手头的资源？', 'TRAIN BASESCENE',
         [('先看目标，知道接下来做哪件事更踏实', 'q'), ('先看资源，想知道基地现在能修些什么', 'g')]),
        ('加百列和伊萨多对话刚结束。你接着玩下一章，还是先暂停，把这段两人的关系想明白？', 'BASESCENE DEPLAY',
         [('接着玩，想趁现在还记得他们说过什么', 'f'), ('停一会儿，回想伊萨多为什么这样说', 's')]),
        ('回到塔尔塔罗斯的旧档，终极版会重新响起环境配乐。你留原来的音量先听一会儿，还是压低音乐专心听对白？', 'PATCH STEAM TRAIN',
         [('先听环境乐，想找回刚读档时的感觉', 's'), ('压低音乐，几句人物对白我之前没听清', 'p')]),
    ]),
    ('冬季突击的两条路', '用洛恩五号的秩序/混乱分流、双角色与分支结尾。', [
        ('《冬季突击》刚开档，你想看帝国卫队和艾达灵族的秩序线，还是欧克蛮人和混沌的混乱线？', 'WINTER STEAM TRAIN',
         [('选秩序，想知道两个名义上同路的阵营各在想什么', 'o'), ('选混乱，想看看他们为什么也找上那颗星球', 'i')]),
        ('《冬季突击》秩序线能换视角时，你想继续看史特恩将军，还是切去先知塔尔迪尔那边？', 'BRANCH WINTER',
         [('留史特恩，想把将军这边的故事走到底', 't'), ('切塔尔迪尔，想看她究竟掌握了什么', 'p')]),
        ('《冬季突击》玩完了秩序的一条结尾。你下次补秩序的另一个结尾，还是换成还没开的混乱线？', 'BRANCH WINTER ACH',
         [('在秩序里补另一个结尾，看同一段能差多少', 'c'), ('直接换混乱线，想看一组完全不同的人物', 'w')]),
    ]),
    ('克诺诺斯地图先办什么', '用原阵营选择、领区档案和游戏内点数界面问取舍。', [
        ('《黑暗圣战》开新档，你先选太空死灵看它们醒来，还是选钛星人看他们那段开场？', 'DARK ARCHIVE DARKPLAY STEAM',
         [('选太空死灵，好奇它们醒来后怎么看这颗星球', 'i'), ('选钛星人，想知道他们为什么会留在克诺诺斯', 's')]),
        ('克诺诺斯地图上刚亮起一个区域档案。你先读它，还是先打开指挥官页看新解锁了什么？', 'DARK ARCHIVE',
         [('读区域档案，看看刚去过的地方原来发生过什么', 's'), ('看指挥官页，想让拿到的东西早点用上', 'q')]),
        ('《黑暗圣战》征用点只够买一项。你先开刚解锁的荣誉卫队名额，还是先留点数给下一回合？', 'DARK DARKPLAY',
         [('现在开，想让指挥官名单先多一个名字', 'b'), ('先存点数，下一回合还会有别的地方能花', 'y')]),
    ]),
    ('考拉瓦开档先认识什么', '从灵魂风暴的独有角色、行星和角色装备切入。', [
        ('初玩《灵魂风暴》，你先看战斗修女的信仰栏，还是从黑暗灵族的开场认识这个阵营？', 'SOUL STEAM DEPLAY',
         [('先看修女，之前没接触过这套资源', 'p'), ('看黑暗灵族，想先见见这回的新角色', 'w')]),
        ('《灵魂风暴》刚进入考拉瓦总图。你先点开自己的行星细看，还是扫一遍几颗星球各有什么地方？', 'SOULMAP STEAM',
         [('看自己的行星，先把这一块记熟', 't'), ('先扫全图，想知道还有什么地方没见过', 'w')]),
        ('《灵魂风暴》领袖页刚满足了一条装备条件。你先点开装备外观，还是看下一项的解锁要求？', 'SOULMAP SOUL',
         [('试外观，想看看领袖现在长什么样', 'b'), ('看下一项，想知道还差什么才能继续开', 'c')]),
    ]),
    ('涂装器怎么留下自己的样子', '以不同的涂装部位和保留方式，覆盖终极版可见界面。', [
        ('给血鸦做涂装时，你先保留经典红色再改一处小细节，还是从主色开始重新配？', 'PAINT TRAIN PATCH',
         [('留经典红，想一眼就认出血鸦', 't'), ('先换主色，想做个只在自己档里有的版本', 'b')]),
        ('终极版涂装页可以看徽记和旗帜。你先把徽记定下来，还是先给旗帜配一套颜色？', 'PAINT TRAIN',
         [('先定徽记，之后可以照着它配其他部分', 'p'), ('先做旗帜，我想先看到大块颜色搭在一起', 'b')]),
        ('终极版涂装器里，你已经有一套艾达灵族的配色。再想做一套时，你留下两套，还是修改现有那套？', 'PAINT TRAIN PATCH',
         [('留两套，想回头比较哪一套更合眼', 'c'), ('改现成的，上一次已经接近我想要的样子', 't')]),
    ]),
    ('重制版界面这次怎么调', '用玩家自己能选择的镜头、按键预设和新版编组。', [
        ('在终极版重玩塔尔塔罗斯，可以用旧镜头距离，也能拉得更远。你更想怎么开？', 'INTERVIEW STEAM DEPLAY',
         [('用旧距离，想从眼熟的大小看原来的场景', 't'), ('拉远一点，想一眼看到之前要来回拖的地方', 'w')]),
        ('打开终极版按键预设。你先试网格布局，还是用经典布局找回熟悉的菜单位置？', 'KEYS DEPLAY',
         [('试网格，希望不同功能能按同一张格子记', 'r'), ('用经典，熟悉的那一套点着顺', 't')]),
        ('终极版设置里有新版编组选项。你先打开试试这个游戏里的选组操作，还是沿用旧版选组习惯？', 'PATCH TRAIN',
         [('开新版，想看看重做的界面用着是否顺手', 'i'), ('留旧习惯，已习惯菜单里几组各放哪', 't')]),
    ]),
    ('在菜单里还想补什么', '用终极版成就、剧情入口和近期修复覆盖游玩收尾。', [
        ('克诺诺斯一个阵营通关后，终极版给了成就。你去看别的阵营有哪些结局成就，还是现在就开下一档看开场？', 'ACH DARK DEPLAY',
         [('看成就，想先找还有哪些结局没收', 'c'), ('先开档，想知道这几个阵营当时怎么来到这里', 's')]),
        ('进《灵魂风暴》的新档前，大厅能直接去选战役。你先看阵营简介，还是回统一菜单翻一眼其他三篇？', 'DEPLAY SOUL STEAM',
         [('留在选阵营页，想先看清每支的来历', 'p'), ('回统一菜单，想把几场战役先排个顺序', 'r')]),
        ('终极版更新修好了《冬季突击》混乱线第四关的开场问题。回老档时你先看这段过场，还是先另开一档比较另一个视角？', 'PATCH WINTER BRANCH',
         [('回老档，这段卡住之后一直没有看完', 's'), ('开另一档，想看看故事从另一个角色开始会怎样', 'w')]),
    ]),
    ('早两段故事留下什么', '原篇和冬季突击的三处人物与景物回忆。', [
        ('回想塔尔塔罗斯，你更记得加百列和伊萨多的一段对话，还是刚降到那颗星球时看见的场景？', 'BASESCENE STEAM DEPLAY',
         [('记得两个人，有些话听完以后会想再听一遍', 'o'), ('记得星球画面，刚开的一眼和后面很不一样', 'w')]),
        ('《冬季突击》最留在脑海的是洛恩五号的雪，还是塔尔迪尔第一次登场？', 'WINTER STEAM',
         [('记得雪，整颗星球的颜色一眼就认得', 'w'), ('记得塔尔迪尔，想知道她没说出的那部分', 's')]),
        ('《冬季突击》混乱线打通后，你更想重看欧克蛮人的戈古兹，还是混沌一方的克鲁尔？', 'WINTER BRANCH STEAM',
         [('看戈古兹，主要想再听他怎么看这件事', 'o'), ('看克鲁尔，想把那条分支的后续看全', 'p')]),
    ]),
    ('克诺诺斯地图怎么记住的', '回看黑暗圣战的地貌、区域档案、指挥官肖像。', [
        ('回想在《黑暗圣战》玩过的几档，你更想翻一处领区的背景档案，还是看不同阵营开场怎么讲同一颗星球？', 'DARK ARCHIVE DARKPLAY',
         [('看背景档案，有些地方读过之后更好认', 'p'), ('看阵营开场，想听不同角色各讲一遍', 's')]),
        ('打开克诺诺斯的完结档，你先找的是荣誉卫队里印象最深的队伍，还是地图上第一块认熟的区域？', 'DARK DARKPLAY',
         [('看队伍，一看到名字就记得什么时候开的', 'o'), ('看区域，想看看当初从地图哪个角起步', 'w')]),
        ('《黑暗圣战》第一次解锁指挥官的装饰，你记住的是肖像变了，还是面板上那排本来空着的格子开始填满？', 'DARK ARCHIVE',
         [('记得肖像，玩到后来想再看他一开始什么样', 's'), ('记得那排格子，一个一个点亮很好记', 'c')]),
    ]),
    ('考拉瓦哪一幕想再看', '用灵魂风暴的信仰、阵营和行星图做三道回顾。', [
        ('《灵魂风暴》的战斗修女档里，你先想起信仰第一次出现在面板上，还是第一次听她们的开场对白？', 'SOUL STEAM',
         [('想到信仰，这个数字以前的阵营里没见过', 'p'), ('想到对白，她们刚开始说的那几句有印象', 's')]),
        ('在考拉瓦打开过几颗星球后，你更想回看一张行星地表，还是整个星系都看得到的总图？', 'SOULMAP STEAM DEPLAY',
         [('看地表，最想回到那一颗记住地貌的行星', 'w'), ('看总图，从上面看才想得起当初走到哪了', 'g')]),
        ('体验过《灵魂风暴》的两个新阵营后，你更想再看黑暗灵族的开场样子，还是战斗修女的涂装？', 'SOUL STEAM PAINT',
         [('看黑暗灵族，第一次选他们时很多东西看着新鲜', 'i'), ('看修女的涂装，喜欢当时搭出来的配色', 'b')]),
    ]),
    ('终极版哪些变化最顺眼', '只回顾独立终极版的宽屏、镜头、涂装与合并入口。', [
        ('在终极版第一次拉近看人物，你先留意盔甲纹理，还是地面和建筑的光影？', 'INTERVIEW STEAM DEPLAY',
         [('看盔甲，靠近能认出好几个旧模型的小地方', 'c'), ('看光影，整个场景换光时的样子更留得住', 'p')]),
        ('用过终极版大视野后，更想留整个虚构基地的截图，还是用近镜留下自己配色的一队人？', 'INTERVIEW PAINT STEAM',
         [('留全图，能看见当初那片地方是怎么排的', 'g'), ('留下配色，从近处才认得出自己画的样子', 'b')]),
        ('四篇战役都在终极版菜单里。你回头最常打开塔尔塔罗斯的线性故事，还是克诺诺斯的自由区域图？', 'STEAM DEPLAY DARKPLAY',
         [('塔尔塔罗斯，想再跟熟人把故事走一遍', 's'), ('克诺诺斯，换个阵营就能沿自己的顺序看', 'i')]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (key, (prompt, source_keys, choices)) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows, strict=True)):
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
            'interpretation_boundary': '按 Steam Windows 2025 初代终极版对应的战役和设置作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.dawn-of-war-i-definitive', '战锤40K：战争黎明 终极版', ['steam-3556750'],
    'Steam Windows 2025 初代终极版（public 25304646）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('Steam App 3556750，简体中文版正文称终极版。含初代原篇、冬季突击、黑暗圣战与灵魂风暴。',
           '按终极版四战役菜单、加长视野、旧距离、换装、预设及免费正式补丁写题。',
           '排除旧周年版 4570、二代 15620、模组和联机必需内容。'),
)]
