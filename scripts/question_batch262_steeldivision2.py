"""PC Steel Division 2 questionnaire about game menus and simulation rules."""

from question_authoring import SIGNALS, pack


PREFIX = 'SD2919640'


def reference(key, title, url, kind, supports, limits):
    return {
        'id': f'{PREFIX}_{key}', 'title': title, 'url': url,
        'kind': kind, 'checked_at': '2026-12-01', 'supports': supports, 'limits': limits,
    }


SOURCES = [
    reference('STEAM', 'Eugen Systems：Steam 本体简体中文页面',
              'https://store.steampowered.com/app/919640/Steel_Division_2/?l=schinese', 'developer',
              ['简体中文商店正文用名《钢铁雄师2》', 'Windows 本体的卡组、遭遇战、动态战役及合作'],
              '只用标准版本体，合作战役单独标注免费包。'),
    reference('BUILD', 'SteamDB：2026 年 11 月 24 日 Windows 构建 26872553',
              'https://steamdb.info/patchnotes/26872553/', 'store_build_history',
              ['Steam App 919640 公开构建 26872553 与 v.168061 公告'], '按正式构建记录版本范围。'),
    reference('PATCH', 'Eugen Systems：v.168061 热修公告',
              'https://steamcommunity.com/games/919640/announcements/detail/686396970470737156', 'developer',
              ['修复 Steam 测试客户端下的启动问题，游戏版本号未变'], '只用于确认题包抽样版本。'),
    reference('SITE', 'Eugen Systems：游戏主页及两种战役结算方式',
              'https://eugensystems.com/games/sd2/', 'developer',
              ['定制战斗群、本体单人战役、自动计算或亲自进入即时关卡'], '只取官方现行功能说明。'),
    reference('DECK', 'Eugen Systems：战斗群编辑器、阶段与收入预设',
              'https://store.steampowered.com/news/posts/?appids=919640&enddate=1553188554', 'developer',
              ['各师卡栏与激活点阶梯成本', '卡片的 A/B/C 阶段及经验档有数量差异',
               'Vanguard 偏前期，Maverick 偏中期，Juggernaut 偏后期，Balanced 较均衡', '自动填充'],
              '只使用确定延续的规则，不引用开发阶段或旧补丁的数值。'),
    reference('DECKVIDEO', 'Eugen Systems：战斗群编辑实机演示',
              'https://www.youtube.com/watch?v=Byaq-Zn48aA', 'developer',
              ['母师选择、卡槽分栏、牌组编辑和阶段界面'], '用来核对菜单和卡片标签，避开配卡攻略。'),
    reference('CODES', 'Eugen Systems：游戏可导入和导出卡组代码',
              'https://hub.docker.com/r/eugensystems/steeldivision2', 'developer',
              ['卡组代码支持游戏内导入导出', 'Orsha North、Sianno、Bobr、Lenina 等本体地图'],
              '只取游戏交互与地图名称，不涉及服务器配置或对局行动。'),
    reference('SKIRMISH', 'PC 正式版玩家实测：遭遇战与设置画面',
              'https://steamcommunity.com/sharedfiles/filedetails/?id=1779319659', 'firsthand_gameplay',
              ['遭遇战的初始资源、收入、时长、AI 难度和随机预设卡组',
               '单人即时界面的暂停与速度选项', '设置有战术图标、标签大小、鼠标贴边滚屏'],
              '只取截图和菜单标签，不取对局指导。'),
    reference('TEST', '玩家原版实测：本体遭遇战卡组导入与自动填卡',
              'https://www.reddit.com/r/Steel_Division/comments/1dond1y/', 'firsthand_gameplay',
              ['可先导入别人分享的卡组再用于对电脑的遭遇战，战斗群可自动填充'],
              '只取楼主的操作实际情况，不引用分享卡表。'),
    reference('ARMY', 'Eugen Systems：将军模式的回合界面与指挥点',
              'https://store.steampowered.com/news/posts/?appids=919640&enddate=1559134823', 'developer',
              ['战役能从双方开始', '每回合增加指挥点，顶部显示增援价格和可用时间',
               '自动结算与手动进入、棋盘单位详情和编制列表'],
              '只取战役界面、游戏货币与游玩入口，不取行动细节。'),
    reference('ARMYVIDEO', 'Eugen Systems：巴拉诺维奇将军模式实录',
              'https://www.youtube.com/watch?v=UrUYx-nzW3U', 'developer',
              ['本体巴拉诺维奇、战役地图与编制详情可见'], '只取回合菜单与镜头。'),
    reference('ACHIEVE', 'Eugen Systems：Steam 成就中的战役与关卡原名',
              'https://steamcommunity.com/achievements/919640', 'developer',
              ['Orscha、Berezina、Bobruisk、Baranovichi 战役', 'Stemming the Tide、Terminus Krupki、Last Hope 等历史剧本'],
              '正式版成就用于核对可选章节，避免把开发期地名当作关卡显示名。'),
    reference('HIST', 'Eugen Systems：本体历史战役的预设配置与合作',
              'https://store.steampowered.com/news/posts/?appids=919640&enddate=1551974278&feed=steam_community_announcements',
              'developer', ['本体历史战役以单局剧本形式选择，均可单人或合作', '双方有预设战斗群，部分剧本可在多组间选择'],
              '剧本名与发布版成就交叉核对，不引用开发日记中的实战内容。'),
    reference('ARMORY', 'Eugen Systems：游戏内军械库与 3D 展厅开发日志',
              'https://store.steampowered.com/news/posts/?appids=919640&enddate=1547129219', 'developer',
              ['展厅模型可转动镜头、放大细节', '可按类型或国别搜索，卡片详情可看生产年份'],
              '只描述展厅与资料浏览，收费涂装及装备效能不作为题材。'),
    reference('ZOOM', 'Eugen Systems：缩放合并标签开关',
              'https://store.steampowered.com/news/posts/?appids=919640&enddate=1555427651', 'developer',
              ['缩远镜头时可合并单位图标，缩近时分开，设置内可关闭'], '只取显示行为和设置。'),
    reference('COOP', 'Eugen Systems：免费增援包 11 将军模式合作',
              'https://store.steampowered.com/app/1167000/Steel_Division_2_Reinforcement_Pack_11_Army_General_Coop/',
              'developer', ['安装免费增援包后可和朋友进行本体同一组回合战役'],
              '不依赖付费战役，也不写补丁更改过的玩家上限。'),
    reference('COOPUI', 'Eugen Systems：将军合作模式的准备界面',
              'https://store.steampowered.com/news/posts/?appids=919640&enddate=1631169469&feed=steam_community_announcements',
              'developer', ['合作时各玩家在准备界面认领游戏编制'], '只用游戏内分配界面，不描述其后的行动。'),
    reference('REPLAY', 'Eugen Systems：遭遇战画面与内置回放实录',
              'https://www.youtube.com/watch?v=OzCkuTvJYnU', 'developer', ['游戏内回放与可缩放的游戏镜头'],
              '只取内置回放与镜头，不复述对局。'),
]


SLOTS = [
    ('卡栏里的最后几个激活点', '区分专注一栏、丰富卡型和从已有方案取舍。', [
        ('剩下的激活点只够开一栏的卡槽。常用栏要价高，另一栏便宜。你准备开哪格？',
         'DECK DECKVIDEO', [('加常用那栏，这套牌就围着它做', 'b'), ('开另一类卡栏，多留一种选择', 'w')]),
        ('看中两支本体师。一支的卡栏偏重某一类，另一支的栏位分得匀。你想从哪支开始组牌？',
         'DECK DECKVIDEO', [('选偏重一类的，顺着它的特色做一套', 'r'),
                            ('选栏位分得匀的，多试几种配法', 'i')]),
        ('自动填好的卡组想再加一张，可剩余激活点不够。你倾向怎么挪？',
         'DECK DECKVIDEO', [('从原表撤一张常用卡，腾点数试新卡', 'i'),
                            ('留下常用卡，换成开得起格的替代卡', 'b')]),
    ]),
    ('阶段和卡面数量', '区分较早解锁、卡面数量和经验档偏好。', [
        ('同一张卡放 A 阶段能先用，放 B 阶段卡面数量更多。你想把它放在哪边？',
         'DECK SKIRMISH', [('放 A，早点解锁，少几份也行', 'f'), ('放 B，我愿意等那几份数量', 'g')]),
        ('两张卡同在 B 阶段，一张的经验标记高，另一张卡面数量大。卡槽只空一格，你留谁？',
         'DECK DECKVIDEO', [('留经验标记高的，看看这档手感', 't'), ('留数量多的，手上留着替换余地', 'b')]),
        ('一张卡想放 A 阶段，又想升经验，可升档后数量变少。你会改哪一项？',
         'DECK SKIRMISH', [('保留 A 阶段，调低经验档补数量', 'f'), ('保留高经验档，把卡移到数量更多的后期', 'g')]),
    ]),
    ('每分钟到账的节奏', '区分开局见到回报、中段起势和后段积累的体验。', [
        ('卡组已经排好，只差收入预设。你选 A 段点数来得快的 Vanguard，还是 C 段更高的 Juggernaut？',
         'DECK DECKVIDEO', [('Vanguard，开局就能多些点数', 'f'), ('Juggernaut，想等后段点数涨起来', 'g')]),
        ('想留同一张卡表，只动收入设置。你会试偏 B 段的 Maverick，还是起伏小些的 Balanced？',
         'DECK DECKVIDEO', [('换 Maverick，看看中段集中到账的感觉', 'i'),
                            ('留 Balanced，三段都好估计进账', 'y')]),
        ('你做了两套同一师的卡组，一套 A 段牌多，一套 C 段牌多。挑收入预设时，你想先怎么试？',
         'DECK DECKVIDEO', [('两套都用 Balanced，只比卡表的差别', 'f'),
                            ('给两套选不同预设，分别把前后段的特点拉开', 'i')]),
    ]),
    ('建一套能马上试的卡组', '区分自己动手、借用经验和先打一局收反馈。', [
        ('朋友发来一套本体卡组代码，你也能给那支师自动填卡。今晚只够试一套，你用哪个？',
         'CODES TEST DECK', [('导入朋友的卡组，试试他的选法', 'o'), ('自动填一套，打一轮就知道自己想改什么', 'f')]),
        ('给一支没玩过的师配卡。你会用自动填充，还是从空表开始？',
         'DECK DECKVIDEO', [('先自动填一套，看看哪些卡值得留下', 'f'), ('从空表开始，边选边熟悉各栏', 'b')]),
        ('自己的新牌组已能开遭遇战。朋友也在等你的卡组代码。你先做哪件事？',
         'CODES TEST SKIRMISH', [('先对电脑打一局，看看还想改什么', 't'), ('先把代码发给他，之后聊各自上手的差别', 'o')]),
    ]),
    ('回合地图还是即时关卡', '区分让回合继续、亲自玩一局或按时间分配。', [
        ('奥尔沙战役里弹出结算选择，你今晚只剩一点时间。现在自动结算，还是把时间留给亲自打一局？',
         'ARMY SITE ACHIEVE', [('自动结算，今晚还能看棋盘往下走一回合', 'q'),
                               ('亲自进去玩，这一回合先到这也行', 't')]),
        ('在巴拉诺维奇，你刚看过棋盘上双方的条目。接下来你想停在回合地图看结果，还是切进即时关卡？',
         'ARMY ARMYVIDEO SITE', [('留在棋盘，让游戏算完，我接着看回合的变化', 'y'),
                                 ('切进即时关卡，看看从棋盘切进去是什么样', 'w')]),
        ('别列津纳战役里，前几次你都点了自动结算。这次有空，你会换个玩法吗？',
         'ARMY ACHIEVE SITE', [('继续让游戏算，想把这段战役完整走完', 'q'),
                               ('进去玩一次，感受两种模式切换的区别', 'i')]),
    ]),
    ('下一回合的指挥点', '区分即时兑现、存点数等选择和查阅条目详情。', [
        ('将军模式的增援栏有一项现在买得起，另一项下回合才开放。你会先花指挥点吗？',
         'ARMY ARMYVIDEO', [('先点开眼下买得起的那项，这回合就看得到变化', 'f'),
                            ('先把点数留下，等下一项开放再选', 'g')]),
        ('博布鲁伊斯克的增援栏里，两项都已开放，指挥点只够选一项。你先看什么？',
         'ARMY ACHIEVE', [('先算选完各剩多少点，下回合还能买什么', 'y'),
                         ('先看两项的编制详情，再挑没用过的一项', 'w')]),
        ('在别列津纳，你想等一项还没开放的增援。手里点数已经够买当前这项，你会怎么过这回合？',
         'ARMY ACHIEVE', [('先留够等的那项，其余点数以后再排', 'g'),
                         ('先试现有的选项，下一回合有新进账再调整', 'i')]),
    ]),
    ('自己布置一局遭遇战', '区分短局验证、放宽规则和调整单一变量。', [
        ('在 Bobr 开遭遇战，只想检查刚组好的牌。你准备先调哪个游戏参数？',
         'CODES SKIRMISH', [('缩短时长，只查开局能点亮哪些卡', 't'),
                            ('放宽时长，把三段卡都翻一遍再结算', 'y')]),
        ('同一张牌想试两轮。你会先把 Sianno 遭遇战设成固定的开局预算，还是让点数按阶段到账？',
         'CODES SKIRMISH DECK', [('关掉后续收入，先看固定预算的效果', 'f'),
                                 ('留着后续收入，先感受整套牌的阶段节奏', 'y')]),
        ('在奥尔沙北开一局对电脑的遭遇战。你愿意挑明对方用哪套牌，还是让游戏随机？',
         'CODES SKIRMISH', [('挑一套打过的，方便和上一局比较', 'f'),
                            ('留随机预设，想看看这次抽到哪套', 'w')]),
    ]),
    ('历史战役列表里的一局', '区分回到熟悉的预设剧本、换视角和定制另一局。', [
        ('你打过 Stemming the Tide，今天只开一局。是换到这个剧本的另一边，还是点开 Terminus Krupki？',
         'ACHIEVE HIST', [('换边再玩一回，看看同一段历史在菜单里怎么呈现', 'r'),
                         ('去新剧本，看看另一套预设长什么样', 'w')]),
        ('Last Hope 和普通遭遇战都在单人菜单。今晚想玩一场，你开哪一个？',
         'ACHIEVE HIST SKIRMISH', [('开 Last Hope，直接用剧本配好的战斗群', 's'),
                                  ('开遭遇战，自己挑图和卡组', 'i')]),
        ('你在 Terminus Krupki 只玩过一边。下次想重来，你想先用原来那侧，还是换一侧？',
         'ACHIEVE HIST', [('留原来那边，这次想把熟悉的一局打完整', 'q'),
                         ('换一边，同一个剧本也想从另一处开始', 'r')]),
    ]),
    ('军事展厅里的一眼', '区分近看模型、翻资料和按分类浏览。', [
        ('你在军械库里停在 T-34 的展厅画面。回想起来，哪部分更容易让你多留一会儿？',
         'ARMORY DECK', [('转近看看模型上能看到哪些小细节', 'a'), ('翻军械库卡片，看看它的生产年份', 's')]),
        ('军械库既能按类型筛选，也能按国别筛选。哪种翻法更像你平时逛这个展厅？',
         'ARMORY STEAM', [('按类型翻，把不同型号放到一起看', 'y'), ('从一个国别翻到另一个，看看还有哪些没见过', 'w')]),
        ('你在展厅遇到两个外观相近的模型。后来你更记得什么？',
         'ARMORY STEAM', [('放大以后看到的外形差别', 'a'), ('卡片里写的名字和所属类型', 'c')]),
    ]),
    ('回合地图给你的印象', '区分从不同阵营理解故事、看地图或看详情。', [
        ('你看过巴拉诺维奇的回合地图。想起那个存档，你记得更清楚的是地图轮廓还是编制列表？',
         'ARMY ARMYVIDEO', [('缩远后整张地图铺开的样子', 'a'), ('点开编制时一层层展开的条目', 'y')]),
        ('别列津纳两边都能开新战役。回想第一次开档，你更在意哪件事？',
         'ARMY ACHIEVE', [('自己选的那边，从哪张棋盘画面起步', 'r'), ('游戏如何把另一边也放进同一个历史故事', 's')]),
        ('玩过奥尔沙，也看过博布鲁伊斯克的战役。哪种回头看的方式更合你胃口？',
         'ARMY ACHIEVE', [('找回之前选的一侧，接着走完剩余回合', 'q'),
                         ('重新点开两张战役地图，比较开局画面', 'p')]),
    ]),
    ('地图标签与镜头', '区分清楚辨认、看整体画面和自选读图节奏。', [
        ('拉远镜头时标签会合并。你玩单人遭遇战时，更喜欢满屏信息变整齐，还是每条标签都分开？',
         'ZOOM SKIRMISH', [('开合并，拉远以后想先看整图', 'y'), ('关合并，拉多远也想认出单个图标', 'f')]),
        ('把本体的战术图标换成北约符号后，你会因为什么继续用，或换回原来那套？',
         'SKIRMISH ZOOM', [('换回原来的图标，扫一眼就能认出来', 'f'),
                           ('留北约符号，喜欢画面像一张棋盘图', 'a')]),
        ('回看过一场遭遇战后，镜头拉近与拉远都能看到不同细节。哪个画面你更愿意多停一会儿？',
         'REPLAY ZOOM', [('拉近停在游戏模型上，看看动起来的细节', 'a'),
                         ('拉远看标签怎么合并和分开', 'y')]),
    ]),
    ('和朋友玩同一个本体战役', '区分一起讨论、自己安排回合和分享前后的感受。', [
        ('你用免费合作包玩过巴拉诺维奇。下次想重开，你倾向约原来的朋友，还是自己慢慢走回合？',
         'COOP ARMY ARMYVIDEO', [('约原来的朋友，一起商量这回合何时继续', 'o'), ('自己开，想停下来翻几页资料也随时停', 'h')]),
        ('你和朋友在将军合作模式的准备页都能认领编制。回想那晚，哪种分法更自在？',
         'COOP COOPUI', [('先聊聊各自想看的内容，再一起分好', 'o'), ('各自挑一份没看过的，边玩边认识', 'w')]),
        ('和朋友玩过一局本体历史剧本，也试过免费包里的回合战役。下次见面你更愿意约哪样？',
         'COOP HIST ARMY', [('约一个历史剧本，今晚把同一个故事玩完', 'q'),
                           ('接着玩回合战役，下次还能聊同一个存档', 'o')]),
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
            'source_ids': [f'{PREFIX}_{reference_key}' for reference_key in references.split()],
            'modes': [],
            'options': [
                {'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                for letter, (label, signal) in zip('ABCD', ordered)
            ],
            'design_purpose': purpose,
            'interpretation_boundary': '请按自己实际玩过的本体模式与游戏界面作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.steel-division-2-pc', '钢铁之师2', ['steam-919640'],
    'Windows 本体 · 单人与免费合作玩法',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=(
        'Steam App 919640，Windows 正式构建 26872553（2026-11-24），游戏内版本 v.168061。',
        '标准版的四个原始将军战役、预设历史剧本、军械库、卡组与遭遇战。题目中的将军合作需免费增援包 11。',
        '题目只使用游戏的点数、界面和历史剧本，排除付费扩展、预购涂装、模组与前作。',
    ),
)]
