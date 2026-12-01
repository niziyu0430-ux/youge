from question_authoring import SIGNALS, pack


PREFIX = 'MENACE2432860'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('STEAM', 'Hooded Horse 简中商品', 'https://store.steampowered.com/app/2432860/MENACE/?l=schinese', 'developer', '正式商品名威赫战线 MENACE，Windows 单人、已开放抢先体验。', '只用当前已上线的原生内容。'),
    reference('BUILD', 'Steam Windows 公开构建 26432779', 'https://steamdb.info/app/2432860/depots/', 'store_build_history', '2026-11-04 正式抢先体验 public 构建。', '区别演示版、测试分支和后续路线图。'),
    reference('V718', 'Overhype 最新 Squad Leader Update #2', 'https://steamcommunity.com/app/2432860/allnews/#:~:text=Squad%20Leader%20Update%20%232', 'developer', 'Extended Campaign、最低缴获比例、Kubra Oztok 与 Clay Fleetwood、台词停留时长。', '只用实装的 v0.7.18+22828 正式内容。'),
    reference('V715', 'Overhype 任务重做正式更新', 'https://steamdb.info/patchnotes/25650417/', 'developer', 'v0.7.15 正式任务自由顺序、昼夜界面、自定义设置。', '游戏内选择界面，不引用打法。'),
    reference('POINTS', 'Overhype Dev Diary 51 任务选择规则', 'https://steamcommunity.com/app/2432860/allnews/#:~:text=Dev%20Diary%20%2351', 'developer', '难度与对手强度分开；任务给胜利点，完成速度影响行动奖励；可预览光照。', '只使用已在 v0.7.15 上线的文字与数字。'),
    reference('BRIDGE', 'Overhype 舰桥与星图演示', 'https://www.youtube.com/watch?v=SK23pllgbmw', 'developer', 'Impetus 舰桥、星图、OCI、黑市和招募。', '舰桥演示使用仍实装的入口，规则以当前版为准。'),
    reference('INTRO', '开发者官方基础指南', 'https://wiki.hoodedhorse.com/MENACE/Beginner%27s_Guide', 'developer', '星图有生物群系、信任、权限、行动目标；权限用于角色聘用与事件。', '不使用更新前的晋升附加成本或任务顺序。'),
    reference('STAR', '发行商维基 Wayback 星系', 'https://wiki.hoodedhorse.com/MENACE/Wayback_System', 'firsthand_gameplay', 'The Mock 是沙漠行星；The Backbone 较像地球；星系本体身份和地理。', '中文题采用带环境说明的英文行星 UI 名。'),
    reference('OCI', '发行商维基现行舰船改装', 'https://wiki.hoodedhorse.com/MENACE/OCI', 'firsthand_gameplay', 'Garage 维修载具，Quarters 宿舍增加总人手容量；舰船改装有基础和进阶项。', '只用虚构能力说明，不采用数值冲突项。'),
    reference('TRADE', '发行商维基黑市交易页', 'https://wiki.hoodedhorse.com/MENACE/Black_Market', 'firsthand_gameplay', '虚构以物易物、废件、矿物、档案和货值。', '仅游戏资源交换界面。'),
    reference('RANK', '发行商维基晋升与降级', 'https://wiki.hoodedhorse.com/MENACE/Promotion_and_Demotion', 'firsthand_gameplay', '任务或次要目标赚晋升点、人物晋升、降级返还部分点数。', '不用数值和早期玩法。'),
    reference('JEAN', '发行商维基 Jean Sy 角色页', 'https://wiki.hoodedhorse.com/MENACE/Jean_Sy', 'firsthand_gameplay', 'Jean Sy 的 Sy Corp 背景和 Trinketing。', '只用其履历与非暴力资源特长。'),
    reference('CHAR', '发行商维基角色背景与个性', 'https://wiki.hoodedhorse.com/MENACE/Characters', 'firsthand_gameplay', '固定四名初始角色之外的身份、飞行员与队长及个人履历。', '只使用人物出处、配置界面、个性与角色故事。'),
    reference('OP', '发行商维基行动与奖励页', 'https://wiki.hoodedhorse.com/MENACE/Operations', 'firsthand_gameplay', '行动奖励、保护定居者、回收定居点，以及声望和舰船点奖励。', '不使用阵地、攻击、配装和军法信息。'),
]


SLOTS = [
    ('星图上先看哪个求救信号', '从实际星图的气候、信任和奖励来比较下一站。', [
        ('星图上，沙漠行星 The Mock 和像地球的 The Backbone 都有新行动。你先打开哪页？', 'STEAM STAR BRIDGE',
         [('看沙漠星，想先去个环境没见过的地方', 'w'), ('看类地星，想看看居民有什么委托', 'o')]),
        ('两份求救信号中，一份能帮熟悉的派系涨信任，另一份给的舰船改装点更多。你接哪份？', 'INTRO BRIDGE OP',
         [('帮熟悉的派系，想把这边关系接着做起来', 'o'), ('接改装点多的，船上那项修整还缺点数', 'y')]),
        ('星图上冒出一个新行动。你先点行动看回报，还是到派系页查对方是谁？', 'BRIDGE INTRO',
         [('先看回报，想知道做完能拿到什么', 'q'), ('先看派系，想弄清这个请求从哪儿来的', 's')]),
    ]),
    ('行动列表怎么排顺序', '用正式更新的非固定顺序、光照图标和胜利点做取舍。', [
        ('一场短行动还差几点。你先选高分任务早点接近结算，还是做分少但更熟的一项？', 'V715 POINTS OP',
         [('选高分，想试一趟少做几站就结算', 'k'), ('做熟悉的，对这类目标比较有把握', 'h')]),
        ('昼夜栏显示下一轮天就黑。你这轮先进定居点，还是留到天黑时再去？', 'V715 POINTS',
         [('这轮就去，想先把这个地方认清楚', 'w'), ('留到夜里，想看看它天黑后的样子', 'a')]),
        ('任务简报里标着主目标和额外目标。你先按主目标安排，还是把额外目标也排进去？', 'RANK OP INTRO',
         [('先安排主目标，我喜欢把眼前这件事做完', 'q'), ('也排额外目标，想给角色多攒点晋升点', 'g')]),
    ]),
    ('Impetus 先修哪一项', '围绕同一艘虚构舰船的不同设施看优先顺序。', [
        ('舰船点只够先修一项。你选扩充人手上限的宿舍，还是能修载具的车库？', 'BRIDGE INTRO OCI',
         [('修宿舍，想让舰上还能多接些人', 'o'), ('修车库，先把平常用的那几辆车养好', 'y')]),
        ('选好的普通改装已经付得起，更高一级的还差点数。你先装普通版，还是继续攒？', 'OCI INTRO BRIDGE',
         [('先装普通版，想看到改装效果再定下一步', 'f'), ('继续攒，手里的长期目标已经想好了', 'g')]),
        ('派系信任涨了，舰桥有新的改装可看。你先打开新解锁，还是回去看原先要修的舱位？', 'INTRO OCI',
         [('先看解锁，我想知道到了新关系又出了什么', 'c'), ('先看原舱位，想先完成手里那项改装', 'q')]),
    ]),
    ('舰上该给谁留个位置', '用名单、权限和已实装的队长档案做人员取舍。', [
        ('黑市档案已经开出 Kubra，权限够招她，但还想给舰上事件留些。你怎么选？', 'V718 INTRO BRIDGE',
         [('先请她，想把新角色带上看看', 'i'), ('权限暂时留着，下次出事件时有余地', 'y')]),
        ('你也开到了飞行员 Clay Fleetwood。队里已经能继续出发，你先换新面孔，还是再用一回熟人？', 'V718 CHAR',
         [('请 Fleetwood，想认识这位 Wayback 本地人', 'o'), ('用熟人，想把原先这队继续养下去', 'g')]),
        ('一个暂时用不上的队长可以解聘，返还权限，也能留到以后轮换。你怎么安排？', 'INTRO CHAR BRIDGE',
         [('先放回待聘名单，我想把权限腾出来', 'y'), ('先留着，有替补我用这支队更安心', 'o')]),
    ]),
    ('晋升点给谁', '在不同的升级、留存与撤销成本下看培养习惯。', [
        ('攒够一次晋升，常用队长能点下一项，新队长也能点第一项。你先给谁？', 'RANK CHAR',
         [('给常用队长，想把手上的成长线养下去', 'g'), ('给新队长，想试试他能走哪一条路', 'i')]),
        ('Jean Sy 已经能晋升。你先给他多一个天赋，还是把点数留给还没晋升过的人？', 'RANK JEAN',
         [('先给 Jean Sy，想把这位队长的能力养起来', 'g'), ('先留点，我希望更多人都有能用的天赋', 'y')]),
        ('给队长点的最新天赋不合手。降级会退一部分点数。你现在改，还是再试几次再决定？', 'RANK CHAR',
         [('先退一项，想试试另一条天赋', 'i'), ('留着再玩，想弄清它怎么用才合适', 't')]),
    ]),
    ('黑市这次拿什么换', '用真实的游戏易货价值、档案和新一轮货架作选择。', [
        ('黑市一份队长档案刚好够换，但得交出一批矿物。你换档案，还是先把矿物留着？', 'TRADE INTRO BRIDGE',
         [('换档案，想知道这次能认识谁', 'o'), ('留矿物，给下一次喜欢的货留点余地', 'y')]),
        ('做完行动，黑市又换了货。一件配件正合心意，另一栏还有补充人手。今天先换什么？', 'TRADE INTRO',
         [('换配件，想把相中的东西先放进收藏', 'c'), ('补人手，想下次轮换起来宽松些', 'y')]),
        ('交换价值差一点。你多放件备用品换下它，还是用几份零散备件刚好把差额凑上？', 'TRADE INTRO',
         [('直接用备用品，想尽快完成这次交换', 'q'), ('凑备件，想把手头的东西尽量用合适', 'y')]),
    ]),
    ('新档或旧设置调哪里', '使用已实装的战役长度、最低缴获和台词显示。', [
        ('新档能开扩展战役，晋升和舰船点攒得慢一些。你选慢档，还是按普通节奏玩？', 'V718 BUILD',
         [('开慢档，想多在几个星球待一阵', 'w'), ('用普通节奏，想早点看舰船和人物成长', 'g')]),
        ('自定义难度能调最低缴获比例。你调高一点，让几场下来手头宽裕些，还是保留默认？', 'V718 V715',
         [('调高，我想先试一试拿到的东西', 'i'), ('保留默认，想按原来那点收成慢慢攒', 't')]),
        ('舰上偶尔跳出的角色短句一眨眼就没了。你把台词显示调久些，还是保留原速度？', 'V718 CHAR',
         [('调久些，想听清是谁在说自己的事', 's'), ('保留原速度，想让一轮接着一轮走', 'q')]),
    ]),
    ('回来先确认哪一份变化', '把重点放在舰桥的统计、角色简介和行动进度。', [
        ('回到 Impetus，晋升点刚涨，船上的改装点也够一项。你先打开哪页？', 'INTRO OCI RANK BRIDGE',
         [('先开晋升页，想看看人物能学哪项', 'g'), ('先开改装页，想把船上一个故障位补起来', 'y')]),
        ('行动列表从两套图标显示难度。你先把两种标记的说明看明白，还是先选认得的任务？', 'V715 POINTS',
         [('先弄清两种图标，想知道它们差在哪', 'p'), ('先选认得的，想在熟悉的目标里看新界面', 'h')]),
        ('在队长页看到 Jean Sy 的背景和拾取小物的天赋。你先看履历，还是先看这项天赋的说明？', 'JEAN CHAR',
         [('先看履历，想知道他为什么会来 Wayback', 's'), ('先看天赋，想知道小物会怎样进清单', 'p')]),
    ]),
    ('那几颗行星最记得什么', '让行星色调、操作回顾、派系事件和星图关连各有可选入口。', [
        ('回想第一次在 The Mock 停留，你更记得沙漠的颜色，还是后来才读懂的星图信息？', 'STAR BRIDGE INTRO',
         [('记得沙漠，一看到地图色调就能想起来', 'a'), ('记得星图，各种标记终于能对上了', 'p')]),
        ('The Backbone 的一次行动做完了，你更记得地表像家乡，还是委托方的信任终于涨了一格？', 'STAR INTRO OP',
         [('记得地表，那个地方一眼就认得出来', 'h'), ('记得信任变化，这次终于有了回音', 'o')]),
        ('救完定居者回到船上，你先想起他们的求救信号，还是结算里多出来的那份奖励？', 'OP INTRO BRIDGE',
         [('想起那条信号，我还记得当时为何点它', 's'), ('想起结算，做完以后很想知道多拿了什么', 'f')]),
    ]),
    ('哪次舰桥决定还记得', '回顾整修、黑市与主界面中的典型瞬间。', [
        ('回想第一次把 Impetus 的空舱补起来，你更记得选了哪项装置，还是它第一次开始起作用？', 'BRIDGE INTRO OCI',
         [('先想到装置，我还记得那格点数怎么花的', 'y'), ('先想到它起作用，装上之后游戏真有了变化', 'f')]),
        ('换过黑市的东西后，你更容易想起某个偶然刷出的物件，还是手上刚好凑齐它的那一次？', 'TRADE INTRO',
         [('想起刷出的东西，好几次翻页最后才看到', 'c'), ('想起凑齐那次，正好手上的价值都用上了', 'y')]),
        ('扩展战役玩过一阵后，你更喜欢同一队人在船上待得久了，还是每次终于够点数升一级？', 'V718 RANK CHAR',
         [('同一队人待得久，后来熟得一眼能叫出名', 'o'), ('终于升一级，慢慢攒起来那下很有印象', 'g')]),
    ]),
    ('角色留给你哪段印象', '在实际具名角色的履历、轮换与个性中回顾体验。', [
        ('说起 Jean Sy，你先想起他和 Sy Corp 的关系，还是队里清点小物时会想到他？', 'JEAN CHAR',
         [('想到他的来历，读过就记住是谁家的', 's'), ('想到那些小物，已经和这个人连在一起', 'c')]),
        ('使用过 Kubra 之后，你更记得第一次档案亮出她的名字，还是后来她在旧队里的位置？', 'V718 CHAR',
         [('记得那份档案，开的那次很出乎意料', 'c'), ('记得她在旧队里，我会把这些人一起记住', 'o')]),
        ('带了常用队长好几次，后来换过人。你更记得老面孔的短台词，还是新人上来后晋升选页的变化？', 'V718 CHAR RANK',
         [('记得老面孔的短句，和那阵子玩的感觉连着', 's'), ('想起晋升选页，换人之后又有东西可摸索', 'i')]),
    ]),
    ('行动完结后想回想什么', '回顾新版行动进度、跳过部分地图或额外目标选择。', [
        ('短行动结算时，你更记得第一次靠几项任务凑满胜利点，还是它留下没打的地图？', 'V715 POINTS OP',
         [('记得凑满时，看见数字一格格涨上去', 'f'), ('记得留着的地图，想过下次挑不同的顺序', 'w')]),
        ('完成过一次长行动。你更喜欢看结算分高，还是把这次原本想去的几张图都看过？', 'POINTS V715 OP',
         [('更在意结算，想知道这趟奖励拿了多少', 'k'), ('更在意看过的地图，晚上和白天都留下印象', 'w')]),
        ('做过几次额外目标后，你更记得晋升点攒够了，还是有一件事后来想想还想回来补？', 'RANK POINTS OP',
         [('记得能晋升，知道这些额外事最后用在哪', 'g'), ('记得没做成的一件，下回想再试着办完', 'q')]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (key, (prompt, source_keys, choices)) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows, strict=True)):
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': key, 'text': prompt, 'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{source_key}' for source_key in source_keys.split()],
            'modes': [],
            'options': [{'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                        for letter, (label, signal) in zip('ABCD', ordered)],
            'design_purpose': purpose,
            'interpretation_boundary': '按 Steam Windows《威赫战线 MENACE》v0.7.18 正式抢先体验版的游戏菜单作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.menace', '威赫战线 MENACE', ['steam-2432860'],
    'Steam Windows 正式抢先体验 v0.7.18+22828（public 26432779）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('Steam App 2432860，Windows 公开构建 26432779（2026-11-04）。',
           '使用已实装的任务选择、扩展战役、舰桥管理、星图和角色。少数行星名称采用英文 UI 名并描述环境。',
           '排除演示版、测试更新、尚未实装的路线图和现实战术。'),
)]
