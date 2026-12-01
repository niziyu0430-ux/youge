from question_authoring import SIGNALS, pack


PREFIX = 'SH3024040'
MANUAL = 'https://shared.fastly.steamstatic.com/store_item_assets/steam/apps/3024040/manuals/660220d63224ed63cb17885b34e9477fd926b6e3/Stronghold_Crusader_Definitive_Edition_Manual_-_English_v1.02.pdf?t=1770133345'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('STORE', 'Firefly 简体中文商店页', 'https://store.steampowered.com/app/3024040/?l=schinese', 'developer', '决定版身份、Windows、本体与各付费包。', '不同于 Crusader HD、Crusader II 和第一代要塞重制。'),
    reference('BUILD', 'Steam Windows 公开分支 24816905', 'https://steamdb.info/app/3024040/depots/', 'store_build_history', '2026-08-24 v2.8.2，公开 Windows 本体。', '不采用 demo、测试分支或未来计划。'),
    reference('UI', 'Firefly 正式手册：决定版界面与新功能', f'{MANUAL}#page=5', 'developer', '资源、目标快捷页，新旧控制、额外缩放、书记官箭头、复制建筑。', '只用 3024040 的功能。'),
    reference('RATIONS', 'Firefly 正式手册：粮仓与配给面板', f'{MANUAL}#page=16', 'developer', '粮仓口粮、食物查看与开关、食物种类；人气与税率另见第 9、17 页。', '不采用其他版本的人气数值。'),
    reference('MARKET', 'Firefly 正式手册：税金与自动交易', f'{MANUAL}#page=17', 'developer', '市场分类、手动买卖、自动交易数量阈值。', '只问可交易物品和有市场的场景。'),
    reference('INDUSTRY', 'Firefly 正式手册：民生建筑清单', f'{MANUAL}#page=31', 'developer', '粮仓扩容量、苹果园、奶酪、小麦、磨坊和面包坊。', '只用民用生产。'),
    reference('MODES', 'Firefly 正式手册：历史战役、时之沙与自由建造', f'{MANUAL}#page=38', 'developer', '新历史战役、时之沙成绩、合作玩法、自由建造高级选项。', '时之沙取本体赛道及通用界面。'),
    reference('FREE', 'Firefly 正式手册：自由建造高级设置', f'{MANUAL}#page=40', 'developer', '初始黄金、物资、随机事件、和平时间与事件面板。', '只问城镇经营。'),
    reference('EDITOR', 'Firefly 正式手册：地图和自定义情景编辑', f'{MANUAL}#page=44', 'developer', '画笔、地形、场景条件、地图读取和工坊。', '仅沙盒创作和经济条件。'),
    reference('AUTUMN', 'Firefly 免费秋季更新完整记录', 'https://steamcommunity.com/app/3024040/discussions/0/599666256597257027/', 'developer', '鳄鱼领主经济战役、自由图 The Thirsty Trail、时之沙非计时选项、小规模联机 UI、纹章编辑器。', '不计秋季付费包。'),
    reference('WINTER', 'Firefly 冬更创作工具与工坊', 'https://fireflyworlds.com/2026/02/03/create-your-own-lord-the-winter-update-now-live/', 'developer', '地图库、城堡与角色工坊、自订路线和冬季免费内容。', '仅本体冬更。'),
    reference('WINTERLOG', 'Firefly 冬更完整记录', 'https://steamdb.info/patchnotes/21762045/', 'developer', '新地图 Approaching Seas，Co-Op 加入路线完成视频。', '采用开发者发布中的免费内容。'),
    reference('SPRING', 'Firefly 春更记录：经济战役地图进入沙盒', 'https://steamdb.info/patchnotes/22887215/', 'developer', '五张鳄鱼领主战役原图进入自由建造。', '只取免费更新地图。'),
    reference('SUMMER', 'Firefly 夏季本体免费升级', 'https://fireflyworlds.com/2026/08/05/stronghold-crusader-des-fourth-update-and-dlc-are-now-available/', 'developer', '新免费双人路线、免费地图包与各付费内容的边界。', '不取付费路线和领主。'),
    reference('CROC1', '鳄鱼领主第一关 PC 任务牌及实况', 'https://www.youtube.com/watch?v=8wwD1SVAVSw', 'firsthand_gameplay', '第一关要求人口、果品和沥青，10:10 果园进度。', '侧重民生目标，数值随难度不作答。'),
    reference('CROC2', '鳄鱼领主第二关 PC 任务牌及实况', 'https://www.youtube.com/watch?v=u59_ti7ubtE', 'firsthand_gameplay', '第二关限期囤石、面包和黄金。', '只引用目标和民用面包。'),
    reference('CROC4', '鳄鱼领主第四关 PC 任务牌及实况', 'https://www.youtube.com/watch?v=ihp1xPWkRXI', 'firsthand_gameplay', '第四关河畔场景与奶酪储量目标。', '只引用地图和食品。'),
    reference('CROC5', '鳄鱼领主第五关 PC 任务牌及实况', 'https://www.youtube.com/watch?v=uy14R5xXGeg', 'firsthand_gameplay', '最终关目标和石料在最终关的用途。', '只引用石料储量。'),
]


SLOTS = [
    ('第一个自由建造档', '让玩家在实际沙盒条件里做取舍。', [
        ('自由建造还能设起始金和物资。开新档时，你想多给一些，还是留一个紧巴巴的开局？', 'FREE UI',
         [('给足一些，我想先搭出心里的城镇', 'a'), ('少给一些，想看手头这点东西能撑出多大的城', 'i')]),
        ('给自由建造选随机事件时，你想开着看集市何时出现，还是关掉先专心铺城？', 'FREE UI',
         [('开着，想让城里隔一阵就有点变化', 'f'), ('关掉，想按自己的节奏慢慢建', 'h')]),
        ('打开自由建造的高级设置。你想在官方大图上扩城，还是重用自己熟悉的小图练布局？', 'FREE AUTUMN STORE',
         [('开张大图，想看看城还能铺到哪里', 'w'), ('留在小图，想把每一块地都安排好', 'y')]),
    ]),
    ('交给市场还是自己管', '使用决定版新增交易设置，让玩家决定自动补、自动卖或留库存。', [
        ('石料刚好够一轮工程。你会给市场设自动补货，还是缺了才开市场买？', 'MARKET UI',
         [('设个下限，工程开了就不用老回市场', 'y'), ('缺了再买，想把每一笔金币花在哪看清楚', 'p')]),
        ('仓里的苹果又堆多了。你会开自动卖出，还是把这批果子留给后面涨人口？', 'MARKET RATIONS INDUSTRY',
         [('先开自动卖，想让多出来的果子持续换金币', 'y'), ('留着，想等城里人多了也能照常供餐', 'g')]),
        ('手动从市场买小麦，现钱也能用来补现成面包。粮仓还没见底时你买哪样？', 'MARKET INDUSTRY RATIONS',
         [('买小麦，想让自己的磨坊和面包坊转起来', 'y'), ('买面包，想先把现在的口粮稳住', 'q')]),
    ]),
    ('新城民生先补哪块', '用书记官和新版快捷页观察人口、口粮与食物选择。', [
        ('书记官书上的人气箭头往下。口粮偏低，税也收得高，你先动哪个滑块？', 'UI RATIONS MARKET',
         [('先加口粮，粮仓还有存货，先让居民吃饱', 'h'), ('先降税，让人气缓一缓再决定口粮', 'y')]),
        ('资源快捷页上，苹果一直涨，奶酪快吃完。先补奶酪，还是再增一片果园？', 'UI INDUSTRY RATIONS',
         [('补奶酪，多留一种食物，粮仓更好周转', 'y'), ('多种苹果，想把手头这条生产线做大', 'g')]),
        ('在沙盒复制民用建筑，木材只够先起一组苹果园或一排民房。你先放什么？', 'UI INDUSTRY RATIONS',
         [('先放果园，想等粮多了再接新居民', 'y'), ('先放民房，我希望先把人口上限腾开', 'g')]),
    ]),
    ('鳄鱼领主战役的任务栏', '用新增故事真实目标辨别人力、期限和存货偏好。', [
        ('鳄鱼领主第一关，目标栏同时缺人口和果品。你先补住房，还是先把果园开起来？', 'CROC1 AUTUMN INDUSTRY',
         [('先补住房，我想早点凑到任务要的人口', 'g'), ('先开果园，先把后续也要吃的果子存起来', 'y')]),
        ('鳄鱼领主第二关《补给站》有截止时间，面包和石料都没达标。你先追哪项？', 'CROC2 AUTUMN INDUSTRY',
         [('先追面包，想把比较长的一条生产线跑起来', 'y'), ('先追石料，想先把一条库存目标收掉', 'q')]),
        ('鳄鱼领主第四关《河畔》要囤奶酪。粮仓已经有奶酪时，你想关掉奶酪配给，还是添奶牛场跟上消耗？', 'CROC4 AUTUMN RATIONS INDUSTRY',
         [('先停奶酪配给，其他食物够时更好补到任务量', 'q'), ('添奶牛场，希望供餐和囤货能一起维持', 'y')]),
    ]),
    ('看中哪种沙盒地图', '在已发布的决定版地图中辨别压力、空间和回访偏好。', [
        ('《干渴之路》资源多。从这张图开沙盒，你想先沿绿地做长街，还是围着一个粮仓建小镇？', 'AUTUMN INDUSTRY',
         [('沿绿地铺开，想看看长街在大地图上的样子', 'a'), ('围着粮仓建，想让第一片民生区紧凑一点', 'y')]),
        ('春更把鳄鱼领主的旧战役地图放进沙盒了。你想回熟悉的图重排城镇，还是去《古河》看没逛透的地方？', 'SPRING FREE',
         [('回最熟的那张，想改掉上次看着别扭的布局', 'y'), ('去《古河》，想看看没看完的河段', 'w')]),
        ('在沙盒海岸图选址。你会用新增的缩放档先看全景，还是拉近找一块喜欢的地？', 'UI WINTERLOG FREE',
         [('先看全景，想把住宅和产业大概排开', 'y'), ('拉近找地，想先在自己喜欢的风景里落脚', 'a')]),
    ]),
    ('自己做个经济关卡', '用新版地图、条件与工坊界面表达创作和测试习惯。', [
        ('编辑器已经画出一段河岸。你想先把小镇的地形做完，还是先跑一次试玩看看好不好建？', 'EDITOR UI',
         [('先画完，想让成片的地形看起来顺眼', 'a'), ('先试玩，想知道画出来的地方能不能用', 'f')]),
        ('在自定义情景里加一个胜利条件。你先试库存达标，还是人口达标？', 'EDITOR MODES CROC1',
         [('库存达标，想给来玩的人留一题产量难题', 'p'), ('人口达标，我更想看到小镇一点点热闹起来', 'g')]),
        ('地图编辑器能读旧地图，也能从空地开始。你做第一张地图会从哪边起？', 'EDITOR WINTER',
         [('读旧图，拿熟悉的地形试自己想加的规则', 'f'), ('从空地画，我想让河道和绿洲都由自己定', 'i')]),
    ]),
    ('开局怎么和朋友选', '在合作地图列表、房间与进度界面中呈现社交选择。', [
        ('双人路线还有旧进度，夏更也送了新路线。你和朋友今晚接旧档，还是开新的？', 'MODES SUMMER',
         [('接旧的，想和同伴把没看完的那段走完', 'q'), ('开新的，想一起看没见过的关卡样子', 'o')]),
        ('朋友第一次来，你开带自选地图的合作房间，还是带他进按顺序开放的合作路线？', 'AUTUMN MODES SUMMER',
         [('开自选房，一起定好想玩的地图和起始条件', 'o'), ('进路线，让这套关卡自己往下展开', 'q')]),
        ('同一个搭档再玩合作路线。你想继续沿用各自的起始位置，还是用大厅功能对调看看？', 'AUTUMN MODES',
         [('留在原位，想把上次没做顺的事改好', 't'), ('对调，想换到另一个起点看看经营空间', 'i')]),
    ]),
    ('挑战选单里要不要掐表', '区分对限时、可控条件和界面反馈的喜好。', [
        ('时之沙能按时间上榜，也能关掉计时慢慢玩。第一次点进本体路线，你会怎样设？', 'MODES AUTUMN',
         [('计时留着，我想看看第一次能跑到哪个档', 'k'), ('关计时，想按自己的节奏看完关卡', 'h')]),
        ('进自定义遭遇战前，你想自己选本体地图，还是让“随机开局”只在官方地图里抽？', 'AUTUMN MODES',
         [('自己挑，想挑一张适合这次安排的图', 'y'), ('限官方图随机，想让地图先给我出道题', 'i')]),
        ('决定版能用现代或经典操作。想回玩第一次通的关卡，你先换新键位试一次，还是沿用熟悉的按法？', 'UI MODES BUILD',
         [('换现代，想比较同一关换键位有什么差别', 'f'), ('用经典，熟悉的按法更能让我沉进去', 'h')]),
    ]),
    ('鳄鱼领主通完以后', '回顾实际战役目标、产线和地图记忆。', [
        ('通了鳄鱼领主第一关后，最记得粮仓里果品慢慢涨，还是最后一批居民搬进来？', 'CROC1 AUTUMN',
         [('记得果品进仓，任务差多少一眼就看得见', 'f'), ('记得居民，城里从空荡荡变热闹了', 'g')]),
        ('《补给站》过关后，你更想再试一次做面包能快多少，还是先去看后面的河畔地图？', 'CROC2 CROC4',
         [('再试面包，看看同一套时间能不能跑得更顺', 't'), ('去河畔，我对这趟沿河行程更好奇', 'w')]),
        ('鳄鱼领主最后一关的石料清单填满了。回头看，你更怀念补齐目标，还是整座城一起动起来？', 'CROC5 AUTUMN',
         [('填满清单，看到验收那一下最有成就感', 'q'), ('看城运行，最有成就感的是好几条产线同时转', 'y')]),
    ]),
    ('新版选页留下什么', '回顾新战役、时间面板和合作结尾。', [
        ('决定版新加《男爵十字军》和《第七次十字军》。回到历史战役选页，你最想再看哪一篇？', 'MODES STORE',
         [('看男爵篇，想接着看这段相对少见的故事', 's'), ('看第七次，想重走上次还没看细的地图', 'w')]),
        ('在时之沙的待超越时间列表看到旧成绩，你更想压一下时间，还是补完没打过的本体关卡？', 'MODES AUTUMN',
         [('想压时间，最快的一次还可以再推一点', 'k'), ('想补没打过的关，把整篇一点点走完', 'q')]),
        ('看完双人路线的结束视频，你更记得一直一起玩的伙伴，还是两个人总算把同一条路线走完？', 'WINTERLOG MODES SUMMER',
         [('记得搭档，一关关商量的那些小事最清楚', 'o'), ('记得走完，这条在列表里留了很久', 'q')]),
    ]),
    ('回到城里还想改什么', '回顾沙盒版本、分工与外观偏好。', [
        ('把战役里的《古河》当沙盒重开，你最想重做田和粮仓的位置，还是把沿河街景慢慢搭出来？', 'SPRING INDUSTRY FREE',
         [('重做田和仓，想看看送货能不能更顺', 'y'), ('慢慢搭街景，这张图最吸引我的是河边', 'a')]),
        ('以前常在粮仓和市场之间来回。回到决定版，你更记得交易能自动跑，还是库存终于能随手扫一眼？', 'UI MARKET',
         [('记得自动交易，设好一次就能把心思放回城里', 'y'), ('记得资源快捷页，排查哪里缺货比以前快', 'p')]),
        ('决定版能换单人配色和书记官。回想自己的城，你先想起城镇旗色，还是熟悉的书记官？', 'UI STORE',
         [('旗色，我一看颜色就知道是哪一座城', 'a'), ('书记官，他陪我看着这座城一点点长起来', 'h')]),
    ]),
    ('做完一张地图留下什么', '回顾亲自定制、样式和创作效果。', [
        ('保存第一张自制绿洲后，你最想在里面自己住一局，还是请朋友在本地看看城镇好不好建？', 'EDITOR WINTER',
         [('我先玩，想看看自己画的地方住起来是什么样', 'h'), ('请朋友试，想听别人第一眼会在哪落脚', 'o')]),
        ('用过秋更新的纹章编辑器回看旧存档。你更喜欢保留一路用的印记，还是给新档重新配一面？', 'AUTUMN UI',
         [('留着，它已经跟那座城的样子连在一起了', 'r'), ('重新配，新城想换一种看得出来的风格', 'a')]),
        ('回看编辑器做出的第一个经济情景。你最满意的是别人一看目标就明白，还是不同人盖出了不同的小镇？', 'EDITOR MODES',
         [('看懂目标，我想做一张一进图就能上手的关', 'f'), ('小镇各不一样，想看看条件还能玩出什么', 'i')]),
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
            'source_ids': [f'{PREFIX}_{source_key}' for source_key in references.split()], 'modes': [],
            'options': [{'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                        for letter, (label, signal) in zip('ABCD', ordered)],
            'design_purpose': purpose,
            'interpretation_boundary': '按 Windows Steam《要塞十字军东征：决定版》正式本体和免费更新的民生、地图、编辑器以及关卡菜单作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.stronghold-crusader-definitive', '要塞十字军东征：决定版', ['steam-3024040'],
    'Steam Windows 正式本体与免费更新（v2.8.2，public 24816905）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('Steam App 3024040，Windows 公开构建 24816905（2026-08-24）。',
           '含正式本体、鳄鱼领主经济战役、免费自由建造地图、工坊以及本体合作路线。',
           '和两款旧 Crusader、第一代决定版、付费领主和对应付费关卡分开。'),
)]
