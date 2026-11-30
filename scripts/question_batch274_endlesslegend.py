"""Endless Legend questionnaire for the Windows Steam base game."""

from question_authoring import SIGNALS, pack


PREFIX = 'EL289130'


def reference(key, title, url, kind, supports, limits):
    return {
        'id': f'{PREFIX}_{key}', 'title': title, 'url': url,
        'kind': kind, 'checked_at': '2026-12-01', 'supports': supports, 'limits': limits,
    }


SOURCES = [
    reference('STEAM', 'Amplitude：Steam 简体中文原版本体说明',
              'https://store.steampowered.com/app/289130/ENDLESS_Legend/?l=schinese', 'developer',
              ['App 289130 原版、正式中文、奥里加冬季', '探索遗迹、建设城市、同化村落和任命总督'],
              '使用本体默认规则，排除续作和扩展派系。'),
    reference('BUILD', 'SteamDB：Windows 正式构建 26296949',
              'https://steamdb.info/patchnotes/26296949/', 'store_build_history',
              ['2026-11-16 公开推送的 64 位 Windows 构建'], '厂商未发布此构建的玩法更新说明，不推定新规则。'),
    reference('MANUAL', 'Amplitude：PC 原版操作手册',
              'https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/289130/manuals/User%27sManual.pdf?t=1780670351',
              'developer', ['区域一城、地格、城市产出和工程队列', '星尘支付、英雄总督、冬季预警及效果',
                            '帝国计划、科技纪元、贸易路线、外交和村庄任务'],
              '只取原版长期可用的界面与规则，避开军事操作及旧版数值。'),
    reference('CN', 'Windows 中文实玩：派系和星尘的常见简体称呼',
              'https://www.sohu.com/a/421078419_120099891', 'firsthand_gameplay',
              ['荒野行者 Wild Walkers、破碎领主 Broken Lords、游牧氏族 Roving Clans', 'Dust 星尘和 Auriga'],
              '同名 PC 本体用于核对中文术语，具体规则以 Steam 手册和原版实玩为准。'),
    reference('WALKERS', 'Amplitude：荒野行者原版派系介绍',
              'https://www.youtube.com/watch?v=_8QTPltwi1s', 'developer',
              ['荒野行者、森林与活体高塔的背景'], '用于同一派系的背景和画面。'),
    reference('LORDS', 'Amplitude：破碎领主原版派系介绍',
              'https://www.youtube.com/watch?v=jasxikI9G-I', 'developer',
              ['破碎领主的盔甲、星尘和世界背景'], '仅用作人物背景和美术佐证。'),
    reference('CLANS', 'Amplitude：游牧氏族原版派系介绍',
              'https://www.youtube.com/watch?v=t7a74FezwzA', 'developer',
              ['游牧氏族的贸易及移动聚落'], '仅使用派系角色和游戏中的城市行为。'),
    reference('WQUEST', 'Gamepressure 原版实玩：荒野行者派系任务',
              'https://www.gamepressure.com/endlesslegend/wild-walkers/z6695b', 'firsthand_gameplay',
              ['工程队列、探索废墟和结识 Zaltana', 'The Keystone 的经济与人口四级计划和末章建筑'],
              '只引用非战斗任务和建筑。Ogmakwan 以同一名称的任务奖励记录交叉核对。'),
    reference('BQUEST', 'Gamepressure 原版实玩：破碎领主派系任务',
              'https://www.gamepressure.com/endlesslegend/broken-lords/z7695c', 'firsthand_gameplay',
              ['星尘打开任务遗迹门、Martin de Ildan de Suluzzo 可任总督、分支任务与城市发展'],
              '不采用战斗流程、具体配装或早期构建数值。'),
    reference('RQUEST', 'Gamepressure 原版实玩：游牧氏族派系任务',
              'https://www.gamepressure.com/endlesslegend/roving-clans/z56960', 'firsthand_gameplay',
              ['遗迹任务得到 Roads of Dust、邀请荒野行者英雄任总督的分支、在所辖城市建 High Towers'],
              '有其他剧情分支；题面明确只问实际走到这条线的玩家。'),
    reference('TECH', 'Amplitude 社区亲测：派系任务科技与奇观',
              'https://community.amplitude-studios.com/amplitude-studios/endless-legend/forums/9-tips-tricks/threads/3803-faction-quest-legendary-deed-tech-rewards',
              'firsthand_gameplay', ['Ogmakwan 是荒野行者任务建筑；游牧氏族的贸易建筑', '完成派系主线后可建地心神殿以达成奇观胜利'],
              '与原版手册的任务胜利交叉核对，只使用不依赖 DLC 的内容。'),
    reference('UIZH', '中文玩家实录：节奏、城市与区域面板的译名',
              'https://www.bilibili.com/video/BV1Sg411L7bv/', 'firsthand_gameplay',
              ['原作简体界面，城市地格、冬季、科技和区域页面'], '只使用本体共有规则，忽略实录中的扩展附加项。'),
    reference('ROADS', '中文原版成就实测：通行权、贸易路线和派系任务',
              'https://www.bilibili.com/read/cv37893799/', 'firsthand_gameplay',
              ['帝国公路与通行权、游牧城市赛斯基、星尘、满意度与原版派系任务'],
              '仅采用本体对应的术语，不采用标注为守护者等 DLC 的任务。'),
]


SLOTS = [
    ('新一局在奥里加选谁', '区分兴趣来自派系规则、派系故事，还是熟悉的城市节奏。', [
        ('开新局时，你想在森林里建荒野行者的城市，还是试破碎领主用星尘添人口的玩法？',
         'MANUAL CN WALKERS LORDS', [('选荒野行者，想看森林里的城市能长到什么样', 'g'),
                                    ('选破碎领主，想试试不靠粮食添人口会怎样', 't')]),
        ('上次用荒野行者造完高塔。重开时，你会继续看他们的故事，还是选能搬城的游牧氏族？',
         'MANUAL CN WALKERS CLANS WQUEST', [('重选荒野行者，想把第一次漏看的章节补上', 'c'),
                                           ('换游牧氏族，想看看城市搬家后会怎样', 'w')]),
        ('你记住了破碎领主的盔甲，也留意到游牧氏族的市场。下一局想从谁的开场开始？',
         'MANUAL CN LORDS CLANS', [('从破碎领主开始，想知道盔甲里的人为何依赖星尘', 's'),
                                  ('从游牧氏族开始，想先摸清这个现成的市场', 'k')]),
    ]),
    ('第一座城市落在哪里', '区分看当前地格、追更想要的地貌和放弃这一回合继续查看其他区域。', [
        ('荒野行者开局，眼前地格靠森林，几步外还有一处高产地格。你会先落城，还是再看一眼？',
         'MANUAL WALKERS UIZH', [('先在森林旁建城，想尽快开始森林建设', 'q'),
                                 ('再走几格看产出，想把这个区域的地格对一遍', 'p')]),
        ('破碎领主找到两处能建城的地格。一处粮食多，一处星尘多但工业少，你要在哪儿落城？',
         'MANUAL CN LORDS', [('选星尘地格，正好能靠它添人手', 'b'),
                            ('继续找一格工业够用的，宁愿晚一回合建城', 'p')]),
        ('一片区域只能有一座城。这里有待开发的奢侈品，隔壁也还有空区域。第二座城你想放在哪？',
         'MANUAL STEAM UIZH', [('落在眼前这片区，想以后把奢侈品产出来', 'g'),
                               ('先去隔壁看看，想弄清另一片区都有什么', 'w')]),
    ]),
    ('城市里的工人和队列', '区分先稳定增长、把眼前项目做完或花虚构资源缩短回合。', [
        ('荒野行者的城市刚添一人口，研究和工业都能分人。你把新工人挪到哪列？',
         'MANUAL WALKERS UIZH', [('挪到工业，把已排的城市项目做完', 'q'),
                                 ('挪到科技，让研究的进度也往前走', 'k')]),
        ('城里一个项目快做完了，星尘也够买断。你会现在花星尘，还是再等几回合？',
         'MANUAL CN', [('买断，想把这个位置空出来排下一项', 'q'),
                        ('等自然做完，星尘有别处更想留着', 'b')]),
        ('新城区能往资源地摆，也能贴着原有城区修。你更愿意先预览哪一块？',
         'MANUAL UIZH', [('点资源那一块，想看看会多多少产出', 'g'),
                         ('点紧挨城区的格子，想把城里的布局先接好', 'p')]),
    ]),
    ('荒野行者的活体高塔', '区分看探索故事、为章节目标调整帝国计划和决定施工先后。', [
        ('荒野行者主线要查看一处遗迹，首都的建设也还要几个回合。你现在会先理哪件事？',
         'MANUAL WALKERS WQUEST', [('先去遗迹，想知道森林里的旧事', 's'),
                                   ('先排首都项目，安排好再回来接主线', 'p')]),
        ('荒野行者的高塔章节要把帝国计划的经济与人口提到四级。新一轮计划到了，你打算怎么花影响力？',
         'WQUEST TECH MANUAL', [('给经济和人口点到四级，想把这章故事接下去', 's'),
                                ('继续分给原先常用的计划，把高塔章节留到下次', 'g')]),
        ('荒野行者末章已解锁活体高塔。你会把高塔排到第一项，还是先做完首都正在建的项目？',
         'TECH WQUEST WALKERS', [('先把高塔提上来，想早点看到这段故事的结果', 's'),
                                 ('先建完首都手上的项目，之前的安排已经有用', 'h')]),
    ]),
    ('破碎领主手里的星尘', '区分用星尘发展城市、投资角色或接着追星尘遗迹。', [
        ('破碎领主的遗迹门等星尘才能开，手里的星尘也够添一位居民。你准备先留给哪边？',
         'BQUEST MANUAL LORDS', [('留给遗迹的门，想把主线里这件事弄明白', 's'),
                                 ('先添居民，想让一座城多一个做事的位置', 'g')]),
        ('破碎领主有两座城都能花星尘买人口。你会点老城，还是让人口少的新城先多一位？',
         'MANUAL CN LORDS', [('给老城，把手头排好的活做得更快', 'q'),
                            ('给新城，多一个人帮它慢慢把产出拉起来', 'g')]),
        ('破碎领主刚迎来马丁。城里也能继续沿用旧总督，你会把马丁先派到城里吗？',
         'BQUEST MANUAL', [('让马丁接任，想按派系任务看看他的后续', 's'),
                           ('暂时保留总督，先等这一轮建设忙完', 'b')]),
    ]),
    ('游牧氏族的搬城和贸易', '区分稳定发展、尝试迁城和用角色完成商人路线。', [
        ('游牧氏族能让赛斯基带着城搬家。这里产出还行，隔壁的空区域也不错。你搬吗？',
         'MANUAL CLANS ROADS', [('搬过去，想看看这座城换一片地格会怎样', 't'),
                               ('留原地，这座城目前发展的样子正合我意', 'h')]),
        ('游牧氏族开局就能用市场。眼下星尘够买一份资源，也可以存着等英雄，你先做哪个？',
         'MANUAL CLANS RQUEST', [('先买资源，正好补一项马上要做的工程', 'g'),
                                 ('留到有想雇的英雄再花，想给城市找个好总督', 'b')]),
        ('如果游牧氏族这章要求请一位荒野行者当总督来建高塔，你会换下现在的总督吗？',
         'RQUEST MANUAL CN', [('换，请这位总督把任务的高塔建起来', 's'),
                              ('先不换，想保留现在的城市发展安排', 'h')]),
    ]),
    ('第一场冬天怎么过', '区分读提示、应对当下城内变化与继续等原项目完成。', [
        ('奥里加进了冬季，提示说粮食产出会降。城里的工人先回粮食那列，还是继续做原来的活？',
         'MANUAL UIZH STEAM', [('把几个人调回粮食，想先把这几回合撑过去', 'b'),
                               ('保留原安排，把队列里快收尾的项目做完', 'q')]),
        ('领到冬季通知时，你通常先点开看这一冬的效果，还是先看城市面板掉了多少产出？',
         'MANUAL STEAM', [('先读通知，想知道不同地方会受什么影响', 'p'),
                          ('直接看城市，先管我手上这几座的变化', 'g')]),
        ('冬天里城市面板的产出变了，奢侈品也够开一次短期增益。你会现在用，还是留到下一轮？',
         'MANUAL STEAM UIZH', [('现在用，正想看看冬季的城市能做到什么', 't'),
                               ('留到要集中做项目时，再开这份效果', 'b')]),
    ]),
    ('村落委托和外交窗口', '区分接谈判任务、花星尘换时间和保留影响力给别处。', [
        ('同一村落能谈出一项任务，也能直接付星尘平定。你走的是哪个选项？',
         'MANUAL STEAM UIZH', [('先谈村里的事，想亲自把它交代的任务做完', 'o'),
                               ('用星尘解决，城里的安排还等着这个村落', 'q')]),
        ('自己区域的村落已经平定。同化要花影响力，帝国计划也快来了。你先给哪边留点数？',
         'MANUAL STEAM UIZH', [('先花在同化，想让这个小派系加入城里', 'o'),
                               ('留给帝国计划，想先把这几个方向安排妥', 'p')]),
        ('游牧氏族刚签下和平协议，又能谈贸易或研究协议。这一回合只打算提一项，你先提什么？',
         'MANUAL CLANS CN', [('先谈贸易，想接上双方的城市收入', 'g'),
                             ('先谈研究，想一起把科技进度往前推', 'k')]),
    ]),
    ('研究盘上排下一项', '区分赶在下一纪元前开通道路、取稀有资源和按现有进度研究。', [
        ('到第二纪元，帝国公路已经可研究。同一轮还有一项想开的资源科技，你先排哪个？',
         'MANUAL ROADS', [('先点帝国公路，想让两座相邻城市接起贸易路线', 'g'),
                          ('先开资源科技，想知道这片区域能产出什么', 'k')]),
        ('看研究盘时，还有一个早期项目没做，也能把更后面的科技排进队列。你常怎么排？',
         'MANUAL UIZH', [('先补早期项目，想把现在的城需要的功能开齐', 'c'),
                         ('排新纪元的项目，想早点看到下一套选择', 'w')]),
        ('建“通行权”能把相邻的城接起来。你通常会先排它，还是让本来在造的项目继续？',
         'MANUAL ROADS', [('先排通行权，想看看这条新贸易路线能带来什么', 'g'),
                          ('先做完旧项目，继续按开局定下的节奏走', 'h')]),
    ]),
    ('英雄坐到总督席之后', '区分留住熟悉的人、让派系任务继续和查看总督技能成长。', [
        ('荒野行者接到 Zaltana 后，首都有位早就上任的总督。你想先让谁坐在这座城里？',
         'WQUEST MANUAL WALKERS', [('调 Zaltana 来，想跟着他的任务和工程往下看', 's'),
                                   ('留老总督，把首都眼前这一轮的工程接着做', 'h')]),
        ('新英雄刚从市场雇来，现任总督也还有技能点可用。你会先开谁的技能树？',
         'MANUAL UIZH CLANS', [('先看新人，想知道这位总督能管出什么样的城市', 'w'),
                               ('先点现任，这城的部分产出还等着他提升', 'g')]),
        ('城里想把产出提上去。你更常是回看总督的城建技能，还是先打开工人分配和工程队列？',
         'MANUAL UIZH', [('先开总督页，把技能照自己的用法配下去', 't'),
                         ('先对一遍人手和队列，弄清眼前缺的是哪一项', 'p')]),
    ]),
    ('任务收尾和下一局', '区分继续冲奇观、想补故事与愿意从另一派系重新看世界。', [
        ('派系主线走完后能建地心神殿冲奇观胜利。你会把这局接到奇观完成，还是去开另一派系？',
         'MANUAL TECH', [('接着建，想亲手把这个派系的结局收好', 'c'),
                         ('另开一局，想从另一群人的开场再看奥里加', 's')]),
        ('回想游牧氏族的商人任务，你最想回看发现遗迹的开头，还是请荒野行者总督盖高塔的那段？',
         'RQUEST MANUAL CLANS', [('想回到遗迹，重新读最初提到的旧故事', 's'),
                                ('想回去安顿总督，喜欢把任务要求落实成一座楼', 'g')]),
        ('破碎领主的星尘遗迹已经查过。再打开存档时，你是想回看任务日志，还是新开一局体验游牧迁城？',
         'BQUEST MANUAL CLANS', [('回旧档翻日志，想把其中几个名字和来历串起来', 'p'),
                                ('开游牧氏族，想故意换一种城市规则开局', 't')]),
    ]),
    ('记得奥里加的哪个样子', '区分回味季节画面、人们怎样生活与看自己实际做出的城市。', [
        ('重看奥里加的截图，你更想留下一张荒野行者的森林城，还是第一场冬季里变白的地图？',
         'WALKERS MANUAL STEAM', [('留下森林城，想记住那座城是怎么一点点接起来的', 'g'),
                                 ('留下冬天，整片地图在一个回合变了样最难忘', 'a')]),
        ('看完破碎领主的开场，再回想游牧氏族的驮城。给朋友看一段，你更愿意挑哪边？',
         'LORDS CLANS CN', [('挑破碎领主，想讲讲他们为什么活在盔甲里', 's'),
                           ('挑游牧氏族，想先看城被驮起来的那一幕', 'a')]),
        ('回旧档时，你想多看一眼挨过冬天的城市，还是这个区域里刚谈妥委托的小村落？',
         'MANUAL STEAM UIZH', [('看挨过冬天的城，想看那里一回合一回合变成了什么样', 'h'),
                               ('去看看村落，记得他们当时为什么愿意跟我们谈', 'o')]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (key, (prompt, references, choices)) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows, strict=True)):
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': key,
            'text': prompt,
            'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{source_key}' for source_key in references.split()],
            'modes': [],
            'options': [
                {'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                for letter, (label, signal) in zip('ABCD', ordered)
            ],
            'design_purpose': purpose,
            'interpretation_boundary': '依照 Steam《无尽帝国》原作本体所玩到的派系和回合作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.endless-legend-auriga-pc', '无尽帝国', ['steam-289130'],
    'Steam Windows 原版，本体派系与奥里加地图',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=(
        'Steam App 289130，Windows 公开构建 26296949，2026-11-16 推送。原版发布于 2014-09-18，现支持简体中文。',
        '采用本体的荒野行者、破碎领主和游牧氏族；不使用续作、社区平衡补丁、扩展派系及守护者等 DLC 独有玩法。',
        '个别任务专名缺少可交叉核对的简体界面图，题面沿用易辨识的中文音译或功能描述。',
    ),
)]
