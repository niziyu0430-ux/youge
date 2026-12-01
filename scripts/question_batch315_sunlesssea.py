"""SUNLESS SEA, Failbetter's base PC release (Steam 304650)."""

from question_authoring import SIGNALS, pack, source


def _source(key, title, url, kind, supports, limits):
    return {**source('SS315_' + key, title, url, kind, supports, limits), 'checked_at': '2026-12-01'}


SOURCES = [
    _source('PC', 'Steam 商店：SUNLESS SEA',
            'https://store.steampowered.com/app/304650/?l=schinese', 'official_product',
            '2015 Steam 正篇|Windows 和其他原生桌面平台|官方无简中、中文评测',
            '不采用商店捆绑中的 Zubmariner 或 SUNLESS SKIES。'),
    _source('CN', '社区汉化维护者使用的中文标题',
            'https://github.com/diskrubbish/Sunless_Sea_Chinese_Translation_Mod_Re', 'firsthand_gameplay_reference',
            '玩家使用无光之海|社区使用沦敦称呼',
            '仅用于称呼；原版没有内置汉化，无需安装该补丁。'),
    _source('DEV', 'Failbetter 官方本体和扩展介绍',
            'https://www.failbettergames.com/games/sunless-sea', 'official_product',
            '海面航行|地下海和沉沦伦敦|船员、吉祥物、目标和船只|手绘港口',
            '页面下方水下内容属于扩展。'),
    _source('UPDATE', 'Failbetter 游戏内容更新',
            'https://www.failbettergames.com/news/sunless-sea-content-updates', 'official_update',
            '港口报告、海军部|伊雷姆和魔术师|盐狮、首位馆长和墓民旅行|船长家庭和继承',
            '取正式版保留的内容，配合实玩确认。'),
    _source('UI', 'Failbetter 教学、海图和图鉴界面说明',
            'https://www.failbettergames.com/news/tutorial-and-keybinding', 'official_update',
            '航海图和未探索区|图鉴选页|货舱、商店与菜单',
            '采用 PC 的操作和面板，不套主机菜单。'),
    _source('SAPPHIRE', 'Failbetter 图鉴日志、船长继承说明',
            'https://www.failbettergames.com/news/sapphire-is-here', 'official_update',
            '日志分类列表可展开|继承可选与前任的关系|故事页',
            '早期补丁与正式版资料交叉核对。'),
    _source('LEGACY', 'Failbetter 解释本作的档位、海图继承与地图变化',
            'https://www.failbettergames.com/news/sunless-sea-vs-sunless-skies-death-legacies-and-repetition',
            'official_product', 'Unforgiving/Merciful|主动存档的改变|沿用旧海图与重新探索',
            '只取 SUNLESS SEA 段落。'),
    _source('DIAMOND', 'Failbetter 公告里的北方港口及灯光地标',
            'https://www.failbettergames.com/news/diamond-is-here', 'official_update',
            'Frostfound、Irem、海上雕像和盐狮故事|Gazetteer',
            '只用海面可及的地点。'),
    _source('BASIC', 'Steam PC 玩家实玩：新船长与伦敦港',
            'https://steamcommunity.com/sharedfiles/filedetails/?id=581478001', 'firsthand_gameplay_reference',
            '泊港界面、出身、三种主要志向|伦敦住处、商店、海军部、船员及航行警示',
            '只取界面和叙事，避免现实航行操作。'),
    _source('ISLE', 'Hunter’s Keep 同版交谈与午餐实录',
            'https://www.youtube.com/watch?v=3uLKbjeiMZ8', 'firsthand_gameplay_reference',
            '首次登岛、三姐妹、选择一位吃午饭、岛的往事和画面',
            '取前期登岛及聚餐；不写后续伤害。'),
    _source('CURATOR', 'PC 玩家初次访问墓地殖民地的实录与手记',
            'https://bjarke.it/sundaymorninggame/sunless-sea', 'firsthand_gameplay_reference',
            'Venderbight 登岸|交送墓民|首位馆长和七色书|Hunter’s Keep 三姐妹',
            '记录特定船长海图，不推广固定港口顺序。'),
    _source('LORE', 'Steam PC 玩家原作任务和分港记录',
            'https://steamcommunity.com/sharedfiles/filedetails/?id=2413351117', 'firsthand_gameplay_reference',
            '后继者各项继承、船员故事|墓民旅行与馆长|盐狮、Frostfound、Irem 和大学见闻',
            '只取文章的海面本体段落。'),
    _source('VIDEO', '原作 PC 实录：路线、地图、船舱、报告与故事',
            'https://www.youtube.com/watch?v=39mqnEBOSec', 'firsthand_gameplay_reference',
            '20:23–44:45 航行与发现、59:13 学者、1:04:14 故事、1:13:55 志向与继承',
            '只使用原作海面和读书体验。'),
    _source('ACH', 'Steam 原作成就页：遗嘱与继承关系',
            'https://steamcommunity.com/achievements/304650', 'official_product',
            'Correspondent、Shipmate、Pupil|遗嘱|子女成为船长',
            '忽略潜水相关成就。'),
]


def _slot(number, topic, purpose, cases):
    variants = []
    for index, (scene, text, references, choices) in enumerate(cases):
        offset = (number + index - 1) % len(choices)
        variants.append({
            'key': ('V1', 'ALT1', 'ALT2')[index],
            'scene': scene,
            'text': text,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': ['SS315_' + key for key in references.split()],
            'modes': [],
            'options': [
                {'id': chr(65 + position), 'label': label, 'signal': SIGNALS.get(signal, signal)}
                for position, (label, signal) in enumerate(choices[offset:] + choices[:offset])
            ],
            'design_purpose': purpose,
            'interpretation_boundary': '按无光之海 PC 本体玩过的情节作答。海图上部分港口位置会变，没遇过可以换题。',
        })
    return {'number': number, 'scene': topic, 'variants': variants}


PACKS = [pack(
    'sunlessseapc315', '无光之海（SUNLESS SEA）', ['steam-304650'],
    'Failbetter Games 2015 Steam 桌面版 SUNLESS SEA，本体海面故事。无光之海为社区译名。',
    [
        _slot(1, '第一趟要为什么出海', '比较立故事目标、积累内容和先看世界。', [
            ('初建船长选择志向', '给第一位船长选志向时，你更想追查父亲的下落，还是把海上的故事写成书？', 'PC CN DEV BASIC',
             [('选寻找父亲遗骨，一路追查线索', 's'), ('选写出海之歌，收集故事与秘密', 'c')]),
            ('创建船长时的诗人与哲学家', '新船长可以选诗人或自然哲学家出身。你更想试哪一个？', 'BASIC VIDEO',
             [('诗人，想从见闻里多积累秘密', 's'), ('自然哲学家，想试试观察相关的选项', 'p')]),
            ('码头接不接第一位墓民', '出发前，有位墓民想搭船去 Venderbight。你会接下，还是先这么出海？', 'UPDATE CURATOR LORE',
             [('接上这位乘客，先有个目的地', 'g'), ('暂不接，出港后挑自己想看的岛', 'w')]),
        ]),
        _slot(2, '图鉴打开哪一页', '比较先读人物任务、查船舱和看已有整理。', [
            ('返沦敦先交报告还是清点', '回到沦敦狼栈码头，你先到故事页找海军部，还是先看货舱还剩什么？', 'UI BASIC SAPPHIRE',
             [('先去把新港口的报告交了', 'g'), ('先清点货舱，再安排这趟在码头做什么', 'y')]),
            ('从伊雷姆离岸前核对记载', '在伊雷姆读过一段港口故事，出港前你会打开日志看记录吗？', 'SAPPHIRE DIAMOND UPDATE',
             [('看一眼图鉴日志，确认哪条事有了变化', 'p'), ('记着刚看过的事，直接去下个港口', 'w')]),
            ('离开伦敦前的报纸和商店', '船还在沦敦，你会先在住处读本地新闻，还是先打开商店补上缺的东西？', 'UI BASIC',
             [('先在住处读报，拿到 Recent News', 's'), ('先开商店，看看还缺多少补给', 'y')]),
        ]),
        _slot(3, '靠岸后优先为谁停留', '观察眼前人物、任务推进和读完地方叙事的取舍。', [
            ('猎人堡三姐妹的午餐', '猎人堡三姐妹请你吃午饭。能单独选一位时，你对谁最有兴趣？', 'ISLE CURATOR',
             [('爱说话的菲比，想听她讲', 'r'), ('爱笑的露西，想轻松过个午饭', 'h'), ('年长的辛西娅，想听听她怎么说', 's')]),
            ('墓地殖民地馆长和旅客', '船刚靠 Venderbight，墓民到了，馆长也可拜访。你会先做什么？', 'UPDATE CURATOR LORE',
             [('先送墓民到站，把这一趟办完', 'g'), ('先拜访馆长，听听在找什么', 's')]),
            ('伊雷姆魔术师话题', '带着和善的魔术师到了伊雷姆，他的故事可以推进。你会立刻找他，还是先看看港口故事？', 'UPDATE DIAMOND LORE',
             [('先找魔术师，想听这次的新进展', 'r'), ('先翻伊雷姆的港口故事', 's')]),
        ]),
        _slot(4, '一趟能多留多少地方', '区分以当前目标为先与探索支路。', [
            ('盐狮狮身人面石与附近海图', '盐狮的狮身人面石已经上船，海图上旁边还有空白。你会先回沦敦吗？', 'UPDATE DIAMOND LORE',
             [('先回沦敦，把这趟货交掉', 'g'), ('在海图空白边上多看一处再回去', 'w')]),
            ('新发现靠近熟悉的航段', '猎人堡附近还有一块没探索的海图。下一趟经过，你会径直回猎人堡吗？', 'UI ISLE VIDEO',
             [('沿着没亮的那一块找新地点', 'w'), ('直接回猎人堡，看姐妹家还有什么新故事', 'r')]),
            ('Frostfound 码头的茶与下一站', '在 Frostfound 停船时，可以和码头住客喝茶。你会先留下，还是继续往图上的下一站走？', 'DIAMOND LORE',
             [('先喝杯茶，听听这儿的说法', 'h'), ('先奔下一站，回程有空再来', 'g')]),
        ]),
        _slot(5, '该把收来的东西留给谁', '区别收藏、人物投入和资源回收。', [
            ('七色书与旅途中带回的颜色', '为馆长找来的颜色已经有一件。你会先交这一件，还是再找一两件再回去？', 'UPDATE CURATOR LORE',
             [('先去见馆长，听听交上去以后怎样', 's'), ('先再凑几色，想一起补上书里的空白', 'c')]),
            ('大学学者收海上见闻', '沦敦大学的学者愿意收你的海上见闻。你要拿去换回声币，还是留着？', 'BASIC VIDEO',
             [('交给学者，换钱给船上添东西', 'y'), ('留着，想给别的故事留机会', 'c')]),
            ('让秘密留给接下来的故事', '回沦敦时终于攒到一个秘密。你会拿它打开大学的机会，还是留给之后的选择？', 'BASIC VIDEO',
             [('先去大学，想看看那位学者还有什么', 's'), ('留在图鉴里，等下趟遇到更想做的事', 'y')]),
        ]),
        _slot(6, '海图和船上的细节', '观察靠信息规划或让场面带动自己。', [
            ('海蝠报告了新地点', '海蝠回来报告附近有地点。你先看一眼航海图，还是要看看实际能见到什么？', 'UI BASIC VIDEO',
             [('开图核一下发现的位置', 'p'), ('顺报告的方向去看看，到了再认', 'w')]),
            ('盐狮接货前查看货舱', '盐狮接货前，你会先开货舱看看能装多少，还是先去故事页把委托读完？', 'UI LORE UPDATE',
             [('先看还剩多少船舱格，再决定接不接', 'y'), ('先把委托看清楚，想知道为何要运这石头', 's')]),
            ('海图擦出一个陌生地名', '海图上新露出了 Frostfound。你会直接过去看看，还是先翻日志想想下一站要做什么？', 'UI DIAMOND SAPPHIRE VIDEO',
             [('把新地名当成这趟的下一站', 'w'), ('先看图鉴日志，按已经答应的事排路线', 'g')]),
        ]),
        _slot(7, '泊港后先顾哪一头', '比较保持周转、照顾人员和投入船本身。', [
            ('狼栈码头的商店与干船坞', '回到狼栈码头，船身得修，货舱也该补了。这两件事你先做哪件？', 'BASIC DEV UI',
             [('先去干船坞，把船身修好', 'b'), ('先补货舱，看看出港还缺什么', 'y')]),
            ('戴莫岛菌场的港口报告与茶', '菌场靠岸后，报告可写，管理员也能请你喝茶。你想先做哪件？', 'UPDATE LORE VIDEO',
             [('先写菌场的港口报告，回去好交差', 'y'), ('先和管理员喝茶，听听岛上的事', 'r')]),
            ('改造现有船或继续攒新船', '沦敦的商店有能换的引擎，船厂也有你想攒钱买的船。这时你会动用手上的钱吗？', 'DEV BASIC VIDEO',
             [('给现在的船换个引擎，先继续开它', 'b'), ('先存起来，为换整艘船准备', 'g')]),
        ]),
        _slot(8, '这轮和下一轮怎么接', '区分保存熟悉经历、照顾关系和重新开图。', [
            ('沦敦泊港切不切宽容模式', '沦敦靠岸后，手动保存会切到宽容模式。当前这位船长，你愿意改吗？', 'LEGACY BASIC',
             [('存一档，之后想回来看不同的港口选择', 'p'), ('沿用原模式，接着玩这一趟的结果', 't')]),
            ('新船长继承海图还是船员', '换船长时，只能挑一项继承。你希望留下旧海图，还是带走一位旧船员？', 'LEGACY SAPPHIRE LORE ACH',
             [('选通信人，把旧船长的海图留下', 'y'), ('选旧船伴，带上最舍不得的那个人', 'r')]),
            ('有住处后准备遗嘱', '船长在沦敦已经有能立遗嘱的住处。你会现在立下，还是先把钱留给下一趟？', 'UPDATE BASIC ACH LORE',
             [('先立好，给后来的船长留点家底', 'y'), ('钱先放在手上，继续做这任船长的事', 'g')]),
        ]),
        _slot(9, '最挂念哪个人物', '比较故事悬念、人物亲近感和港口气氛。', [
            ('记住姐妹或房子的缘故', '再想起猎人堡那顿午饭，你先记起的是给你讲故事的人，还是雾里的大宅？', 'ISLE CURATOR',
             [('首先想到坐在对面的那位姐妹', 'r'), ('先想到海雾里能看见灯的大宅', 'a')]),
            ('炉边或旅行纪念', '玩过给沦敦家里送纪念物的故事，你最记得物件本身，还是有人听船长说起大海？', 'UPDATE ACH LORE',
             [('哪件旅行纪念最后交给了孩子', 'c'), ('孩子听了以后也想出海', 'r')]),
            ('地图另一边的魔术师', '想起和善的魔术师，你更记得他一路讲的事，还是从哪座港口接到下一段？', 'UPDATE LORE VIDEO',
             [('更记得他个人的来历和后来的转变', 'r'), ('更记得伊雷姆等几个地方怎样接上', 'w')]),
        ]),
        _slot(10, '哪类发现值得再看', '区分视觉留印、重新探索和文字悬念。', [
            ('Frostfound 冰宫和码头', '说起 Frostfound，你更想再看海上遇见冰宫的画面，还是读港口那些人的故事？', 'DIAMOND LORE DEV',
             [('再看看黑海上的冰宫', 'a'), ('回码头读读那些住客', 's')]),
            ('两尊盐狮和货运往事', '想到盐狮，你先想起海上的两尊石像，还是那批石头到了沦敦的故事？', 'DIAMOND UPDATE LORE',
             [('想起远处一眼能认出的石像', 'a'), ('想起一路送到沦敦后冒出的问题', 's')]),
            ('第一次揭开大半海图', '回想第一次揭开一大片海图，你更喜欢地名一个个亮起，还是能把各港串成一趟？', 'UI LEGACY VIDEO',
             [('一个地名一个地名从黑暗里出现', 'w'), ('终于弄明白哪些港能排在一趟', 'y')]),
        ]),
        _slot(11, '哪些看见过的东西有分量', '区分条目、进度回报和听到的故事。', [
            ('一册七色书带来的余味', '首位馆长的七色书做完时，你更在意一色不少，还是各色背后的故事？', 'UPDATE CURATOR LORE',
             [('在意七页都找到了相应的颜色', 'c'), ('在意每一色是在哪段故事里碰见的', 's')]),
            ('上交第一批正式港口报告', '第一次在沦敦交了一批港口报告，你最满意的是跑过的地方变多了，还是带回来的回报？', 'UPDATE VIDEO BASIC',
             [('想到自己跑到过这么多处', 'w'), ('回声币和海军部的人情有了进展', 'y')]),
            ('日志里的角色与身份条目', '翻图鉴日志时，你更容易停在船长自己来历的条目，还是已经发生的那些港口故事？', 'SAPPHIRE BASIC VIDEO',
             [('看看这任船长选了什么来历和目标', 'r'), ('回想在各个港口遇到的事情', 's')]),
        ]),
        _slot(12, '哪种体验会想再玩一任', '观察达成志向、承担结果与重新认识地图的偏好。', [
            ('两种志向带来的成长', '玩到船长快实现志向时，追到父亲的线索和攒足退休金，你更享受哪种过程？', 'DEV UPDATE BASIC',
             [('一点点连起来的父亲往事', 's'), ('终于能靠自己的储蓄安顿下来', 'g')]),
            ('继承前任海图以后的感觉', '有过继承海图的船长后，你更怀念沿旧图出海，还是没继承时重新发现海域？', 'LEGACY VIDEO',
             [('熟悉的港口还在，像接着前一任走', 'y'), ('重新认识变化过的港口位置', 'w')]),
            ('Merciful 读档或接受故事的一次走向', '试玩过宽容模式之后，你最珍惜重读一种结局的机会，还是第一遍留下的走向？', 'LEGACY SAPPHIRE VIDEO',
             [('能回到泊港时，看看另一项选择接出什么', 'p'), ('更记得第一遍一路留下来的经历', 's')]),
        ]),
    ],
)]
