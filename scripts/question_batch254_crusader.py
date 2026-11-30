"""Stronghold Crusader HD (Steam 40970): desert castle economy and building."""

from question_authoring import SIGNALS, pack, source

MANUAL = 'https://steamcdn-a.akamaihd.net/steam/apps/40970/manuals/Stronghold_Crusader_HD_Manual_-_English.pdf'


def _source(key, title, url, kind, supports, limits):
    return {
        **source('CRUS254_' + key, title, url, kind, supports, limits),
        'checked_at': '2026-12-01',
    }


SOURCES = [
    _source('PC', 'Firefly 的 Steam 简中商店：十字军高清版',
            'https://store.steampowered.com/app/40970/Stronghold_Crusader_HD/?l=schinese', 'official_product',
            'App 40970、Stronghold Crusader HD (2012)、Windows|原作战役、遭遇战、编辑器与高清视图',
            '只问启动 Stronghold Crusader HD 所玩的经典规则，排除随附 Extreme 和独立 Definitive Edition。'),
    _source('HD', 'Firefly 官网：Stronghold Crusader HD 产品说明',
            'https://fireflyworlds.com/games/strongholdcrusader/', 'official_product',
            '沙漠地图、绿洲和城堡经济|分辨率允许全图实时查看|原版历史战役和十字军系列关卡',
            '不采用现代终极版额外地图、界面与规则，不以战争技巧作为答题内容。'),
    _source('MODES', 'Firefly 原版 HD 手册 §1.2、§1.8、§1.9：模式与地图工具',
            MANUAL, 'official_manual',
            'Castle Builder 自由建设|Crusader Trail、Custom Game 对电脑领主|地图地形编辑、经济剧本、放置起始要塞并游玩已存地图',
            '不假定现代联机合作战役或创意工坊功能。地图编辑选项只在玩家已打开编辑器时问。'),
    _source('TOWN', 'Firefly 原版 HD 手册 §2.7–§2.9：开局、住房和撤销',
            MANUAL, 'official_manual',
            '先有要塞和粮仓才开放普通建设|篝火旁有可用人口|住房扩大容量、需供食物|刚放置建筑时可撤销',
            '题面状态保证相应建筑已开放、地点合法、所需人口和木材可用；不比较固定数量。'),
    _source('FOOD', 'Firefly 原版 HD 手册 §4.2–§4.3、§8.2：绿洲和食物链',
            MANUAL, 'official_manual',
            '绿洲上可放果园、奶牛场、麦田、酒花田|小麦入磨坊成为面粉，面包房用面粉|粮仓含苹果、奶酪、面包等食物',
            '只取游戏货物和原版生产关系，不用可变工期、成本或真实生产工艺。'),
    _source('STOCK', 'Firefly 原版 HD 手册 §4.1、§4.2、§8.4：堆料场与石料',
            MANUAL, 'official_manual',
            '资源进堆料场、边上才能添堆料格|采石场要有砂岩|拴牛桩的牛把石料运回|木材由伐木屋生产',
            '资源题只取游戏内的建筑格、可见货物和运转反馈。'),
    _source('POP', 'Firefly 原版 HD 手册 §3.1–§3.3、§4.5：税档、配给、粮仓',
            MANUAL, 'official_manual',
            '食品种类和配给影响民心|顾问报告列各项民心因素|要塞税档可增加金币或花金币发补贴|粮仓可看数量与预计用量',
            '不把游戏数值当现实治理建议。食物、金币和平衡因素按已知存量观察。'),
    _source('ALE', 'Firefly 原版 HD 手册 §3.6–§3.7、§8.4：酒馆覆盖与花园',
            MANUAL, 'official_manual',
            '酒花经酿酒坊成麦酒，酒馆从堆料场取酒|酒馆面板显示存量与覆盖|花园是可摆的景物，也会改变居民与工人的游戏反馈',
            '没有把未供应的酒馆算在运转中，不采用作者手册之间的数值差异。'),
    _source('MARKET', 'Firefly 原版 HD 手册 §4.6：市场买卖',
            MANUAL, 'official_manual',
            '市场可手动买卖食物与资源|受关卡中商品可用性限制|市场有价格表',
            '题面注明已开放的对应商品与购买条件。只问游戏菜单操作，不加入后续版本的自动交易。'),
    _source('LAYOUT', 'Firefly 原版 HD 手册 §2.1、§2.6、§2.9、§8.4：视图与城内建筑',
            MANUAL, 'official_manual',
            '小地图可看地图和当前视野|要塞周围可放城墙、住宅、工坊与景物|支持撤销最近一项建筑',
            '在自由建设或普通建设模式下只问游戏布局、外形与界面回读；不描述实战攻防。'),
    _source('BRUSH', 'Stronghold Crusader 原版地图编辑实录：绿洲和资源笔刷',
            'https://www.youtube.com/watch?v=OztSW76M624', 'firsthand_gameplay_reference',
            '实录目录标出绿洲地形、资源与树木布局|和 Firefly 手册的原版地图编辑器对应',
            '只确认原版编辑器可以放置地形和资源。帖子标注的时间索引只校对主题，不复述编辑技巧。'),
]


def _slot(number, topic, purpose, cases):
    variants = []
    for index, (scene, text, references, choices) in enumerate(cases):
        offset = (number + index - 1) % len(choices)
        options = choices[offset:] + choices[:offset]
        variants.append({
            'key': ('V1', 'ALT1', 'ALT2')[index],
            'scene': scene,
            'text': text,
            'source_ids': ['CRUS254_' + key for key in references.split()],
            'modes': [],
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'options': [
                {'id': identifier, 'label': label, 'signal': SIGNALS.get(signal, signal)}
                for identifier, (label, signal) in zip('ABCD', options)
            ],
            'design_purpose': purpose,
            'interpretation_boundary': '按自己玩过的 HD 局回答。只描述当时的经营取舍和游戏内反馈。',
        })
    return {'number': number, 'scene': topic, 'variants': variants}


QUESTIONS = [
    _slot(1, '绿洲只够一块时', '区分眼前补食物、拉长供给链与增加食物品类。', (
        ('第一片绿洲', '粮仓刚放好，绿洲只够先放一个农场。现有粮食能撑一阵，手头有木有工人。你想先种什么？', 'FOOD TOWN', (
            ('先放果园，让粮仓早一点收进苹果', 'stated_objective_progress'),
            ('先种麦子，给磨坊和面包房留出后路', 'y'),
        )),
        ('粮仓里已经有面包', '粮仓里主要是面包。你还有一块能放农场的绿洲。果园和另一块麦田都能建，先放哪一个？', 'FOOD POP', (
            ('放果园，让居民除了面包还能吃到苹果', 'g'),
            ('种麦子，把已经转起来的面包线再做大一点', 'y'),
        )),
        ('苹果够吃后', '果园供得上口粮。绿洲余地只够奶牛场或麦田，你这块地先给谁？', 'FOOD', (
            ('给奶牛场，等奶酪成为第二种食物', 'g'),
            ('留给麦田，开始做以后的面包供应', 'y'),
        )),
    )),
    _slot(2, '面包线哪一段值得动', '区分看生产状态、尝试改一处与按上游下游排建设。', (
        ('小麦有，磨坊没建', '堆料场已经堆起小麦。磨坊还没盖，但手里的木材和人手都够。你先做什么？', 'FOOD STOCK', (
            ('先盖磨坊，让这批小麦开始变成面粉', 'y'),
            ('先看堆料场和粮仓，确认这局哪种食物真缺', 'production_state_review'),
        )),
        ('面粉等得太久', '磨坊一直有人送面粉，粮仓的面包却长得慢。还有工人和木料。你会先做什么？', 'FOOD STOCK', (
            ('添一间面包房，看看面粉能不能更快用掉', 'f'),
            ('先看现有面包房有没有开工、哪里等得最久', 'production_state_review'),
        )),
        ('麦穗暂时还没进仓', '面包房和磨坊都有人，但堆料场里一时没小麦。旁边还有能种麦的绿洲。你先做什么？', 'FOOD STOCK', (
            ('先在绿洲再补一块麦田，把上游补起来', 'y'),
            ('跟看这批麦从田里进仓的过程，再决定建不建', 'simulation_process_observation'),
        )),
    )),
    _slot(3, '第一批木头怎么用', '比较住处、供给和给后续扩建留空间。', (
        ('篝火旁的人与新住房', '要塞和粮仓都已放好。民心稳，住房快满，手里这点木头想先盖住房还是多开一个果园？', 'TOWN FOOD POP', (
            ('先盖住房，让更多人能来干活', 'g'),
            ('先开果园，等粮仓更安稳了再扩人口', 'y'),
        )),
        ('木头进仓的速度', '木头紧，林边能再放伐木屋，手里的木头也够先盖一栋已选好位置的住房。你先建哪栋？', 'STOCK TOWN', (
            ('先添伐木屋，让后面几栋都有木头用', 'y'),
            ('把已经想好的住房建上，让这片先成形', 'construction_action_plan'),
        )),
        ('堆料场边仅剩一空位', '堆料场有一边还空着。住处也能放在这里，但这格占了就少一处扩仓位置。你怎么摆？', 'STOCK LAYOUT', (
            ('把空格留给以后添堆料场，住房放别处', 'construction_action_plan'),
            ('住房贴着这边摆，按自己想好的居民区来', 'a'),
        )),
    )),
    _slot(4, '石头采到了却没进仓', '分辨检查运输、消耗、外购与扩大产出。', (
        ('采石场边已经堆石', '采石场边堆好了石头，堆料场却没进多少。你还有木头能添拴牛桩。先干什么？', 'STOCK', (
            ('添一处拴牛桩，让牛多跑一趟运石', 'y'),
            ('先跟着现有的牛看一遍，找石料卡在哪', 'simulation_process_observation'),
        )),
        ('想补的那段还差一点石料', '缺一批石头才能接着修城。采石场和牛都在工作，市场也能买石头。你会怎么等下一批？', 'STOCK MARKET', (
            ('现在买一批，把这段建完', 'stated_objective_progress'),
            ('让牛继续运石，等料齐再把工程接上', 'construction_action_plan'),
        )),
        ('采石场开起来之前', '砂岩地能放采石场，堆料场也有空。材料够开采和运送。你会先做什么？', 'STOCK HD', (
            ('先确认牛和堆料场怎么接，再放两栋建筑', 'construction_action_plan'),
            ('先建采石场，然后看石头从哪一侧运出来', 'f'),
        )),
    )),
    _slot(5, '税率和配给怎么调', '比较先救民心、调整开销和按顾问报告判断。', (
        ('民心下降但是食物有余', '税档刚调高，民心往下走，粮仓还有余粮。你想先动哪一项？', 'POP', (
            ('先降税，减掉这项民心负担', 'management_status_review'),
            ('暂时加大配给，先保住眼下的金币收入', 'y'),
        )),
        ('金币也快不够', '金币少了，民心还稳，食物能维持正常配给。市场也能卖掉多出来的木头。你先做什么？', 'POP MARKET STOCK', (
            ('卖余木回一点金币，先不动税档', 'compare_management_options'),
            ('小调一档税，看新收入和民心怎么变', 'f'),
        )),
        ('看来人还是看顾问', '城里有空住处，可篝火边没见多少新人。手头能发一档金币补贴，也能查看民心报告。先做什么？', 'POP TOWN', (
            ('翻顾问报告，找是哪一项拖了民心', 'management_status_review'),
            ('先试一档补贴，看看篝火边会不会来人', 'f'),
        )),
    )),
    _slot(6, '酒馆还要不要扩', '分辨补供应、扩大覆盖和留意建筑布置。', (
        ('有酒的人不够多', '城里人多了，酒馆的覆盖降了。堆料场有酒，手边也能再建一间。你会先做什么？', 'ALE', (
            ('开第二间酒馆，把这批酒供应给更多人', 'g'),
            ('先看酒馆面板，确认酒够不够持续供应', 'management_status_review'),
        )),
        ('酒馆挂着却没酒', '酒馆有人上班，却一直没酒。绿洲还能种酒花，市场也可以买酒。你先选哪边？', 'ALE FOOD MARKET', (
            ('先买一批酒，让已有酒馆尽快用起来', 'stated_objective_progress'),
            ('把酒花田和酿酒坊补好，后面自己供应', 'y'),
        )),
        ('酒馆摆在哪一侧', '你刚打算开第一间酒馆。堆料场旁有地方，住宅旁也能放。你会把它放哪？', 'ALE LAYOUT', (
            ('放堆料场旁，让来回取酒的路短一点', 'y'),
            ('排进住宅那一侧，按自己喜欢的城内样子布置', 'a'),
        )),
    )),
    _slot(7, '市场买现成还是等产出', '比较补当前缺口、保持储备和投入自给。', (
        ('木头不够下一栋', '你已开了市场，钱够买木头，伐木屋也在一点点送。下一栋建筑就差一点木。你怎么做？', 'MARKET STOCK', (
            ('从市场补木材，先把选好的建筑落下去', 'stated_objective_progress'),
            ('等自己的木头到手，把金币留给后面', 'g'),
        )),
        ('粮仓见底之前', '粮仓剩得不多，果园还在产，市场上也有可买的苹果。手头的钱能买一批。你会怎么选？', 'MARKET FOOD POP', (
            ('先买苹果，继续按现有配给发粮', 'stated_objective_progress'),
            ('先把配给调低，等果园这批苹果进仓', 'f'),
        )),
        ('堆料多得占地方', '堆料场里有一批暂时用不到的石料。市场能卖，旁边也有可再添的堆料格。你想先做什么？', 'MARKET STOCK', (
            ('卖掉一批，把多出来的石头换成金钱', 'compare_management_options'),
            ('扩一格堆料场，把石头留给以后建城', 'construction_action_plan'),
        )),
    )),
    _slot(8, '城里有一块空地', '比较创造布局、规划空间或保留眼前建造进展。', (
        ('城堡建造没有时间限制', '自由建造里，粮食和木头都稳。要塞旁有一块空地，城墙轮廓和花园都还能补。你先做哪件？', 'MODES LAYOUT ALE', (
            ('先把石墙画出自己想要的外圈轮廓', 'construction_action_plan'),
            ('先摆一小片花园，看放在要塞旁是什么样', 'a'),
        )),
        ('刚放的住房占了空地', '你刚放下一栋住房，才发现它占了自己想留作空院的地方。撤销还可用。你会怎么选？', 'TOWN LAYOUT', (
            ('撤销这栋，换个位置留出院子', 'a'),
            ('就保留这栋，把扩建按现在的样子接下去', 'stated_objective_progress'),
        )),
        ('开新图还没落要塞', '新图允许自己放要塞。你能看见绿洲、树林和开阔的空地。决定位置前，你会先做什么？', 'TOWN LAYOUT HD', (
            ('看小地图，找往绿洲和树林都方便的地方', 'navigation_information_review'),
            ('先挑一片开阔地，想着城的外形从哪展开', 'a'),
        )),
    )),
    _slot(9, '粮食是不是越堆越多', '区分通过读数判断、观察工人运行和为下阶段留资源。', (
        ('加完配给回看粮仓', '回想一次你调过配给。过了一会儿，你主要是怎么确认城里运行得怎么样的？', 'POP FOOD', (
            ('点开粮仓，看食物存量和还能撑多久', 'management_status_review'),
            ('先看送粮的人进进出出，想知道供上来没有', 'simulation_process_observation'),
        )),
        ('新修了第二座粮仓', '回想原粮仓旁新添了一座时，你自己最在意哪一件事？', 'FOOD TOWN', (
            ('看粮食是不是真能多装一些，再定下次要不要扩', 'f'),
            ('让这周边的建筑保持自己想好的形状', 'a'),
        )),
        ('第一批面包进来', '回想第一批面包送进粮仓。你那时最愿意多看一点什么？', 'FOOD STOCK', (
            ('看小麦、磨坊、面包房一段一段转起来', 'simulation_process_observation'),
            ('点开粮仓，确认多的这份面包能撑多久', 'production_state_review'),
        )),
    )),
    _slot(10, '城堡摆出了什么样', '比较美观表达、运行秩序和回到熟悉城镇的动机。', (
        ('石墙终于围出外形', '回想自己补过城墙外圈的一局。哪件事更像你曾反复做过的？', 'LAYOUT HD', (
            ('缩小画面反复看外形，想摆得顺眼一些', 'a'),
            ('先留出下一块原料区的位置，再把城墙接完', 'construction_action_plan'),
        )),
        ('花园放好以后', '回想你在城里摆好一处花园后，为什么还愿意在附近停一会儿？', 'ALE LAYOUT', (
            ('喜欢要塞里有一块自己摆出来的景色', 'a'),
            ('想看来往的居民会不会在花园边停下来', 'simulation_process_observation'),
        )),
        ('又打开一座旧城', '回想你打开以前保留的一局。你回到旧城时更愿意做哪件事？', 'MODES HD PC', (
            ('就看看熟悉的粮仓、房子和城墙怎么转', 'h'),
            ('接着把还没盖完整的区域做出来', 'g'),
        )),
    )),
    _slot(11, '自己定一张沙漠图', '分辨造景、资源规则尝试和基于现成场地的对照。', (
        ('编辑器画第一块地方', '回想你用老版地图编辑器开新图。你真正先调整的是什么？', 'MODES BRUSH PC', (
            ('绿洲的位置和轮廓，想先把画面布出来', 'a'),
            ('树林、砂岩和起始要塞的位置，想试下资源分布', 'i'),
        )),
        ('已保存自制图重开', '回想你打开一张自己存过的图再次游玩。后来哪件事让你愿意再改一次？', 'MODES BRUSH', (
            ('草地和沙地之间的过渡看着还不顺', 'a'),
            ('开局跑了一遍，想补出不同的资源取舍', 'f'),
        )),
        ('只玩过内置的自定义对局', '回想挑一张官方地图开自定义对局时。你把什么当成选图的主要理由？', 'MODES HD', (
            ('选陌生地图，看看绿洲和石料会放在哪里', 'w'),
            ('选记得的地图，再试一次自己已经有想法的城', 't'),
        )),
    )),
    _slot(12, '一局结束还想去哪里', '区分接着通关、尝试不同地图和自在地继续布置。', (
        ('十字军路线下一关', '回想打完十字军路线一关、又还有时间的那次。你后来更想做什么？', 'MODES HD PC', (
            ('开下一关，把这条路线继续往下走', 'g'),
            ('换到自由建造，把刚想到的要塞形状摆出来', 'a'),
        )),
        ('历史战役和自定义地图', '回想从一关历史战役回到主菜单的时候。你接下来玩了哪一类？', 'MODES HD', (
            ('接着看历史战役下一段怎样交代新局面', 's'),
            ('挑张新的自定义地图，试它对开局的影响', 'w'),
        )),
        ('无任务的造城时间', '回想你在自由建造里住处和粮食都稳的那一阵。你后来把时间用在哪？', 'MODES FOOD LAYOUT', (
            ('继续把磨坊、面包房这条线调得好用一点', 'y'),
            ('留在城里摆了几处装饰，慢慢看它们合不合适', 'a'),
        )),
    )),
]


PACKS = [pack(
    'crusaderhdpc254', '要塞：十字军东征 高清版', ['steam-40970'],
    'Steam Windows 经典 Stronghold Crusader HD：经营、自由建造、地图与常规战役', QUESTIONS,
    notes=(
        '题包对应 App 40970 的普通 Crusader HD。Extreme、Crusader II 和 2025 Definitive Edition 分别属于其他体验。',
        '未玩过自由建造或编辑器时可换成常规经营或选图情境。',
    ),
)]
PACKS[0]['author_review'] = 'source_checked_and_editorially_revised'
