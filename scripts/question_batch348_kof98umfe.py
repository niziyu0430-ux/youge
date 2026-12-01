"""Dedicated questions for the Windows KOF '98 Ultimate Match Final Edition."""

from question_authoring import SIGNALS


STEAM = 'https://store.steampowered.com/app/222420/THE_KING_OF_FIGHTERS_98_ULTIMATE_MATCH_FINAL_EDITION/?l=schinese'
SNK = 'https://game.snk-corp.co.jp/official/kof98um/hakase'
PC = 'https://game.snk-corp.co.jp/press/pdf/141217_01.pdf#page=1'
ACHIEVEMENTS = 'https://steamcommunity.com/achievements/222420'


def source(key, title, url, fact, limit, kind='developer'):
    return dict(id=f'KOF98FE_{key}', title=title, url=url, supports=[fact], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('STORE', 'Steam · 222420 最终版 Windows', STEAM,
           '2014 年 PC Final Edition，阵容 64 名，含 Ultimate、单人、同屏对战、30 项挑战、无尽与练习；简中评测超过 50。',
           'Windows 本体未列简中；不混 1998 原机台模式、PS2 UM 或手游。', 'official_store'),
    source('CN', 'SNK 中文官网 · 拳皇 ’98 UM FE', 'https://www.snk-corp.co.jp/cn/games/kof-portal/series/98/',
           '简中官站用“拳皇 ’98 UM FE”，并区分原 98、2008 UM 与最终版。',
           '使用同时包含 UM FE 或“最终版”的中文检索名。', 'official_product'),
    source('ALIAS', '中文 PC 社区 · 拳皇98：终极对决 最终版', 'https://www.gamersky.com/news/201412/500191.shtml',
           '中文 PC 报道的标题采用“拳皇98：终极对决 最终版”，英文为 Ultimate Match Final Edition。',
           '只作别名佐证。页面提及的第三方汉化与存档不进入题面。', 'firsthand'),
    source('PC', 'SNK Steam 发售公告 · 30 项与 FE 本体', PC,
           'Windows 版实装 30 项挑战、Endless、Practice；最终版在 UM 上调过整套角色和玩法。',
           '不能沿用 2002 UM 的普通和专家 50 项，也不把主机画廊当作 PC 功能。', 'publisher_press'),
    source('MODE', 'SNK · Ultimate 三项设置', 'https://www.snk-corp.co.jp/zh/games/arcade/KOF98UM/system/index.html',
           'ULTIMATE 可分别选量表 Advanced/Extra、游戏闪避 Roll/Dodge、移动 Dash/Step；PC 发售公告确认承袭该模式。',
           '只问设置、屏幕动作和手感，不写输入连招、不讲现实格斗。'),
    source('GAUGE', 'SNK · Advanced、Extra 与 Ultimate 的区别', f'{SNK}/02.html',
           'Advanced 与 Extra 是预先组合，Ultimate 可混合三项；Extra 可主动积量表，Advanced 的分格会随流程增长。',
           '仅使用相关规则的感觉，不假定 UM FE 的详细数值和按法与早期版相同。'),
    source('ROSTER', 'Steam 正式本体 · 如月影二、藤堂香澄与 96 首领队', STEAM,
           '64 人包含原 98 外的如月影二、藤堂香澄、吉斯、克劳萨、Mr. Big、暴风高尼茨和大蛇。',
           '只按 FE 里本人已经能选或已经见过的角色作答。', 'official_store'),
    source('ARCADE', 'Steam 成就 · Arcade 与 Single Play、乱入和结算', ACHIEVEMENTS,
           '有原生 Arcade/Single Play 的 Perfect、无续关通关与暴走八神或莉安娜乱入相关成就。',
           '不写如何触发乱入；无续关和一次失利后继续是两种不同追求。', 'official_store'),
    source('TRAILER', 'SNK Windows 发售影像 · 选人和街机画面', 'https://www.youtube.com/watch?v=oFQVdB9eSTw',
           'PC FE 原版选择画面、像素场景、回合与多个新旧角色同台。',
           '限 222420 正式官方影像。', 'official_product'),
    source('STAGES', 'SNK 美术访谈 · 香港和 96 首领队舞台', f'{SNK}/04.html',
           'UM 新舞台包含香港街景与 96 首领队舞台，后者的看台画面特意改过；Steam 预告与本体其余场地沿用二维表现。',
           '只问两版共同可见的图景，文后提到未实装的台湾、网师园等不出题。'),
    source('BG', '最终版流程 · 场景与替代结尾', 'https://www.youtube.com/watch?v=AoqnvLEYfSY',
           'FE 通关实录包含中国乡村及首领结尾；能在实装流程见到街机路线和角色登场。',
           '用来核可见的街机场景和既有体验，与 Windows 预告、成就对照；不照搬机台硬件与选项。', 'firsthand'),
    source('MUSIC', 'SNK · 98 UM FE 官方曲目',
           'https://store.steampowered.com/app/1827090/THE_KING_OF_FIGHTERS_98_ULTIMATE_MATCH_FINAL_EDITION_Soundtrack/?l=english',
           '官方发行曲目留有《FUNKY ESAKA》及《SLUM No.5》等已使用的 BGM 名称和队伍对应。',
           '音轨页用于核对名称，问在本体听过的音乐，无需买原声。', 'official_store'),
    source('DUO', 'Steam Windows · 本地玩家对战', STEAM,
           'Steam 功能明确列出共享屏幕玩家对战，双方可独立选队和规则。',
           '只问本地约局和菜单选择，不承诺线上对局、观战或匹配。', 'official_store'),
    source('FE', 'SNK Steam 中文公告 · 最终版和旧版关系', 'https://www.snk-corp.co.jp/cn/press/2021/122101/',
           '中文公告区分早期 98、UM 与 Steam FE；说明 FE 做了平衡再调整。',
           '只取本体版本事实，不使用需要实时服务的情境。', 'official_product'),
]


GROUPS = [
    ('开局要用哪一整套规则', '比较 Advanced、Extra 与可混搭 Ultimate 的开局选择。', [
        ('先开熟套或填三项', '开局选规则，你直接用熟悉的 Advanced，还是进 Ultimate 分开选三项？',
         [('用 Advanced，想让这盘跟以前的手感一样', 'p'), ('进 Ultimate，想试一套自己配出来的规则', 'creative_edit_trial')], 'MODE STORE'),
        ('Extra 原套或补进跑动', '喜欢 Extra 的量表和闪身，但更想跑步。下一局你留整套 Extra，还是在 Ultimate 只改移动？',
         [('留 Extra，想看这一整套能不能玩顺', 't'), ('只改移动，想保留另外两项顺手的设置', 'creative_edit_trial')], 'MODE GAUGE'),
        ('两人约局用同款或各自选', '本地同屏，朋友这回想用 Extra。你陪他也用 Extra，还是开自己的 Ultimate？',
         [('一起用 Extra，想聊同一套规则摸起来怎样', 'r'), ('开我的 Ultimate，想知道各用各习惯的会怎样', 'i')], 'MODE DUO'),
    ]),
    ('Ultimate 先试哪一项', '分开三项设置，以屏幕提示、手感和重试为真实选择。', [
        ('长跑或短跃', 'Ultimate 只剩移动项没定。你选能持续跑动的 Dash，还是一小步前跃的 Step？',
         [('Dash，喜欢角色一直能往前接的感觉', 't'), ('Step，想试试每次只跑出一小截是什么节奏', 'i')], 'MODE GAUGE'),
        ('翻滚还是定住闪身', '两套组合差的只有回避。下一把你先换成翻滚，还是接着用原地闪身？',
         [('换翻滚，想试一试离开原来站的位置', 'i'), ('留闪身，想先把留在原位的时机用熟', 't')], 'MODE'),
        ('自己攒气与亮一格观察', '移动和闪避都选好了。量表你用能主动蓄的 Extra，还是沿用有分格提示的 Advanced？',
         [('Extra，喜欢挑自己觉得合适的时机蓄一下', 'pace_flexible'), ('Advanced，想继续靠格数看手上还有多少', 'management_status_review')], 'MODE GAUGE'),
    ]),
    ('翻扩充名单先选谁', '使用 FE 回归人物和阵容选择，对比怀旧、补试和整队倾向。', [
        ('如月影二和藤堂香澄', '今天只想在最终版试一位回归角色。你先选如月影二，还是藤堂香澄？',
         [('选影二，想试我当年记得的那个人', 'a'), ('选香澄，想从之前没用熟的角色开始', 'i')], 'ROSTER TRAILER'),
        ('96 首领队全上或只挑一位', '吉斯、克劳萨和 Mr. Big 都能选。你让三位原队同场，还是挑一位加入自己的队伍？',
         [('用原队，想看完整的 96 首领队在这里是什么样', 'f'), ('只挑一位，想把熟队换出点新花样', 'creative_edit_trial')], 'ROSTER STAGES'),
        ('朋友先选首领还是保留一轮老队', '朋友想玩一局吉斯，你也想试克劳萨。你先陪他做这个组合，还是先用老熟人热一局？',
         [('直接试两位首领，想看看彼此第一次用会怎样', 'r'), ('先用老熟人，自己热开了更能感到换人的差别', 'p')], 'ROSTER DUO'),
    ]),
    ('在街机路线卡住怎么办', '沿 FE 本机流程判断续关、规则回顾和是否重开。', [
        ('最终关前输了要继续或重开', 'Arcade 快走完了，队里最后一人也输了。续关还是重新开局？',
         [('继续，先看看这条路走完是怎样', 'i'), ('重开，刚才那段我想从头完整打过去', 'f')], 'ARCADE BG'),
        ('碰到暴走角色或回去摸习惯', '单人路线第一次碰到暴走莉安娜。你再打一轮看看，还是结束后先去练习房选她？',
         [('继续这轮，想看她在真实流程里是什么节奏', 'i'), ('先去练习，想单独看几次画面里的动作', 'navigation_information_review')], 'ARCADE PC'),
        ('看到 Perfect 还是再试整轮', 'Single Play 刚拿一次 Perfect。你保持这一套往后打，还是下次用同角色换一套规则看看？',
         [('保持，想把这次顺手的感觉用到后面', 't'), ('下次换规则，想知道手感到底哪里起作用', 'i')], 'ARCADE MODE'),
    ]),
    ('三十项挑战先做哪里', '只使用 FE 已实装的同一份挑战，不移用 02 UM 分级。', [
        ('继续同一项或去练习读条件', '三十项挑战里有一项好几次只差一点。你再试，还是记下条件去练习单独看？',
         [('再试，想趁刚看到的提示还记得', 't'), ('去练习，先弄清这项究竟要我做到什么', 'navigation_information_review')], 'PC STORE'),
        ('看清列表或继续当前', '挑战清单刚多了几个勾。你现在翻后面的条件，还是直接把手上这项再做一遍？',
         [('翻后面的条件，想知道这版还会出什么题', 'i'), ('再做眼前的，想把刚开始顺的那项练稳', 't')], 'PC STORE'),
        ('完成一个缺口或打无尽', '开游戏只够玩一小会儿。你选去补挑战清单上一个缺口，还是开一把无尽看能走多远？',
         [('补一项，想让那排空格少一个', 'f'), ('开无尽，今天更想连着面对不同的角色', 'i')], 'PC STORE'),
    ]),
    ('去练习房带什么问题', '实际以练习套件对照 98 FE 的规则、人物和视屏节奏，无输入指导。', [
        ('同一角色试两种计量', '想弄清 Extra 和 Advanced 量表的区别。你先在练习房用同角色轮流看，还是直接各跑一次单人？',
         [('轮流练，想把其他条件先固定住', 'navigation_information_review'), ('各跑一次，想看看走到后半才会不会差很多', 'i')], 'GAUGE MODE PC'),
        ('换成香澄还是留着克劳萨', '刚在练习房试了克劳萨。你先记住他的位置感，还是切香澄看看两位回归角色差多远？',
         [('留克劳萨，想再确认屏幕上哪些距离熟悉', 't'), ('换香澄，想趁还记得刚才的感觉对照一下', 'i')], 'ROSTER PC'),
        ('用固定规则练或只切闪避', '你怀疑回避项让规则用起来不顺。练习里会固定旧组合多试几次，还是开 Ultimate 只换这一项？',
         [('固定组合多试，想看看熟一些之后还卡不卡', 't'), ('只换一项，想知道手感到底是不是它变了', 'creative_edit_trial')], 'MODE PC'),
    ]),
    ('打完一轮怎样接无尽', '在已实现的 CPU 无尽与其他单人模式间明确选择。', [
        ('无尽单角色与三人 Arcade', '想多看到几位回归角色。你带影二先打一把无尽，还是选三个人走普通街机？',
         [('用影二进无尽，想顺着同一个人的节奏玩下去', 't'), ('三人走街机，想看看能在什么背景碰到哪些队', 'i')], 'ROSTER STORE PC'),
        ('无尽结束后再挑战或改去试规则', '一趟无尽刚结束。你再开一把看能不能走得更远，还是去单人试试 Ultimate 的一项设置？',
         [('再打无尽，想和刚才的场数比一比', 'game_recording'), ('去试 Ultimate，只换一项看看手感会怎么变', 'creative_edit_trial')], 'STORE MODE GAUGE'),
        ('记阵容名字或直接重来', '无尽遇到几个平时不碰的角色。结算以后你先记下他们的名字，还是马上再来一轮？',
         [('先记名字，下次选人我想逐个试', 'game_recording'), ('马上再开，想保住连着打下去的节奏', 't')], 'PC ROSTER'),
    ]),
    ('同屏换规则谁先来', '围绕本地两套系统和首领名单，设计各自不同的约法。', [
        ('各坚持规则或抽一个新组合', '本地打了三轮，各自都没换规则。你提议两人试一样的 Ultimate，还是接着各用各的？',
         [('一起试新的，想聊同一套为什么手感还不一样', 'r'), ('照旧，刚刚才把对方的节奏看熟', 't')], 'MODE DUO'),
        ('朋友想体验老队或扩大阵容', '朋友只认得草薙京他们。你先用他熟的三位示范一局，还是让他挑一个 FE 才能在名单里看到的角色？',
         [('先用熟队，方便他认出局里每个人', 'r'), ('让他挑回归角色，想看谁最先引起他的兴趣', 'i')], 'ROSTER DUO'),
        ('本地比较量表还是比较出场', '只剩一局。朋友想换 Extra 量表，你想把克劳萨调到开场。你先同意哪种试法？',
         [('先试朋友的量表，打完听他说手感哪儿不同', 'r'), ('先换克劳萨到开场，想确认自己刚想到的变化', 'f')], 'GAUGE ROSTER DUO'),
    ]),
    ('那次最像自己选的规则', '回顾独有三项设置形成的真实操作和屏幕记忆。', [
        ('自己配到顺手或预设反而合适', '回想第一次打顺的 FE 对局，你用的是自己配的 Ultimate，还是一开始就熟的预设？',
         [('自己配的，记得一项一项换到顺手', 'creative_edit_trial'), ('预设，想起来最清楚的反而是很自然就接上了', 't')], 'MODE GAUGE'),
        ('数格子还是手动攒到亮起来', '回想屏幕下方，你更容易想起 Advanced 一格格亮，还是 Extra 能自己攒的那种节奏？',
         [('一格格亮，我喜欢一下就知道剩几个', 'management_status_review'), ('自己攒，喜欢挑时机带一点停顿的感觉', 'p')], 'GAUGE MODE'),
        ('原地闪身或一小步的手感', '你还记得第一次改 Ultimate 时，哪个更让手觉得跟以前不同？',
         [('原地闪身，原来不用一下离开站的位置', 'i'), ('一小步前跃，原来走到眼前的节奏可以变', 't')], 'MODE'),
    ]),
    ('最记得哪个首次遇见', '分别回想新增首领队、暴走乱入和熟角色与回归角色同屏。', [
        ('三位 96 首领与一次暴走乱入', '一边是 96 首领队同台，一边是八神或莉安娜的暴走乱入。哪次更像你记得的 FE？',
         [('首领队的登场，看到三个老面孔一起出现特别有感觉', 'a'), ('暴走乱入，平常那一轮突然变了', 'i')], 'ROSTER STAGES ARCADE'),
        ('见藤堂香澄还是老队再次连胜', '朋友问这版有什么新鲜，你会提到第一次用藤堂香澄，还是那支熟队再次连胜的一把？',
         [('提香澄，这版让我终于试了那个名字', 'i'), ('提老队，重新找到熟悉的节奏让我比较想讲', 't')], 'ROSTER TRAILER DUO'),
        ('遇到一个角色和学会一套设置', '隔一阵想起这版，你先记得单人终于见到大蛇，还是终于配出了自己常用的规则？',
         [('见到大蛇，想起那场到来时还挺意外', 'i'), ('配出规则，后来每次选人都知道这套适合我', 'creative_edit_trial')], 'BG ROSTER MODE'),
    ]),
    ('哪张舞台和哪段声最有印象', '从 FE 真实 2D 图景和本体 BGM 追问音画偏好。', [
        ('香港街景和首领队看台', '给朋友看一张最终版背景，你会挑很热闹的香港街景，还是 96 首领队的看台？',
         [('香港街景，街上的小细节还想再看', 'a'), ('首领队看台，想让他注意台下那些人', 'navigation_information_review')], 'STAGES TRAILER'),
        ('乡村熊猫或不停变的回合背景', '中国乡村那张图，想起得最快的是第一回合的熊猫，还是打到后来天色慢慢变了？',
         [('熊猫，一看到就知道是哪张背景', 'a'), ('天色，后来才注意到每回合画面会有变化', 'navigation_information_review')], 'BG TRAILER'),
        ('老英雄队旋律或美国运动队曲', '《FUNKY ESAKA》和美国运动队的《SLUM No.5》都听过的话，哪首一响就让你想到那队？',
         [('《FUNKY ESAKA》，几句旋律就想起老英雄队', 'a'), ('《SLUM No.5》，我更容易顺着这首回忆起当时那盘', 'game_recording')], 'MUSIC'),
    ]),
    ('哪种一局更值得记下来', '比较 98 FE 的完美回合、无续关或本地设置结果。', [
        ('无续关通关或练习终于找对', '终于在 Arcade 不续关打完，和终于摸清自己适合的量表，哪件你更愿意记下来？',
         [('不续关打完，想记住那次每一轮都接住了', 'f'), ('摸清量表，以后开局不用再来回改它', 'management_status_review')], 'ARCADE MODE'),
        ('同屏朋友换系统或自己多清一项', '这一晚最好玩的，是朋友突然说想试 Ultimate，还是一个人终于清掉三十项里卡着的那题？',
         [('朋友想试，刚好可以用同一个规则互相看看', 'r'), ('清掉那题，终于能把它从待做里划掉', 'f')], 'DUO MODE PC'),
        ('Perfect 和偶遇陌生规则', '想把最有意思的一盘讲给朋友，你会挑拿到 Perfect，还是对方选了你没见过的混搭？',
         [('挑 Perfect，会讲平时容易漏的地方那次刚好没丢', 't'), ('挑混搭，没料到跑动和气槽还能那样配', 'i')], 'ARCADE DUO MODE'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'KOF98FEPC{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (number + index) % 2 == 0:
            options = options[::-1]
        variants.append(dict(id=f'{slot_id}.{suffix}', scene=label, text=prompt,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'KOF98FE_{ref}' for ref in references.split()], modes=[],
                             options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                                      for i, (option, signal) in enumerate(options)], design_purpose=purpose,
                             interpretation_boundary='按本人在 Steam Windows《拳皇98 UM 最终版》实际玩过的规则和角色作答。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(id='kof98umfepc', title='拳皇98 UM 最终版', game_ids=['steam-222420'],
              scope='Steam 原生 Windows Final Edition 的最终版阵容、Ultimate 三项、30 项挑战和本地模式。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
              player_trial='not_performed', status='released_exploratory',
              editorial_notes=['Steam 版名为 THE KING OF FIGHTERS ’98 ULTIMATE MATCH FINAL EDITION。保留拳皇98 UM FE、拳皇98：终极对决 最终版等搜索通称。游戏未列简中，简中评测超过 50。',
                               '题面全部限定最终版平衡、菜单和本地体验，不用原版 Neo Geo 模式、手游、PS2 立体背景或其他 UM。',
                               '12 道专属与 4 道通用，最多补问 2 道；两个真实替换可连续使用。'],
              modes=[dict(id='default', label='拳皇98 UM 最终版 · Steam PC', initial_variants={})],
              slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)])]
