"""Questionnaire for the Windows Steam base campaign of Thrones of Britannia."""

from question_authoring import SIGNALS, pack


PREFIX = 'TOB712100'
MANUAL = 'https://www.feralinteractive.com/CN/manuals/thronesofbritanniatw/latest/steam/'
ACADEMY = 'https://academy.totalwar.com/thrones-of-britannia/'


def reference(key, title, url, kind, supports, limits):
    return {
        'id': f'{PREFIX}_{key}', 'title': title, 'url': url,
        'kind': kind, 'checked_at': '2026-12-01', 'supports': supports, 'limits': limits,
    }


SOURCES = [
    reference('STEAM', 'SEGA：简体中文 Steam 商店与本体介绍',
              'https://store.steampowered.com/app/712100/?l=schinese', 'developer',
              ['Windows 本体、878 年开场、五种文化与十派系、王国及声望路线'],
              '游戏范围是正式发布的独立本体战役。'),
    reference('BUILD', 'SteamDB：Windows 正式发行库',
              'https://steamdb.info/app/712100/depots/', 'store_build_history',
              ['Windows 公共构建 11631387，2023-07-05，官方简体中文资料库'],
              '仅用于界定版本。'),
    reference('MANUAL', 'Feral：同作中文战役手册',
              MANUAL, 'developer',
              ['新战役徽号、目标、科技、财政、地图标记、顾问、城镇分级、随从、和平贸易'],
              '只使用共享的战役内容与菜单，排除 Mac 专有界面。'),
    reference('STATES', 'Creative Assembly：Steel & Statecraft 更新介绍',
              'https://store.steampowered.com/app/712100/A_Total_War_Saga_THRONES_OF_BRITANNIA/?curator_clanid=28424388&l=romanian',
              'developer', ['独立政治难度、庄园改版与按经历生成人物特性'],
              '采用正式更新后的常驻规则。'),
    reference('ALLEGIANCE', 'Creative Assembly：效忠度更新公告与界面演示',
              'https://www.youtube.com/watch?v=ug9EAEX3Qrs', 'developer',
              ['效忠度、派系法令、行省及人物显示'],
              '采用其免费本体特性。'),
    reference('ESTATE', 'PC 正式版截图实录：萨默塞特庄园账目',
              'https://steamcommunity.com/app/712100/discussions/0/801216867997853476/', 'firsthand_gameplay',
              ['萨默塞特的牧场和小修道院、三类庄园、比奥赫特里克、分封和收回、庄园面板'],
              '使用图文实盘中的人物与类型；不在题中固定数值。'),
    reference('MIDE', 'PC 正式版实录：米德高十字架和泰尔蒂乌节庆法令',
              'https://steamcommunity.com/app/712100/discussions/0/801216867998014768/', 'firsthand_gameplay',
              ['高十字架生产声望、教会收入及秩序；节庆法令有秩序及外交选项；并入可提案'],
              '以正式版更新后的当前效果为准。'),
    reference('LEGIT', 'PC 实玩记录：米德正统性与法令选择',
              'https://steamcommunity.com/sharedfiles/filedetails/?id=2058888973', 'firsthand_gameplay',
              ['节庆消耗正统性，外交合并与其他用法竞争同一数值'],
              '以该局的外交按钮和现有法令为准，不断言成功结果。'),
    reference('GOV', 'Creative Assembly：人才、经济、科技和派系 Academy',
              ACADEMY, 'developer',
              ['总督可选粮食和收入发展；科技分支；萨克逊附庸贡金；瑟肯命运之石'],
              '仅提取正式更新未移除的事实。'),
    reference('FACTIONS', 'Creative Assembly：十个派系的官方介绍',
              'https://academy.totalwar.com/the-factions-of-thrones/', 'developer',
              ['阿尔弗雷德和维坦议会、麦西亚塔姆沃思、弗兰、威尔士英雄主义、都柏林及马恩岛'],
              '对游戏发行后的玩法改动，以免费更新及适用实录为准。'),
    reference('WESSEX', 'Windows 实录：2024 年西撒克逊开档',
              'https://www.youtube.com/watch?v=0PcFP9uv5Wk', 'firsthand_gameplay',
              ['温彻斯特附近的开局、农产、财政和阿尔弗雷德的派系界面'],
              '取正式版战役经济和人物开篇。'),
    reference('FOOD', 'PC 玩家实测：粮食、村落分工和城镇建设',
              'https://steamcommunity.com/app/712100/discussions/0/1760230437371248469/', 'firsthand_gameplay',
              ['村落农田供应跨省共享、升城和农田占用同一阶段的资金'],
              '不引用过时的固定数值。'),
    reference('PROVINCE', 'PC 玩家实测：行省详情中的效忠度提示',
              'https://steamcommunity.com/app/712100/discussions/0/3109142236153285382/?ctp=4&l=english',
              'firsthand_gameplay', ['行省详情显示效忠度逐项变化，领袖影响力可在提示中查看'],
              '取玩家实际界面路径。'),
    reference('DECREES', 'PC 更新实证：效忠度与派系法令',
              'https://forum.gamer.com.tw/Co.php?bPage=0&bsn=4236&sn=48278&subbsn=4', 'firsthand_gameplay',
              ['西撒克逊维坦、麦西亚分配财富、米德节庆及三类庄园的界面'],
              '使用该免费更新界面证据，不采初版规则和旧加成数值。'),
    reference('GOALS', 'Creative Assembly：Steam 712100 成就列表',
              'https://steamcommunity.com/achievements/712100', 'developer',
              ['各派系长短声望与王国目标、盖尔联合、圣徒建筑与跨派系目标'],
              '用于核对游戏内目标与 Steam 记录。'),
    reference('GOALRUN', 'PC 本体玩家实录：声望任务、长短结算与建筑',
              'https://steamcommunity.com/sharedfiles/filedetails/?id=1968068456', 'firsthand_gameplay',
              ['声望标记、胜利后继续、王国改名、粮仓等建筑实录'],
              '仅使用正式版仍可达成的结算，不采用切换测试分支的办法。'),
]


SLOTS = [
    ('这轮金币顾哪里', '用首府与次级城镇的经济差异比较粮、矿与建设取舍。', [
        ('西撒克逊的粮食余量见底。预算只够升村里的农场或首府主楼，你先点哪项？',
         'MANUAL FOOD WESSEX', [('先升农场，想把每回合的粮余量拉回来', 'y'),
                                ('先升首府，手头那项城镇计划想先落地', 'g')]),
        ('省里有一笔闲钱。矿村能升采矿设施，首府也能加粮仓。你把第一笔投哪？',
         'MANUAL FOOD GOALRUN', [('给矿村，几轮下来的新增收入我更在意', 'y'),
                                 ('给粮仓，想让首府也能承担一点供粮', 'h')]),
        ('米德的高十字架和村庄农场都能升级。这轮预算只够一个，你选哪项？',
         'MIDE FOOD MANUAL', [('升高十字架，想继续把这档的声望攒起来', 'g'),
                              ('升农场，想让粮食表有更多余量', 'y')]),
    ]),
    ('庄园给谁拿着', '区分农业、宗教和后续的贵族庄园。', [
        ('萨默塞特的牧场多出一处农业庄园。你留在王室，还是先赏给一位总督？',
         'ESTATE STATES WESSEX', [('留给王室，眼下更想要每回合额外的粮食', 'y'),
                                  ('赏给总督，想让负责这片地方的人安心', 'o')]),
        ('新建的小修道院给了一处宗教庄园。你会留给国王，还是赏给最近忠诚下滑的人？',
         'ESTATE DECREES STATES', [('留给国王，先用上效忠度加成', 'y'),
                                   ('赏给那位贵族，想把关系拉回来一点', 'o')]),
        ('贵族庄园已经能建。有人来讨一处，你会应允，还是继续由王室留着？',
         'ESTATE STATES DECREES', [('先应允，想让这一家和国王相处顺一些', 'o'),
                                   ('先留着，想让国王保有这处带来的影响力', 'h')]),
    ]),
    ('总督任谁，随从怎么加', '用任命、随从升级和庄园界面比较对同一行省的投入。', [
        ('不列颠的一个行省总督空缺。候选人一个擅长提高粮产，一个能多收收入，你选谁？',
         'GOV MANUAL STATES', [('选能加粮的，几处村庄已经走农业路线', 'y'),
                               ('选能加收入的，想把这省当长期的收入来源', 'g')]),
        ('总督升了一级。你会把点给已经用过的随从，还是先解锁一位条件满足的新随从？',
         'MANUAL GOV STATES', [('继续升旧随从，想看看熟悉的加成能叠到哪', 'g'),
                               ('先开新随从，想试试不同的省务加成', 'b')]),
        ('比奥赫特里克拿了几处农业庄园，账上多了粮食扣项。你会收回一处，还是留给他？',
         'ESTATE STATES', [('收回一处，眼下要想办法补这个缺口', 'y'),
                           ('留给他，暂时接受这点粮耗', 'o')]),
    ]),
    ('看哪页数值再过回合', '通过具体界面入口观察玩家获取反馈的顺序。', [
        ('刚看见某省秩序下滑。你先看总览的变化，还是打开详情看各方效忠度怎么算？',
         'ALLEGIANCE PROVINCE MANUAL', [('看总览，这轮先弄清有哪些地方也在变', 'q'),
                                        ('看这省的详情，想找到是哪一项在拖后腿', 'y')]),
        ('西撒克逊财政有一笔进账。你先翻收入总表，还是点开看各附庸给了多少贡金？',
         'GOV MANUAL WESSEX', [('看财政总表，先弄清这轮整体收支', 'y'),
                               ('看附庸贡金，想知道每家的进账有多少', 'o')]),
        ('又接到一条建设提示。你先回首府看可用地块，还是打开战役信息总览扫一眼周边？',
         'MANUAL GOV', [('回首府，想直接看还能开哪座建筑', 'g'),
                        ('开总览，想把周边几个行省放在一起对照', 'q')]),
    ]),
    ('建成以后研究哪项', '比较科技分支前置、已开启的研究和建设。', [
        ('市场满足了民政分支的条件，农业分支也能研究。空出来的时段你先排哪边？',
         'MANUAL GOV WESSEX', [('先排商贸，想看看刚开出的市场路线', 'w'),
                               ('先排农业，想继续深挖这几处村庄的产出', 'y')]),
        ('一条庄园建筑链还锁着，但已能研究前置科技。你先做前置，还是研究另一项现成的民政科技？',
         'ESTATE MANUAL GOV', [('去做前置，想把庄园这条路从头建起来', 'g'),
                               ('先选现成的科技，想把当下已经获准的事做完', 'q')]),
        ('有一条民政科技显示下一项建筑还没达到条件。你现在是先记下要求去建设，还是先选别的研究？',
         'MANUAL GOV', [('按要求建设，想看看那一栏亮起来后能做什么', 'g'),
                        ('先换研究，眼下不想为面板改建整座镇', 'h')]),
    ]),
    ('派系法令怎么用', '用更新后的西撒克逊、麦西亚、米德法令差异设题。', [
        ('阿尔弗雷德现在签得起一项维坦法令。你马上用，还是把所需的金钱和影响力先留着？',
         'FACTIONS ALLEGIANCE DECREES WESSEX', [('先用，想亲眼看看这回合的面板变化', 'f'),
                                                ('先留，等有一项用途对得上这局的需要', 'y')]),
        ('麦西亚的财富分配法令已经可用。你会分给平民、分给贵族，还是把钱留在国库？',
         'FACTIONS DECREES ALLEGIANCE', [('给平民，想让农庄和市镇都好过一点', 'h'),
                                         ('给贵族，眼下更想把人心和市场稳住', 'o'),
                                         ('先不分，留着下一轮建设要用的钱', 'y')]),
        ('米德的泰尔蒂乌节庆法令可用了。你选公共秩序的加成，还是选外交和忠诚的加成？',
         'MIDE LEGIT DECREES', [('选公共秩序，先解决手边的行省烦恼', 'q'),
                               ('选外交和忠诚，想让接下来的关系好走一些', 'o')]),
    ]),
    ('下一张战役先动哪一项', '从文化选择、政治难度与游戏内顾问设置中选。', [
        ('新战役想换个方向。你先点威尔士文化看英雄主义，还是点盖尔文化看正统性？',
         'MANUAL FACTIONS GOV', [('看威尔士，想尝尝靠英雄名望的路线', 'r'),
                                ('看盖尔，想弄懂正统性怎么影响派系', 'y')]),
        ('还想走一遍西撒克逊的开篇。你只改一项设置，会提高政治难度还是提高战役难度？',
         'STATES WESSEX MANUAL', [('提高政治难度，想多应付几次贵族的要求', 'p'),
                                 ('提高战役难度，想试试同一开局还有多少余地', 't')]),
        ('第一次打开不列颠的行省界面。你会留着顾问语音，还是把帮助换成只看文字？',
         'MANUAL', [('留语音，想边听边认几个最常用的按钮', 'f'),
                    ('只留文字，想自己停在需要看清的地方', 'h')]),
    ]),
    ('手头先追一个胜利目标', '比较声望、王国、外交合并与短长期目标的选择。', [
        ('阿尔弗雷德这档还在中段。打开目标页时，你先追短期声望，还是先补西撒克逊的王国目标？',
         'GOALS MANUAL WESSEX', [('先追短期声望，想把眼前的建筑条件划掉', 'q'),
                                ('先补王国目标，想看阿尔弗雷德的国家变个样', 'r')]),
        ('用米德时，正统性够提议并入一个盖尔派系。你会现在提议，还是留一些给下一次节庆法令？',
         'MIDE LEGIT GOV', [('现在提议，这档想看看还能走多远', 'o'),
                            ('留给节庆，想先把眼前的法令效果用起来', 'p')]),
        ('不列颠的短期声望已结算。你会在这里结束这档，还是继续追长期声望那一栏？',
         'GOALS GOALRUN MANUAL', [('就此收尾，这档留在第一个完整结果', 'h'),
                                 ('继续追，想看看更长一栏还有什么要补', 'k')]),
    ]),
    ('878 年的开头最记得哪处', '回想派系的历史开篇、地图位置和特殊事件。', [
        ('西撒克逊开档后，你更记得阿尔弗雷德的开场介绍，还是从温彻斯特拉远看到的第一张地图？',
         'STEAM FACTIONS WESSEX', [('记得阿尔弗雷德，想听故事怎么讲到他', 's'),
                                  ('记得地图，第一次有了这片地的轮廓', 'w')]),
        ('玩过麦西亚后，你更想重看塔姆沃思的开场，还是回看派系第一次分配储备财富？',
         'FACTIONS ALLEGIANCE DECREES', [('看塔姆沃思，想再看看这个首府周围的地形', 'w'),
                                         ('看分财富，记得第一次点它时纠结把钱给谁', 'y')]),
        ('瑟肯篇里，你印象更深的是在斯昆开始的那一回合，还是命运之石任务出现在目标栏？',
         'GOV FACTIONS MANUAL', [('记得斯昆，想再从这片地方开始一档', 'w'),
                                ('记得命运之石，想再看那条传说怎么写进任务', 's')]),
    ]),
    ('哪一笔行省账最值得回看', '让建设的回顾落在粮食、贸易和角色效果。', [
        ('回看不列颠的第一块行省，你更想找出哪个农庄先把粮食拉起来，还是回看首府的建筑顺序？',
         'MANUAL WESSEX FOOD', [('找农庄，想知道粮食开始够用是靠哪处', 'y'),
                               ('看首府，想把当时的建设顺序再看一遍', 'g')]),
        ('打开旧档时，你更想回看邻国自动贸易带来的进账，还是总督升级随从后的变化？',
         'MANUAL GOV', [('看贸易，想弄清跟哪个邻国来往最多', 'o'),
                        ('看随从，想知道这位总督现在管起来有什么不同', 'g')]),
        ('回到萨默塞特的庄园页，你更想回看第一次赏出庄园时的忠诚变化，还是分出去之后的农业产出？',
         'ESTATE STATES', [('看忠诚，想记住哪一次真的改变了两人的关系', 'o'),
                           ('看产出，想追一下这笔开销到底从哪轮变化的', 'y')]),
    ]),
    ('换一面旗之后想看什么', '通过具体派系机制与开场位置比较再次开档的兴趣。', [
        ('玩过米德再开盖尔新档，你更想用瑟肯看命运之石，还是回米德试另一种节庆法令？',
         'GOV MIDE LEGIT DECREES', [('换瑟肯，想看另一条派系故事', 's'),
                                   ('回米德，同一个节庆想换个办法试试', 'p')]),
        ('玩过西撒克逊和麦西亚，你更想再试维坦的法令，还是重开一盘决定怎么分国库的钱？',
         'FACTIONS ALLEGIANCE DECREES', [('重看维坦，喜欢拿几项政策并着比较', 'p'),
                                         ('重开麦西亚，想知道提前留钱会不会有区别', 'y')]),
        ('海王派系的开档图上，你更想回都柏林看它附近的海岸，还是点到马恩岛看这座岛的位置？',
         'FACTIONS GOV MANUAL', [('回都柏林，想从大本营看一圈周边城镇', 'h'),
                                ('去马恩岛，想看看它在两岸之间是什么样', 'w')]),
    ]),
    ('结局留下哪一条记录', '沿王国改名、成就记录与史迹收藏回顾战役。', [
        ('达成过王国目标后，你更记得国名换掉的那一刻，还是新派系加成出现在界面上的时候？',
         'MANUAL GOALS GOALRUN', [('记得国名，像这档的故事走到了新阶段', 's'),
                                 ('记得加成，想知道新阶段还有哪些不同玩法', 'f')]),
        ('西撒克逊收过一条胜利成就。翻记录时，你会先看短期声望有了没有，还是先看长期王国的那枚？',
         'GOALS GOALRUN', [('看短期声望，想把这档做过的建设目标留个记录', 'c'),
                          ('看长期王国，想确认最后那项大目标到了哪一步', 'k')]),
        ('《不列颠王座》的成就页还没收齐。你更想补各派系胜利，还是找地图上的圣徒建筑？',
         'GOALS GOALRUN MANUAL', [('补派系胜利，想了解没开过的几条故事', 's'),
                                 ('找圣徒建筑，想按地图把散着的地点收齐', 'c')]),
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
            'interpretation_boundary': '依据《不列颠王座》本体战役中实际可用的菜单及已体验的派系。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.thrones-of-britannia', '全面战争传奇：不列颠王座', ['steam-712100'],
    'Windows Steam 正式版及免费更新',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=(
        'App 712100，Windows 公开 build 11631387（2023-07-05）。题包使用官方简体名。',
        '采用改版后的庄园、效忠度和派系法令。米德节庆使用现行泰尔蒂乌法令选项。',
        '考察本体单人战役的城镇、经济、地图和故事。来源覆盖正式版变化与实际菜单。',
    ),
)]
