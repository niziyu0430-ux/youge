"""Dedicated PC questionnaire for the base Inquisitor – Martyr campaign and systems."""

from question_authoring import SIGNALS, pack


PREFIX = 'WIM527430'


def reference(key, title, url, kind, supports, limits):
    return {
        'id': f'{PREFIX}_{key}', 'title': title, 'url': url,
        'kind': kind, 'checked_at': '2026-12-01', 'supports': supports, 'limits': limits,
    }


SOURCES = [
    reference('STEAM', 'NeocoreGames：Steam 简体中文本体商店页',
              'https://store.steampowered.com/app/527430/Warhammer_40000_Inquisitor__Martyr/?l=schinese', 'publisher',
              ['Windows 本体、殉道者号、卡利加里星区、蓝图、乌瑟尔的塔罗牌、注射器'],
              '用于作品与简体中文用词边界。'),
    reference('BUILD', 'SteamDB：Windows 本体公开构建 17065243',
              'https://steamdb.info/app/527430/depots/', 'store_build_history',
              ['Steam App 527430，2025-01-20 的 public build 17065243'], '只用于核对实际公开构建。'),
    reference('PATCH', 'NeocoreGames：PC 本体 v2.9.4d 公告',
              'https://neocoregames.com/en/community/hub/update-for-inquisitor-v294d-nov-29', 'developer',
              ['2024-11-29 已公布的补丁版本', '全语言文本更新'],
              '和再后的公开构建分别记录；公告混列付费职业，相关内容不使用。'),
    reference('CORE', 'NeocoreGames：PC 2.0 免费系统更新',
              'https://devblog.neocoregames.com/en/community/hub/content-update-for-inquisitor-patch-20-june-20?orderby=oldest',
              'developer', ['星图和任务部署双入口、任务战利品结算可跳过、线索与日志纯文本',
                            '拆解、商店批量出售、镜头可调'],
              '用新版官方总览交叉核对仍保留的本体功能。'),
    reference('COMP', 'NeocoreGames：本体系统总览（2025-02-07）',
              'https://neocoregames.com/en/community/warhammer-40k-inquisitor-martyr-compendium', 'developer',
              ['全游戏通用的自动拾取品质筛选、收藏锁与排序', '制作、重洗、插槽、古科技碎片及 Psalm-Code',
               '开放世界和情报任务、塔罗牌、虚空远征、通用词缀查看器'],
              '只使用适用于本体的系统；收藏排序和筛选按官方全游戏更新。'),
    reference('PICKUP', 'NeocoreGames：游戏中的手动拾取与自动拾取开关',
              'https://neocoregames.com/en/community/hub/inquisitor-martyr-patch-v073-feb-16?orderby=best', 'developer',
              ['游戏选项可开关自动拾取，装备仍可用鼠标点取'], '品质筛选按现行系统总览核对。'),
    reference('OFFLINE', 'NeocoreGames：PC 离线模式 FAQ',
              'https://neocoregames.com/en/community/hub/inquisitor-martyr-offline-mode-faq', 'developer',
              ['PC 启动时选模式，离线模式免费', '离线本体可单人通关，两套角色进度分开'],
              '范围只问本体单人及启动选择；赛季、多人和排行榜仅作版本区分。'),
    reference('OFFUPDATE', 'NeocoreGames：PC 离线更新上线公告',
              'https://neocoregames.com/en/community/hub/warhammer-skulls-amp-offline-mode-is-here', 'developer',
              ['2024-05-23 免费上线', '在线旧进度可继续，离线另外开档'],
              '付费版、追加章节与职业不纳入。'),
    reference('CRUSPATCH', 'NeocoreGames：PC 离线虚空远征解锁修正',
              'https://store.steampowered.com/news/posts/?appids=527430&enddate=1731599697&feed=steam_community_announcements',
              'developer', ['官方明确记录离线虚空远征的任务解锁'], '只确认功能在离线模式的范围。'),
    reference('VAULT', 'Gamepressure 的实玩截图：古科技密库与塔罗牌',
              'https://www.gamepressure.com/warhammer-40000-inquisitor-martyr/the-archeotech-vault/zdb18b',
              'firsthand_gameplay', ['本体主线古科技密库、取得塔罗牌、回舰桥找科技神甫'],
              '取剧情顺序；实际塔罗菜单规则依据新版 NeocoreGames 系统总览。'),
    reference('STORY', '玩家本体实录：殉道者号、舰桥与调查剧情',
              'https://www.youtube.com/watch?v=Cm8Pq7DqRy0', 'firsthand_gameplay',
              ['序章殉道者号、索恩与舰桥', '范·温特家族的本体调查'],
              '只用本体调查段；题目省去任务打法。'),
    reference('GEAR', '玩家实测：装备和注射器组件菜单',
              'https://smattymattyca.wordpress.com/2021/01/30/warhammer-40k-inquisitor-martyr-a-guide-to-items/',
              'firsthand_gameplay', ['装备槽影响游戏技能', '注射器的红色恢复、绿色辅助与可选插槽',
                                     '装备和镶嵌碎片'],
              '只用游戏模拟菜单，避免配方数值。'),
    reference('UI', '玩家实录：普通角色的 PC 菜单、成长和装备',
              'https://www.youtube.com/watch?v=oqaxtlgah_E', 'firsthand_gameplay',
              ['PC 本体各主要角色的面板、背包与成长菜单'], '使用本体界面；其他职业或赛季不纳入。'),
]


SLOTS = [
    ('任务里的拾取设置', '区分亲自挑装备、收集分解料与把注意力留给任务。', [
        ('任务里掉了不少低品质装备，背包快满了。下一场你想怎么调自动拾取？',
         'COMP PICKUP', [('提高品质门槛，地上只捡自己要的', 'y'), ('维持原样，多带点回舰桥拆材料', 'g')]),
        ('审判官还缺几个部位的装备，掉落看不完。你会开自动拾取，还是自己点着捡？',
         'COMP PICKUP UI', [('开自动拾取，先把能试穿的带回去', 'g'), ('自己点着捡，只看想换的那几个部位', 'b')]),
        ('你在刷装备蓝图。任务结算的战利品页面可以跳过，你怎么设？',
         'CORE STEAM', [('留着页面，每次先看有没有新蓝图', 'c'), ('跳过页面，回舰桥再一起看背包', 'q')]),
    ]),
    ('舰桥背包装备', '区分保留试配空间、兑换资源和整理收藏。', [
        ('回舰桥清背包，翻到一件暂时用不上的遗物，词缀又挺少见。你想怎么处理？',
         'COMP CORE', [('加收藏锁，留到换配装时再看', 'c'), ('拿去拆掉，让现在这套先用上材料', 'g')]),
        ('有几件喜欢的装备已经点了小星。你想把这些收藏排在背包前面还是后面？',
         'COMP', [('排到前面，一打开就能比较那几件', 'b'), ('排到后面，前面留给这趟新捡的', 'y')]),
        ('舰桥上有一批确定用不上的旧装备。现在能卖给商人，也能拆给工坊。你会往哪走？',
         'CORE COMP', [('去商人那里换信用点，留着买需要的东西', 'y'), ('去拆成制作材料，下一件自己做', 'b')]),
    ]),
    ('工坊的词缀', '区分保存已有配置、重洗局部和另走一套。', [
        ('一件遗物有个你常用的主词缀，另外几条不合适。工坊的单条和整件重洗都开了，你怎么选？',
         'COMP', [('只改那条最不合适的，留住主词缀', 'b'), ('把整件重洗，看看能不能配出另一套', 'i')]),
        ('你已经洗到想要的词缀类型，只是数值偏低。手头材料够洗一次，你会怎么用？',
         'COMP', [('重洗这一条的数值，专心把它调好', 'f'), ('保留这件，材料留给下一件装备', 'g')]),
        ('科技神甫的制作界面里，学过的蓝图能用，常穿的旧装备也能改。今晚只做一件，你挑哪边？',
         'COMP CORE STEAM', [('用蓝图做一件，看看能配出什么词缀', 'i'), ('改旧装备，保留现在的配装思路', 'b')]),
    ]),
    ('孔位和代码', '区分先用现成碎片、组织组合以及预留改装资源。', [
        ('护甲有空槽，圣咏代码（Psalm-Code）还差一枚才能成套。你准备怎么填？',
         'COMP GEAR', [('先装已有的碎片，现在就用上它的效果', 'g'), ('先留孔，等代码凑齐后一起配', 'y')]),
        ('工坊能给常用护甲加槽。你也捡到一件孔已经排够的护甲，会先选哪件？',
         'COMP GEAR', [('给旧护甲加槽，留住已经习惯的配装', 'b'), ('试穿新护甲，直接拿现成的孔试组合', 'i')]),
        ('虚空远征的奖励室里，你只剩一把钥匙，情报已经标明两个箱子的内容。选蓝图还是古科技碎片？',
         'COMP CRUSPATCH', [('开蓝图箱，给工坊添能做的装备', 'c'), ('开碎片箱，先把手上几个空槽用起来', 'b')]),
    ]),
    ('舰桥上的注射器配置', '区分熟悉的恢复方式、按键反馈与整套装备的取舍。', [
        ('舰桥上能改注射器了。红槽里能选立刻回血，也能选慢慢回。你准备给下一趟装哪种？',
         'GEAR STEAM', [('装立刻回血，想用的时候有个明确反馈', 'f'), ('装慢慢回，留一段持续恢复时间', 'g')]),
        ('新捡的注射器有个三色槽。已经有一个回血组件了，空着的三色槽你准备放什么？',
         'GEAR STEAM', [('再放恢复组件，保留用起来熟悉的感觉', 'h'), ('放能改冷却的组件，试试新的使用间隔', 'i')]),
        ('手上两支注射器都能用，一支按惯了，另一支的绿色槽能调出更适合你的冷却。你想带哪支？',
         'GEAR STEAM', [('带旧的，继续用熟悉的恢复方式', 'h'), ('带新的，回舰桥先把绿色槽配好', 'b')]),
    ]),
    ('卡利加里星图', '区分读调查线、走星图和接额外情报任务。', [
        ('回到舰桥，日志有殉道者号的新线索，主线任务也能点进去了。你会先打开哪个？',
         'CORE STORY STEAM', [('先读日志，把新线索放回之前的调查里', 's'), ('先出发，接着看下一处地点有什么', 'w')]),
        ('舰桥上，调查给出的下一处地点既能从星图找，也能在任务部署列表直接打开。你走哪边？',
         'CORE COMP', [('开星图，顺便看地点在哪个星系', 'w'), ('从部署列表选任务，直接接着做', 'q')]),
        ('刚捡到一份情报，用了会在星图开新任务。原来选好的普通任务也还开着，你先去哪？',
         'COMP CORE', [('用情报，先去看看这个新任务是什么样', 'w'), ('先把选好的普通任务做完，情报留着', 'q')]),
    ]),
    ('乌瑟尔的塔罗牌', '区分追求下场收益、尝试带条件任务和保留信用点。', [
        ('下一场普通星图任务能放塔罗。能选多拿经验的牌，也能选提高信用点的牌。你先放哪张？',
         'COMP STEAM', [('放经验牌，先把角色练到下一档', 'g'), ('放信用点牌，留钱给舰桥的工坊', 'y')]),
        ('任务预览里，你加的塔罗把难度抬了，回报也更高。还没出发，可以撤牌。你打算怎么选？',
         'COMP STEAM', [('保留那张，试试这次安排能不能撑住', 't'), ('先撤牌，按原难度把任务做完', 'q')]),
        ('常带的一张塔罗已经攒够升级需要的牌，工坊也有能做的旧蓝图。信用点先花在哪边？',
         'COMP STEAM', [('升塔罗，下回用这张牌能多拿回报', 'g'), ('先做一件蓝图装备，完善现在这套', 'b')]),
    ]),
    ('虚空远征地图', '区分继续探索分支、控制全图负担与从碎片开启新图。', [
        ('虚空远征的终点任务已经亮了，另一条路还有附加任务。完成更多会提高掉落，也会增加难度。你往哪走？',
         'COMP CRUSPATCH', [('先走分支，看看还能攒多少结算奖励', 'c'), ('去终点，按现在的难度完成这一轮', 'q')]),
        ('虚空远征里，你能先去找一处情报终端，也能继续开通往终点的下一关。你怎么排？',
         'COMP CRUSPATCH', [('先找终端，看看最后哪个箱子装着需要的东西', 'p'), ('先开地图上的下一关，把去终点的路接上', 'q')]),
        ('舰桥上，虚空碎片够开一张玩熟的图，也能换成别的颜色去试新图。你会选哪种？',
         'COMP CRUSPATCH', [('用现成碎片，再走一次熟图', 'h'), ('换一种颜色，看看新图的分支', 'w')]),
    ]),
    ('本体调查里记住的事', '区分角色牵挂、故事串联与亲手验证线索。', [
        ('玩过殉道者号开头和回到自己舰桥那一段。想再看一次，你先挑哪里？',
         'STORY STEAM', [('回殉道者号，沿第一次登舰的路再看看', 'w'), ('回舰桥，重听救出索恩后那段对话', 'r')]),
        ('古科技密库一段，拿到过塔罗牌，也回舰桥找过科技神甫。回想起来，哪一幕留得更久？',
         'VAULT COMP', [('从密库找到乌瑟尔的塔罗牌', 'p'), ('拿着塔罗回舰桥，听科技神甫怎么说', 's')]),
        ('你跟过拉格纳船长的家族调查。重开时更想听她的对话，还是重看调查日志？',
         'STORY CORE', [('听她自己怎么讲家族的事', 'r'), ('翻调查记录，把在星区去过的地方串起来', 's')]),
    ]),
    ('回顾界面用法', '区分停下来读背景、按具体反馈调整及随手进入下一段。', [
        ('卡利加里调查的线索能显示原件，也能切成纯文本。回到一条看过的线索时，你更喜欢哪种？',
         'CORE STORY', [('看线索原来的样子，想起那一幕的气氛', 'a'), ('切纯文本，把遗漏的一句读清楚', 'p')]),
        ('你调过这作的镜头偏移，也用过默认角度。重返殉道者号时，更喜欢哪个视角？',
         'CORE STORY', [('用自己调过的角度，找回熟悉的手感', 'i'), ('回默认角度，再看看舰内空间原本怎么呈现', 'a')]),
        ('回舰桥整理配装，你用过词缀查看器里按名称和按装备部位筛选的功能。想下一件装备时先查什么？',
         'COMP UI', [('按词缀名，确认想要的效果能出在哪', 'p'), ('从缺的部位查起，找手上的搭配还少什么', 'b')]),
    ]),
    ('熟悉配装之后', '区分记住制作结果、装备反馈和积累过程。', [
        ('你有过一次凑齐圣咏代码组合，也有过捡到带好词缀的遗物。哪种收获让你更想再玩一趟？',
         'COMP GEAR', [('亲手把那几枚代码装成组合', 'b'), ('任务回来发现背包多了一件满意的遗物', 'c')]),
        ('你试过靠蓝图做装备，也留着一件逐步加孔的旧护甲。回看最早那套装，你更想看看什么？',
         'COMP CORE', [('翻第一张真正用来做装备的蓝图', 'c'), ('翻那件护甲，看它从空孔到填满的变化', 'g')]),
        ('你曾换注射器组件，也试过在任务里按新的冷却节奏使用。哪一步对你更有意思？',
         'GEAR STEAM', [('在舰桥比较插槽，自己把一套配出来', 'b'), ('进任务试一次，感受冷却变化有没有合手', 'f')]),
    ]),
    ('启动后用哪个存档', '区分继续已有调查和独立新开一趟。', [
        ('回想第一次看到 PC 启动选项时，在线角色已有进度，离线要另建。哪边更吸引你？',
         'OFFLINE OFFUPDATE STORY', [('选在线，用原来的角色接着查', 's'), ('选离线，新建一个角色从登舰开始', 'i')]),
        ('你已经有离线档，也留着先前的在线角色。想起自己的单人时间，更舍不得哪个档？',
         'OFFLINE OFFUPDATE', [('进离线角色，接着养这套单人装备', 'g'), ('进在线旧角色，沿原来的进度继续', 'h')]),
        ('离线档已经玩到舰桥。回想当时另开角色，你更享受过程中哪一段？',
         'OFFLINE STORY UI', [('用不同的本体职业，重新走殉道者号开头', 'i'), ('回到舰桥，从空背包一点一点把常用装备凑齐', 'g')]),
    ]),
]


def authored_slot(number, scene, design_purpose, rows):
    variants = []
    for index, (key, (prompt, references, choices)) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows, strict=True)):
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': key,
            'text': prompt,
            'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{reference_key}' for reference_key in references.split()],
            'modes': [],
            'options': [
                {'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                for letter, (label, signal) in zip('ABCD', ordered)
            ],
            'design_purpose': design_purpose,
            'interpretation_boundary': '按自己玩到的本体任务、已开放的菜单和游戏存档作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.warhammer-inquisitor-martyr-pc', '战锤40K：审判官－殉道者', ['steam-527430'],
    'Windows 本体 · 单人及离线',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=(
        'Steam App 527430，Windows 公开 build 17065243（2025-01-20）。已核对官方 v2.9.4d 公告及更新后的总览。',
        '含免费加入的本体离线模式、虚空远征和菜单改进；不依赖《预言》、付费职业、追加调查或赛季机制。',
        '在线单人和离线的角色进度分开。只按已体验的章节、星图区和已解锁的菜单作答。',
    ),
)]
