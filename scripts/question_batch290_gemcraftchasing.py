"""Questionnaire for standalone Windows Steam GemCraft – Chasing Shadows."""

from question_authoring import SIGNALS, pack


PREFIX = 'GCS296490'


def reference(key, title, url, kind, supports, limits):
    return {
        'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
        'checked_at': '2026-12-01', 'supports': supports, 'limits': limits,
    }


SOURCES = [
    reference('STEAM', 'Game in a Bottle 简中 Steam 商店页',
              'https://store.steampowered.com/app/296490/GemCraft_Chasing_Shadows/?l=schinese', 'developer',
              ['独立商品、Windows、2015 年发行、合成和挑战、114 篇简体中文评测的浏览快照'], '使用独立英文客户端。'),
    reference('BUILD', 'SteamDB 正式 Windows 构建', 'https://steamdb.info/app/296490/depots/',
              'store_build_history', ['public 734216，2015-08-14'], '只核实公开客户端构建。'),
    reference('PATCH', 'Game in a Bottle 的官方更新', 'https://steamcommunity.com/app/296490/announcements/',
              'developer', ['1.0.6、灵魂熔炉、结算图、暗影核心换技能点、增幅器'], '排除续作和合集发布消息。'),
    reference('IRON', 'Game in a Bottle 的 Steam 版特性公告',
              'https://store.steampowered.com/news/posts/?appgroupname=GemCraft+-+Chasing+Shadows&appids=296490&enddate=1431976883&feed=steam_community_announcements',
              'developer', ['钢铁巫师没有耐久和护符，通一个关卡给五点，Steam 难度特性和耐久模式'],
              '开发者区分网页版与 Steam 版；不套用《冰霜之怒》。'),
    reference('START', '晚期公开版本的 F1、F2、F3 与护符页实录',
              'https://www.youtube.com/watch?v=Oy4gLOiRDGM', 'firsthand_gameplay',
              ['1:36 F1、34:56 F2、43:46 成就图、46:16 F3、57:41 护符页和剧本表面'],
              '采用 Windows Steam 正常档的可见界面。'),
    reference('MERGE', 'Steam PC 玩家测试不同宝石的合成',
              'https://steamcommunity.com/app/296490/discussions/0/3397295779079048886/', 'firsthand_gameplay',
              ['同级升阶、单色双色、不同阶混合属性不同、红橙两色实测'], '只用游戏内魔法宝石。'),
    reference('BATCH', 'Steam PC 玩家与版主复核批量合成',
              'https://steamcommunity.com/app/296490/discussions/0/451848855023804076/', 'firsthand_gameplay',
              ['同阶宝石批量合成、常规逐颗合成'], '只用同级合并能力，不写复杂键序。'),
    reference('SKILL', 'PC 实玩技能、地图和宝石说明',
              'https://steamcommunity.com/sharedfiles/filedetails/?id=434886270', 'firsthand_gameplay',
              ['技能点留作初始法力，Fusion 和 True Colors，D4 法术，J4 增幅器，X5 主线，Y6 后续'],
              '仅用本版明示的进度及法力描述。'),
    reference('SLOOK', 'PC 实玩 M1 法典与真彩技能', 'https://www.youtube.com/watch?v=hXt3E9Aq_Ho',
              'firsthand_gameplay', ['29:48 M1 真彩法典，灵魂熔炉前探索，可多收开放技能'], '选择题以关卡已可进入为前提。'),
    reference('COLORS', 'Steam 版实测宝石颜色与法典室',
              'https://steamcommunity.com/app/296490/discussions/0/613957600539856261/', 'firsthand_gameplay',
              ['E4 解锁绿色、B5 橙色、K6 蓝色、普通关可用已解锁色、幻象关颜色固定'],
              '法典要求以各关显示为准。'),
    reference('ICONS', 'Steam PC 实玩地图石标',
              'https://steamcommunity.com/app/296490/discussions/0/617335934149163565/', 'firsthand_gameplay',
              ['版图石标、法典室图标、隐藏字段和罗盘相关'], '仅三点、法典室和隐藏关图例。'),
    reference('MAP', 'PC 玩家完整地图和解锁图层',
              'https://steamcommunity.com/sharedfiles/filedetails/?id=1976769008', 'firsthand_gameplay',
              ['六边形区域、各关自然连通、高难得隐藏关、罗盘秘密图'], '不依赖指南评论已纠正的 R2 路径。'),
    reference('VISION', 'PC 各幻象关实玩与解锁记录',
              'https://steamcommunity.com/sharedfiles/filedetails/?id=757641480', 'firsthand_gameplay',
              ['G3 普通难度通后有 V14，预制宝石；J4 通后 V18 只给一种颜色；K3 通后有 V1'],
              '仅使用本体实录的关卡关系。'),
    reference('TAL', 'PC 护符界面实际掉落与孔位记录',
              'https://steamcommunity.com/app/296490/discussions/0/350532795327505604/', 'firsthand_gameplay',
              ['角、边和内侧碎片、装卸和卖出得到暗影核心、稀有度与词条'], '本作没有续作的符文拼图。'),
    reference('TALSCREEN', 'PC 玩家护符截图和属性实测',
              'https://steamcommunity.com/app/296490/discussions/0/1333474229071601074/', 'firsthand_gameplay',
              ['护符孔位形状与各形状的词条区分'], '以截图及本作实有栏位为准。'),
    reference('TRAITS', 'Steam PC 版主的公开机制实测汇总',
              'https://steamcommunity.com/app/296490/discussions/0/490125103628865011/', 'firsthand_gameplay',
              ['Steam 难度与特性不花暗影核心、可升降强度、暗影核心升级护符、钢铁巫师'],
              '只用 Steam 版和已解锁的面板功能。'),
    reference('XP', 'PC 实录 2015 年版地图、结算与关卡文字', 'https://www.youtube.com/watch?v=BOTK_0FjRME',
              'firsthand_gameplay', ['技能点、护符、结算、通关文本、暂停与快进'], '核实各菜单有实际可见入口。'),
    reference('RECORD', 'PC 玩家在不同已通关地图提高记录的实测',
              'https://steamcommunity.com/app/296490/discussions/0/385428458170451675/', 'firsthand_gameplay',
              ['同一关重打较高难度，按成绩获得额外巫师经验'], '不假定每次重复都整笔再加。'),
    reference('ACH', 'Game in a Bottle 发布的 Steam 成就条件',
              'https://steamcommunity.com/stats/296490/achievements', 'developer',
              ['D5 第 12 波前开法典室、J3 不超四阶、G4 只用减速宝石、护符孔位都有至少五级碎片'],
              '仅引用至少有一个实玩证据可核的原版成就。'),
    reference('RESET', 'PC 实玩满 180 个成就后的成就重置', 'https://www.youtube.com/watch?v=9FiUiZELs6I',
              'firsthand_gameplay', ['游戏内成就页到达 180 项，可选择重置成就进度换固定技能点'],
              '重置影响游戏内进度，题面不假定 Steam 成就会被抹去。'),
    reference('MANA', 'Steam PC 实玩记录的法力锁定特性',
              'https://steamcommunity.com/profiles/76561198053149348/achievements/296490', 'firsthand_gameplay',
              ['法力锁定可设等级，面板中 Q1 有对应条件'], '使用游戏内到账规则。'),
    reference('COMPASS', 'Steam PC 玩家实测神秘罗盘与隐藏关',
              'https://steamcommunity.com/app/296490/discussions/0/405691147600021579/', 'firsthand_gameplay',
              ['神秘罗盘开不同的关、幻象和高难通关另有解锁、稀有护符碎片'], '只谈探索选择，不透露谜底。'),
    reference('CN', '中文玩家 Steam 评测和汉化实录',
              'https://www.bilibili.com/video/BV1as411b7zg/', 'firsthand_gameplay',
              ['《宝石争霸2暗影追击》中文别称、原版核心界面术语'], '中文是玩家译名和交流用语。'),
]


SLOTS = [
    ('合成台上怎么放', '通过合成与显示面板识别宝石构筑、试验和流程取向。', [
        ('格子里有同阶的红宝石和橙宝石。你会合成双色石，还是先分开，继续做各自的单色石？', 'MERGE START',
         [('先合双色，想看同一颗能不能兼顾两种属性', 'i'), ('先留单色，想把手里的两种效果各自做强', 'b')]),
        ('合成栏摆满了同阶宝石。你会直接批量合成，还是手工挑几对，保留自己想要的颜色？', 'MERGE BATCH',
         [('批量合成，想先把这堆零散的宝石升起来', 'y'), ('先挑几对，想让升完的颜色合自己的搭配', 'b')]),
        ('大颗的黄色石和一颗小红石已经在手里。你会先看不同阶合成的效果，还是用两颗低阶另做一块？', 'MERGE BATCH',
         [('试不同阶，想看看大颗黄石加一点红会变多少', 'f'), ('从同阶两色开始，想一路留住它们的配比', 'b')]),
    ]),
    ('下一点给巫师什么', '在剩余技能点、法术前置和地图法典之间取舍。', [
        ('刚升了巫师等级。你会把新点数加给融合技能，还是先留着，当下一局的起始法力？', 'SKILL IRON START',
         [('加融合，想把之后的宝石合成做起来', 'b'), ('先留几点，想让下一局手里多一点法力', 'y')]),
        ('M1 的真彩法典还没开。你会折回去完成法典条件，还是用已经学会的技能继续开图？', 'SLOOK MAP SKILL',
         [('回 M1，想把新技能拿到手再往前', 'q'), ('接着开地图，等发现更多岔路再回来', 'w')]),
        ('普通档的技能点可以换配法。下一局你更想试不同颜色的技能，还是留点数改开局法力？', 'SKILL MERGE TRAITS',
         [('换颜色技能，想验证另一种宝石好不好用', 'i'), ('调起始法力，想让手头这一套开局更顺', 'y')]),
    ]),
    ('护符上只动一处', '在护符一格、一件和一种用途之间做真实选择。', [
        ('再进一关前，护符只想改一处。你先给空边槽装新碎片，还是升级常用的那块？', 'TAL TALSCREEN TRAITS',
         [('先给空边槽装一块，想把护符慢慢填满', 'c'), ('把常用的升一级，想先放大那块的增益', 'g')]),
        ('两块同形碎片只能选一块上护符。一个加经验，另一个给更多起始法力，你会换上哪个？', 'TAL TALSCREEN',
         [('换加经验的，想快点长出新的技能点', 'g'), ('换加法力的，想把开局组合调顺', 'b')]),
        ('库存里还有几块低稀有碎片。你会卖掉换暗影核心，还是留一块补尚未填满的形状？', 'TAL TALSCREEN TRAITS',
         [('卖几块，用核心继续养已经装的碎片', 'y'), ('先留着，凑齐不同孔位再慢慢换好货', 'c')]),
    ]),
    ('地图分岔口', '使用本版已核对的字段选择反映探索和技术目标。', [
        ('地图上 E4 的绿宝石法典还没开，旁边也亮起了新关。你这局先进哪边？', 'COLORS ICONS MAP',
         [('先回 E4 解法典，想让普通关也能用绿石', 'b'), ('先点新关，想把这片六边形再翻开一块', 'w')]),
        ('G3 已通关，V14 的预制宝石幻象打开了。你先做这道题，还是接着清普通关？', 'VISION MAP',
         [('先进 V14，想用规定的东西解一次题', 'p'), ('接着清普通关，想看地图往哪儿连', 'w')]),
        ('神秘罗盘还缺线索，另一块关卡可用进阶难度打开隐藏图。你今晚追哪条？', 'COMPASS MAP ICONS',
         [('追罗盘，想知道这些符号拼起来是什么意思', 'p'), ('去打进阶难度，想亲手打开那一块隐藏图', 't')]),
    ]),
    ('把规则改难一点', '比较难度档、关卡特性和幻象预设带来的决策。', [
        ('重打熟悉关卡时，进阶难度和特性都解锁了。你先升难度，还是留在普通档加一条特性？', 'TRAITS RECORD PATCH',
         [('升难度，想试试同一关的新强度', 't'), ('先开一条特性，想看单独改规则会怎样', 'f')]),
        ('J4 之后开了只给一种颜色的 V18。你先试这道幻象，还是回普通关玩刚做出来的双色石？', 'VISION COLORS MAP MERGE',
         [('进 V18，想看看少一种选择会怎样解题', 'p'), ('回普通关，留给自己设计颜色的空间', 'i')]),
        ('你刚解锁法力锁定特性。重开熟图时会打开看它怎样改法力，还是保留熟悉规则先更新纪录？', 'TRAITS RECORD MANA',
         [('打开它，想弄清法力到账节奏变了多少', 'f'), ('维持熟规则，先看看自己的成绩能走多远', 'k')]),
    ]),
    ('冲分或继续往前', '从真实关卡经历区分刷纪录、找新地图与现场反应。', [
        ('熟图的旧成绩不高，旁边有一关刚亮。你今晚打旧图刷经验，还是先给新关拿首通？', 'RECORD MAP START',
         [('刷旧图，想直接看看能破原来的纪录多少', 'k'), ('去新关，想知道这颗新图标通向哪里', 'w')]),
        ('首轮结束出现耐久选项，你还想玩一会儿。继续往更后面的波数走，还是先回地图清下一关？', 'IRON XP RECORD',
         [('留在耐久，想看看这一局能撑到第几波', 't'), ('先回地图，想继续把下一格路开出来', 'q')]),
        ('普通档凑到 180 个成就，可以重置换永久技能点。你会现在重置，还是留着完成记录？', 'RESET ACH XP',
         [('重置，想带着永久点数重新挑战没碰过的配置', 'g'), ('暂时保留，这一页是目前想留下的进度', 'c')]),
    ]),
    ('一项不寻常的成就', '基于正式成就的可执行规则比较临时目标。', [
        ('今天只回去补一个条件。你会试 D5 第 12 波前开法典，还是试 J3 全程不超过四阶宝石？', 'ACH SKILL MAP',
         [('挑 D5，喜欢在限定时间里把一件事办完', 'q'), ('挑 J3，想用不常用的低阶石解出一局', 'p')]),
        ('G4 的成就只允许用减速石。这次你会照条件打一遍，还是在同一关继续试自由配色？', 'ACH COLORS MERGE',
         [('照成就条件打，想把那条记录点亮', 'c'), ('保留自由配色，想把自己的混色组合再改一版', 'b')]),
        ('护符已经接近全孔五级，手里只够一次大开销。你会继续凑这项成就，还是用暗影核心换技能点？', 'ACH PATCH TAL',
         [('继续补护符，想一次看到整页条件达成', 'c'), ('换技能点，想腾出更多能用来加点的余量', 'g')]),
    ]),
    ('用限额换什么', '通过可用的钢铁档、增幅设备与法力用途做第三类行动取舍。', [
        ('已解锁钢铁巫师。你现在另开一档，每关只拿五点，还是先把普通档的护符再补几格？', 'IRON TRAITS TAL',
         [('开钢铁档，想试试有限点数能走到哪里', 't'), ('继续普通档，想把已经收集的护符拼完整', 'c')]),
        ('J4 解锁增幅器后，法力只够先做一次改动。你先按原来的方式升宝石，还是试一下增幅器？', 'SKILL TRAITS PATCH',
         [('先升熟悉的宝石，看现成组合还能做到什么', 'g'), ('先试增幅器，想直接比较数字怎么变化', 'f')]),
        ('法术已经能加在宝石上，你会先暂停查看改前改后，还是保持正常速度看看这一局？', 'SKILL XP START',
         [('先暂停，对着卡片看改动到底在哪儿', 'f'), ('继续播放，我想看这颗石头用起来是什么感觉', 'i')]),
    ]),
    ('刚入坑的时候', '从具体起始关和页面回忆玩家最先关注的东西。', [
        ('回想刚打完 F1，你先有印象的是合出第一颗升阶石，还是 F2 接着亮起？', 'START MAP MERGE',
         [('想起那颗第一次升阶的宝石，之后老想再换颜色合', 'b'), ('想起新关亮起，最早是靠那张地图玩进去的', 'w')]),
        ('开出绿石或蓝石之后，你最有印象的是法典打开，还是新颜色能带进旧图？', 'COLORS SKILL MAP',
         [('记得法典室，总算把挂了很久的条件做完了', 'q'), ('记得颜色能带回旧图，手里的配法一下多了', 'i')]),
        ('回忆开局那几个小关，最想给新人看成就页，还是游戏里第一次能停下来慢慢试合成？', 'START XP BATCH',
         [('先给他看成就页，那些限制让我还想重打一遍', 'c'), ('先让他暂停做宝石，自己看两种合成差多远', 'p')]),
    ]),
    ('留在地图上的秘密', '用开放路径、可视故事和天赋追踪回顾游玩。', [
        ('回想 X5 的主线收尾，更记得剧情交代完的时候，还是后来继续去看 Y6？', 'SKILL MAP XP',
         [('记得 X5，想起这么多关图最后在讲哪件事', 's'), ('记得 Y6，地图以为到底了，后来还有地方去', 'w')]),
        ('新版图打开后，你印象更深的是石标终于连成一片，还是过关后那一段短文字？', 'START MAP XP ICONS',
         [('先想到地图，记得自己是从哪块一路点过来的', 'w'), ('先想到文字，觉得巫师一路上也在拼出故事', 's')]),
        ('罗盘解开后，有新关也有护符碎片。你最想回忆新图第一次亮起，还是那次收到了少见的碎片？', 'COMPASS MAP TAL',
         [('记得图亮起，原来那些小符号真有用', 'p'), ('记得碎片，等了很久才有少见的部位能换', 'c')]),
    ]),
    ('结算留一张图', '回看关卡经验、耐久波次或护符收藏。', [
        ('如果只留一张结算图，你会选耐久走得最远的一局，还是从旧图刷出最多额外经验的一局？', 'XP RECORD IRON',
         [('留耐久那局，看到波数就想起当时怎么一点点打上去', 't'), ('留破经验纪录的那局，那次巫师连着涨了好几级', 'k')]),
        ('护符终于填出一大圈，你更想回看第一块高稀有碎片掉落，还是为常带的碎片升级的那几次？', 'TAL TALSCREEN TRAITS',
         [('记得刚拿到高稀有碎片，那一格好久没换过', 'c'), ('记得升级过程，想看那几个数字一起长大', 'g')]),
        ('回想幻象关 V1，你更记得解出来那一刻，还是后来才认出它是从 K3 这条路打开的？', 'VISION MAP',
         [('记得解出来，当时想了几种办法才过', 'p'), ('记得从 K3 打开它，后来才开始留心地图上的支路', 'w')]),
    ]),
    ('普通档和限额档', '回顾钢铁巫师的专属限制，并准备不依赖钢铁档的替题。', [
        ('用钢铁巫师重走旧图后，你最记得首次过关拿到五点，还是少了护符之后重新配石的过程？', 'IRON SKILL TRAITS',
         [('记得五点，后来用了好几关才把想要的技能点出来', 'g'), ('记得重新配石，熟悉的颜色又试了一种合成方式', 'b')]),
        ('回想普通档一口气开不少游戏特性的那次，你更在意结算分涨了，还是终于弄清某条规则的影响？', 'TRAITS RECORD XP',
         [('更在意结算，终于过了心里定的那条分数线', 'k'), ('更在意那条规则，知道它到底为什么会改变一局', 'f')]),
        ('如果回到旧档，你会先把还没做完的成就补齐，还是挑一张普通关再试一组以前没用过的颜色？', 'ACH COLORS MERGE',
         [('补成就，我还记得有哪些图上的限制没试过', 'c'), ('换颜色，想看看同一张图还能怎么玩', 'i')]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (key, (prompt, references, choices)) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows, strict=True)):
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': key, 'text': prompt, 'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{source_key}' for source_key in references.split()],
            'modes': [],
            'options': [
                {'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                for letter, (label, signal) in zip('ABCD', ordered)
            ],
            'design_purpose': purpose,
            'interpretation_boundary': '按 Windows Steam 1.0.6 的实际关卡、已解锁内容和档位作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.gemcraft-chasing-shadows', '宝石争霸：暗影追击', ['steam-296490'],
    'Windows Steam 原版 1.0.6（public 734216）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=(
        'Windows App 296490，Steam 正式 1.0.6 build 734216（2015-08-14）。',
        '商店使用英文 GemCraft - Chasing Shadows，核查时有 114 篇简中评测；中文社区使用《宝石争霸2：暗影追击》。',
        '以 Steam 独立版本的魔法宝石、地图、护符、挑战和结算为准，包括已解锁可替换的钢铁巫师体验。',
    ),
)]
