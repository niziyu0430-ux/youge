from question_authoring import SIGNALS, pack


PREFIX = 'AOW3226840'
GUIDE = 'https://www.civwebring.de/other/Tutorial%20AoW%203.pdf'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('STEAM', 'Triumph Studios Steam 本体', 'https://store.steampowered.com/app/226840/Age_of_Wonders_III/?l=schinese', 'developer', 'Windows、两条主线、六种原版种族和职业、随机地图、语言范围。', 'Steam 无原生简中界面。'),
    reference('BUILD', 'Steam Windows public 3725425', 'https://steamdb.info/app/226840/depots/', 'store_build_history', '2019-04-10 正式 Windows 构建。', '不含后续作品或可选资料片。'),
    reference('ABOUT', 'Paradox 正式玩法总览', 'https://www.paradoxinteractive.com/games/age-of-wonders-iii/about', 'developer', '城市领域、定居点、奇幻地形法术、英雄、书中研究、地图及双视角战役。', '只用正式本体。'),
    reference('POSEIDON', 'Triumph 正式 V1.8 更新公告', 'https://steamcommunity.com/app/226840/announcements/', 'developer', 'Triumph 发布本体 1.8，正式水上玩法更新。', '排除测试期内容及外部账户功能。'),
    reference('CN', '简中玩家实玩成就指南《奇迹时代3》', 'https://steamsolo.com/guide/3-age-of-wonders-iii-2/', 'firsthand_gameplay', 'PC 通名《奇迹时代3》、大德鲁伊等通用名和本体成就。', '只用于中文术语，题中机制另有官方或实机依据。'),
    reference('ELF', 'PC 实玩｜精灵宫廷第二章承诺之地', 'https://www.youtube.com/watch?v=5yb1Xn819g4', 'firsthand_gameplay', '桑德伦与雷斯卡前往拉里克什为龙人找家园及地图界面。', '地名和人名为常用音译。'),
    reference('COURT', 'PC 实玩｜精灵宫廷开场与路线记录', 'https://steamcommunity.com/app/226840/discussions/0/611698195148276547/', 'firsthand_gameplay', '桑德伦、雷斯卡和原版精灵阵营的关卡流程。', '只用故事与地图。'),
    reference('COMMON', 'PC 实玩｜爱德华的联邦第一章', 'https://www.youtube.com/watch?v=KYcEeB0lbCI', 'firsthand_gameplay', '爱德华·波特史密斯、联邦战役界面和叙事视角。', '不采用实玩中的战斗步骤。'),
    reference('RMG', 'Triumph 实机｜大德鲁伊和随机地图', 'https://www.youtube.com/watch?v=k5wJjZdngoE', 'developer', '岛屿、陆地、地底随机地图与大德鲁伊的原生玩法。', '不套用第四代世界设定。'),
    reference('CHOOSE', '本篇 PC 角色创建实机图示', f'{GUIDE}#page=13', 'firsthand_gameplay', '领袖种族、职业、元素与通用专精，创建画面。', '只提正式本体职业与专精。'),
    reference('CITY', '原版城市管理实际界面', 'https://www.youtube.com/watch?v=slrT2JVrSlI', 'firsthand_gameplay', '城镇产出、房屋、黄金、研究、队列、城市单位。', '不依赖付费建筑。'),
    reference('DB', '实玩数据记录｜龙人城市设施', 'https://minionsart.github.io/aow3db/', 'firsthand_gameplay', '造住房、生产商品、储藏室、实验室、观测站、基本航海和物品工坊。', '只用本体城镇基础，工坊用于独立局。'),
    reference('LAND', 'PC 实玩｜城市领域、资源点、定居者和地形', 'https://steamcommunity.com/sharedfiles/filedetails/?id=2729379197', 'firsthand_gameplay', '金矿与魔力节点、领地增长、住房、城市地形适应和法术。', '仅引用有证据的经济内容。'),
    reference('MAGIC', 'PC 实玩｜研究书和技能转移', 'https://www.youtube.com/watch?v=fUtFlb3d5lM', 'firsthand_gameplay', '研究候选、帝国技能、法力、地图法术与快捷界面。', '视频发在资料片之前。'),
    reference('SPEC', 'PC 实玩｜AoW III 基础专精', 'https://steamcommunity.com/sharedfiles/filedetails/?id=247323957', 'firsthand_gameplay', '拓展者的成长技能、探险家的视野与建角选项。', '过滤 Wild Magic 与后续资料片专精。'),
    reference('DIP', 'Triumph v1.5 免费更新和属邦', 'https://store.steampowered.com/news/posts/?appids=226840&enddate=1434040828&feed=steam_community_announcements', 'developer', '独立城市属邦、种族关系和随机地图，普通本体玩家可用。', '排除 Eternal Lords 的死灵法师与付费战役。'),
    reference('VASSAL', 'Windows 实玩｜属邦和直管城', 'https://steamcommunity.com/app/226840/discussions/0/133256959381378557/', 'firsthand_gameplay', '维持属邦收贡或接管城市产线，属邦有时发布任务。', '无需针对其他玩家的现实建议。'),
    reference('HERO', 'PC 实机｜领袖和英雄成长、物品栏', 'https://www.youtube.com/watch?v=Dr4zduJvMSg', 'firsthand_gameplay', '英雄技能点、同职业不同搭配、英雄物品与城市界面。', '只用这个视频中可与首发版本对照的机制。'),
    reference('FORGE', 'Steam 本篇成就｜角色与物品工坊', 'https://steamcommunity.com/achievements/226840', 'developer', '自定义领袖、工坊做物品、研究技能及不同职业。', '不使用资料片新增成就来证明本体玩法。'),
    reference('EDITOR', 'Triumph 本篇地图编辑器官方演示', 'https://www.youtube.com/watch?v=vDuGjoB3jgk', 'developer', '地图编辑器地形笔刷、图层、物体摆放、场景制作。', '只用 PC 内置制图。'),
]


SLOTS = [
    ('这次想沿哪条路开始', '两个正式本体故事和随机地图提供不同进入方向。', [
        ('第一次玩《奇迹时代3》，你先跟桑德伦走精灵宫廷，还是从爱德华的联邦故事开始？', 'STEAM BUILD ABOUT CN ELF COMMON',
         [('选桑德伦，想看看精灵为什么离开联邦', 's'), ('选爱德华，想先看看新上任的人怎么面对命令', 'o')]),
        ('精灵宫廷刚到《承诺之地》。你先看雷斯卡要做的任务，还是先看看拉里克什的地图？', 'ABOUT ELF COURT',
         [('先看任务，想知道找家园现在差哪一步', 'q'), ('先看地图，想看看龙人会住在什么地方', 'w')]),
        ('主菜单能开独立场景，也能生成一张随机图。这次你想看别人设计好的地图，还是选参数开一张？', 'RMG ABOUT STEAM',
         [('选独立场景，想看看这张图本来怎么写', 's'), ('自己生成图，拿到陌生地形再决定玩什么', 'w')]),
    ]),
    ('新领袖这回怎么选', '用本体职业、种族和专精的不同配置问玩法偏好。', [
        ('新档沿用你常玩的矮人。职业在大德鲁伊和术士之间，你想先试哪位？', 'ABOUT RMG CHOOSE CN',
         [('选大德鲁伊，想看看这一套自然法术怎么用', 'w'), ('选术士，想把法术那张研究页玩透', 't')]),
        ('创建领袖只剩一个专精空位。你选能帮城市长大的拓展者，还是选擅长开视野的探险家？', 'CHOOSE SPEC ABOUT',
         [('选拓展者，先让城里的增长接上', 'g'), ('选探险家，开图时想多看到一点', 'w')]),
        ('自建龙人领袖时，职业和专精已选完。你再配一套外观，还是直接用当前造型开始？', 'CHOOSE HERO FORGE',
         [('配外观，想一看见就认得是自己那位龙人', 'r'), ('直接开，我想赶紧看职业在地图里怎样用', 'f')]),
    ]),
    ('这座城的生产排什么', '以人口、知识与黄金的不同正式 UI 问城区取舍。', [
        ('小城人口涨得慢。你先把队列设为造住房，还是建能长期增加人口的储藏室？', 'CITY LAND DB',
         [('先造住房，让城里这几回合快些长人', 'q'), ('建储藏室，等后面几回合一直受益', 'g')]),
        ('龙人城的队列能排实验室，也能排人口设施。你先补研究点，还是先让城长大？', 'CITY LAND MAGIC DB',
         [('先建实验室，想早点打开下一个研究', 'p'), ('先添人口设施，想让这座城多一圈地', 'g')]),
        ('一座城的金币收入吃紧。你切到生产商品，还是留在原工程，等这个建筑先完成？', 'CITY LAND DB',
         [('生产商品，先把眼下缺的金币补一点', 'f'), ('把建筑做完，这笔生产已经排了一阵', 'q')]),
    ]),
    ('第一座城外的新地块', '使用第三代领域、产出和城市舒适度做真实区位取舍。', [
        ('定居者眼前有两个空地。一处能把金矿纳入新城，另一处靠魔力节点。你先建在哪边？', 'ABOUT LAND CITY',
         [('建金矿旁，后面要盖的建筑还有不少', 'y'), ('建魔力节点旁，想把这档的法术用起来', 'i')]),
        ('地形简报显示，这一带让现有城市不开心。你试着用已经学会的改地形法术，还是先建别处？', 'ABOUT LAND MAGIC',
         [('在这里改地形，想看城里那项评分会怎样', 'p'), ('去别处发展，先把这笔魔力留下', 'y')]),
        ('地图上有一处资源地刚好在影响范围外。你继续让现城长大覆盖它，还是派定居者另建城？', 'LAND CITY ABOUT',
         [('等现城长大，想把原来这一片经营完整', 'g'), ('开新城，愿意试两处一起发展', 'i')]),
    ]),
    ('研究书先点哪种技能', '比较魔法、虚构帝国技能与视野相关选择。', [
        ('研究书里有一个新地图法术，也有加施法点数的技能。你优先学哪一个？', 'MAGIC ABOUT HERO',
         [('先学新法术，拿到就想在地图上试一次', 'i'), ('先学施法点数，现有的法术想用得更顺', 'b')]),
        ('你选了拓展者，研究书里有促进人口的技能，也能继续发展职业专属研究。你先点哪边？', 'SPEC MAGIC ABOUT',
         [('先让人口长快点，新城接下来正需要人', 'g'), ('先学职业技能，想看看这个职业独有哪几项', 'p')]),
        ('地图上刚见到海岸，研究书里也有基本航海。你先转去学航海，还是完成现有研究？', 'RMG MAGIC HERO DB POSEIDON',
         [('先学航海，想去看看海岸另一侧', 'w'), ('先完成现有研究，那一项等了好几回合', 'q')]),
    ]),
    ('中立城交给谁管', '用原版免费属邦更新的真实选择，并与地图扩展区分。', [
        ('一座已经归附的城市还能并入。你让它继续当属邦，还是收进自己的生产队列？', 'DIP VASSAL CITY',
         [('保留属邦，我想让它自己经营并继续交贡', 'o'), ('并进来，想自己决定接下来盖些什么', 'r')]),
        ('属邦给了一个有期限的委托，地图上也还有未去过的资源地。你先回哪边？', 'DIP VASSAL LAND',
         [('先接委托，这座城的事先办完', 'o'), ('先去新地点，那一段图想亲自看一眼', 'w')]),
        ('碰到一个独立聚居点，边上也看得到适合定居的空地。你先开交谈菜单，还是先看新城落点？', 'ABOUT LAND DIP',
         [('开交谈，先问问聚居点愿不愿意往来', 'o'), ('先看城址，想规划一座自己能从头建的城', 'r')]),
    ]),
    ('英雄到城里要做哪件事', '用奇幻技能点、装备与工坊体验作为真实操作。', [
        ('英雄刚升一级。技能表里有施法点数，也有能增加角色生命的技能。你先点哪项？', 'HERO MAGIC ABOUT',
         [('加施法点数，想让常常点开的法术多点余量', 'b'), ('加生命，想先把眼熟的这位英雄带稳', 'o')]),
        ('两位英雄都能穿上新拿到的魔法饰品。你优先给一直带着的角色，还是给刚招来的那位？', 'HERO ABOUT',
         [('给老队员，想把原来的搭配接着做', 'g'), ('给新人，想看看他用起来有什么区别', 'i')]),
        ('随机图的城里已有物品工坊。你现在按英雄缺的位置做装备，还是把金币留给城建？', 'FORGE HERO CITY DB',
         [('先做装备，想让这位英雄终于凑齐那套', 'b'), ('留给城建，眼下这座城更需要新东西', 'g')]),
    ]),
    ('地图生成前想改哪里', '提供三套独立设置或创作场景，限地图 UI。', [
        ('随机图里可选群岛或连成片的陆地。这一盘你想从一座岛出发，还是在大陆里挑城址？', 'RMG ABOUT STEAM',
         [('选群岛，期待每次找到一段新海岸', 'w'), ('选大陆，想从一开始就慢慢经营几个地点', 'b')]),
        ('随机图能带地底层。你开地底一起探索，还是先只玩地表，把注意力留给城镇？', 'RMG ABOUT DIP',
         [('开地底，想看这一盘上下两层怎么接起来', 'w'), ('只玩地表，想把几座城养得更细', 'g')]),
        ('地图编辑器里的地形已经成形。你先给河谷放资源点，还是先把沿河的植被和景观补好？', 'EDITOR LAND',
         [('先放资源点，想看看未来的城能靠什么发展', 'b'), ('先补景观，我想让河谷看起来像个地方', 'i')]),
    ]),
    ('原版战役哪段留下来', '从桑德伦、雷斯卡、爱德华三个真实的叙事视角回顾。', [
        ('想起精灵宫廷进入拉里克什，你更记得桑德伦一路陪着雷斯卡，还是第一次看到龙人的新家园地形？', 'ELF COURT ABOUT',
         [('记得这两个人，那时开始在意他们会去哪', 'o'), ('记得拉里克什，进图的景色和前一章完全不同', 'w')]),
        ('回想联邦开篇，你更记得爱德华刚从学院出来的身份，还是他开始怀疑命令的那一段？', 'COMMON ABOUT',
         [('记得学院出来时对未来还有许多期待', 's'), ('记得犹豫，他开始自己判断手头的事', 'r')]),
        ('玩过两条线，你更记得桑德伦的日记交代了旧事，还是爱德华在前期听到的那些命令？', 'ELF COMMON ABOUT',
         [('记得她的日记，读到才反应过来以前发生过什么', 's'), ('记得交给爱德华的命令，总想弄懂他为什么迟疑', 'p')]),
    ]),
    ('回想一城慢慢长大的样子', '让领域增长、时间分配和属邦都能单独支撑回顾。', [
        ('城的影响范围第一次罩住想要的资源点，你更记得边界多出一圈，还是金币或魔力终于涨了？', 'CITY LAND',
         [('记得边界，先前留的那块空地终于连上城', 'b'), ('记得资源收入，几回合的等待总算有回报', 'g')]),
        ('回看你最久的存档，有印象的是一城先建起人口设施，还是另一城的研究进度一直跑得快？', 'CITY LAND MAGIC',
         [('记得长大那一座，最早那片地方我一直顾着', 'g'), ('记得研究那一座，常从它开始看新法术', 'p')]),
        ('独立城市归附以后，你更记得第一次定期收到东西，还是接过城市后能自己安排造什么？', 'DIP VASSAL CITY',
         [('记得贡品，谈成以后城和城之间终于有联系', 'o'), ('记得安排生产，终于能按设想布置这一片', 'r')]),
    ]),
    ('再看自己养起来的领袖', '回顾英雄成长、装备与专精而无需特殊地图。', [
        ('玩过自建领袖后，你更认得出他最早配的外观，还是后来反复用的那一项专精？', 'CHOOSE SPEC HERO',
         [('认得外观，换了地图看见他也知道是自己的', 'r'), ('认得专精，靠它才摸出这一档怎么玩', 't')]),
        ('第一次在工坊做出魔法物品时，你更记得自己选的效果，还是终于把它配给了那位英雄？', 'FORGE HERO',
         [('记得效果，菜单里挑过好几种才定下来', 'i'), ('记得配给他，几年后还想得起那个角色', 'o')]),
        ('用大德鲁伊继续了一个长档后，你更记得第一次点开新技能，还是一段时间后技能搭起来的样子？', 'RMG HERO ABOUT',
         [('记得第一个，尝鲜的那几回合最有印象', 'i'), ('记得搭起来之后，这几项一起才顺手', 'b')]),
    ]),
    ('哪张图值得再开一遍', '回看选图、两层景观和自己制图的成品反馈。', [
        ('群岛随机图里，你最先想起开图时一座座岛的轮廓，还是第一次在另一座岛建成城市？', 'RMG CITY LAND',
         [('想起岛的轮廓，地图第一次展开时就很喜欢', 'w'), ('想起新城，从落脚到让它能生长花了些时间', 'g')]),
        ('在带地底的地图玩久了，你更记得第一次切到地下的样子，还是看懂上下两层连在哪里？', 'RMG ABOUT DIP',
         [('记得地下景色，和地表一眼就能分出来', 'i'), ('记得连通处，那时才真正看懂地图', 'p')]),
        ('试过自己的编辑器地图后，你最愿意留住的是河谷的样子，还是资源点摆成的城镇路线？', 'EDITOR LAND',
         [('留河谷，做了好久才画出我想要的景', 'i'), ('留资源点，想看不同城址会怎样发展', 'b')]),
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
            'interpretation_boundary': '按 Steam Windows《奇迹时代3》的本体两条战役、随机地图、英雄、城市和研究体验作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.age-of-wonders-3', '奇迹时代3', ['steam-226840'],
    'Steam Windows 正式本体（V1.8 系列，public 3725425）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('Steam App 226840，Windows public 3725425。“奇迹时代3”是通用中文名，Steam 本体不带官方简体中文界面。',
           '使用精灵宫廷和联邦原版战役、基础职业及免费更新的属邦和随机地图规则；人物和地名采用可查中译。',
           '不使用 Golden Realms、Eternal Lords、龙之王座或四代专有内容。'),
)]
