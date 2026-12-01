"""《统一指挥2》Windows 标准本体专属题。"""

from question_authoring import pack, source, three_situations


MANUAL = ('https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/809230/'
          'manuals/Manual_-_Unity_of_Command_II_-_Revision_9.pdf?t=1766299389')
SOURCES = [
    source('UOCII_CN', '2x2 Games 标准版本体 Steam 简中页',
           'https://store.steampowered.com/app/809230/Unity_of_Command_II?l=schinese', 'official_store',
           '2019 Windows、官方简中标题、单人、工坊和本体场景编辑。'),
    source('UOCII_BASE', '官方版本九手册的进入和游戏菜单', MANUAL, 'official_product',
           '预设关卡、成就、编辑工具、游戏内信息和战役进度。'),
    source('UOCII_CONF', '官方版本九手册的会议、卡片与计分', MANUAL + '#page=67', 'official_product',
           '威望、司令部等级、卡片退回、会议重设、特定战役分支、回合目标和章节成绩。'),
    source('UOCII_TUT', '2x2 Games 免费教程更新',
           'https://unityofcommand.net/blog/2021/04/20/developer-diary-29/', 'official_release',
           '六关练习、T 分队教程战役与从路易斯安那到突尼斯、会议、额外回合与可选目标。'),
    source('UOCII_VE', '2x2 Games 正式发布的 V-E Day 本体更新',
           'https://unityofcommand.net/blog/2020/05/07/v-e-day-update/', 'official_release',
           '胜利在西方、霸王行动短战役、市场花园之后的架空线路和地中海场景。'),
    source('UOCII_MAP', '2x2 Games 本体战役官方流程图',
           'https://unityofcommand.net/wp/wp-content/uploads/2020/05/UoC2_scenario_chart.pdf', 'official_product',
           '瓦迪阿卡里特、会议、地中海章节、诺曼底与后续的标记及分支。'),
    source('UOCII_REV', '2x2 Games 正式更新的重开和编辑器说明',
           'https://unityofcommand.net/forums/viewtopic.php?t=9272', 'official_release',
           '战役在规定条件可退回上一场会议，编辑器与单位卡信息均已实装。'),
    source('UOCII_BRANCH', '2x2 Games 开发者对本体可选目标的答复',
           'https://unityofcommand.net/forums/viewtopic.php?t=12244', 'developer',
           '有些可选目标只影响奖励；能改变本体后续计划的目标会写进战役图。'),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ('enter', '在三个可验证的入口选择学习、短战役或长期进度。', (
        ('刚打开统一指挥2。你先玩单关教程、T 分队短战役，还是直接进西线本篇？', '先做几关基础教程|走一遍 T 分队的小战役|直接开西线本篇', 't q w', 'UOCII_CN UOCII_BASE UOCII_TUT UOCII_VE'),
        ('霸王行动的短战役已开了个头。今晚接着玩，还是先用一关教程把操作找回来？', '继续正在玩的诺曼底|先用教程找回操作', 'q t', 'UOCII_VE UOCII_TUT'),
        ('路易斯安那教程已过。你接着玩 T 分队，还是回单关再弄清一个面板？', '接 T 分队的下一章|回单关把面板用熟', 'g t', 'UOCII_TUT'),
    )),
    ('conference', '在会议屏上用实际的游戏稀缺资源权衡。', (
        ('会议上的威望只够一项。你先买卡、升司令部，还是把点数留到后来？', '买眼下那张想试的卡|把点数给司令部升级|留下威望，之后再花', 'b g y', 'UOCII_CONF'),
        ('看到会议面板里第一次出现少见的卡，你会先翻说明，还是照原计划升级？', '先看卡面写了什么|按原先安排升司令部', 'p q', 'UOCII_CONF UOCII_TUT'),
        ('第一次给 T 分队分威望，买完有点拿不准。重置会议试另一套，还是确认往下玩？', '重置会议，再配一次|确认现在的安排', 'b f', 'UOCII_CONF UOCII_TUT'),
    )),
    ('cards', '根据卡槽或下一章选择先知道规则还是保留已有方案。', (
        ('会议上卡槽已经满了。看到有兴趣的新牌，你换掉手里一张，还是留现在这套？', '退一张旧牌，试试新的|保留已经熟悉的牌', 'i h', 'UOCII_CONF'),
        ('一张牌还没用过。下一关开始前，你会把说明看明白，还是先把目标看清再说？', '先读这张牌的说明|先打开本关的目标页', 'p q', 'UOCII_CONF'),
        ('教程战役学完怎么买卡。接正式战役时，你会照着练习买，还是挑一张没见过的？', '先用教程里学会的|试个卡面不熟的新选择', 't w', 'UOCII_CONF UOCII_TUT'),
    )),
    ('screen', '从会议和关卡内不同的信息面板选先看的内容。', (
        ('瓦迪阿卡里特这关刚结束。你先看计分页哪里丢了分，还是点进下一章？', '翻计分页看看哪里有差|先接时间线的下一关', 'p s', 'UOCII_CONF UOCII_MAP'),
        ('打开诺曼底部分的战役图，你会先看一串章节怎样连，还是回到眼前那一关？', '先把战役图看明白|先玩眼前这一关', 'y q', 'UOCII_MAP UOCII_VE'),
        ('目标页和计分页都能随时切。你平常先开哪个？', '先开目标页，记清此局要做什么|先看当前得分在哪些项', 'q k', 'UOCII_CONF'),
    )),
    ('time', '用本作附加回合与关卡标记做实际时间分配。', (
        ('最后一轮没做完。允许用威望延长时，你愿意换一回合，还是重开这关？', '花威望，多打一个回合|重开，试试能否按时完成', 'q t', 'UOCII_TUT'),
        ('必做目标已过，可选图标还没亮。你再留一会儿，还是趁手进下一关？', '把可选目标也补亮|接下一关，保留现在结果', 'c q', 'UOCII_CONF UOCII_TUT'),
        ('还有一关没达成预计分数。用手头的进度继续，还是退到上次会议改安排？', '接受结果，沿现在的进度玩|退回会议改一遍配置', 'f y', 'UOCII_CONF UOCII_REV'),
    )),
    ('path', '明确区分西线正篇的章节安排与架空线。', (
        ('重开西线时，你会补从北非起头的篇章，还是直接从霸王行动开始？', '把北非到西线的过程补上|直接玩最想重看的短篇', 's q', 'UOCII_VE UOCII_MAP'),
        ('市场花园之后出现架空计划。你想点开它，还是留在原来的线路？', '看看架空线后面是什么|沿原来的线路继续', 'w s', 'UOCII_VE UOCII_BRANCH'),
        ('本体战役图上有条没点亮的线。你会检查哪一关漏了分支，还是把正在玩的线走完？', '沿战役图找分叉条件|先走完当前这条线', 'p q', 'UOCII_MAP UOCII_BRANCH'),
    )),
    ('editor', '在本体小场景和后续体验间分配单人时间。', (
        ('玩过突尼斯的教程收尾，想再来时，你重开练手，还是换到本体同地区的篇章？', '重开那张图把它玩熟|去正式战役看另一段', 't w', 'UOCII_TUT UOCII_MAP'),
        ('第一次打开场景编辑器，你会复制一张关卡看看结构，还是从空地图试做？', '用现成关卡看看怎么组织|从空地图试自己的布局', 'p i', 'UOCII_BASE UOCII_REV'),
        ('工坊看到一关想试，西线也快开新会。你今天先玩一张图，还是延续长战役？', '先试一关独立的工坊图|先把自己的会议推进', 'w g', 'UOCII_CN UOCII_CONF'),
    )),
    ('medals', '在明确的结果展示和继续游戏之间做取舍。', (
        ('战役图上刚多出一枚里程碑奖章。你先点开看看，还是接下一段？', '看清这枚奖章因什么而来|先进入下一段战役', 'c q', 'UOCII_CONF'),
        ('同一关的成绩写回了战役图。你想先看看前后几关对比，还是安排下一场会议？', '看看分数和以前差在哪|接着给下一段分威望', 'k y', 'UOCII_CONF'),
        ('T 分队课里学到的一个动作还不太顺。再练一次，还是切到正式战役试？', '先在教学里再试一遍|在本体故事里接着用', 't i', 'UOCII_TUT UOCII_BASE'),
    )),
    ('memory', '回想会议、目标或地形的游戏感受。', (
        ('回想第一场会议，你记得更清的是卡片一张张落下来，还是威望第一次够升级？', '那些一下出现的卡片|第一次安排威望做升级', 'c g', 'UOCII_CONF UOCII_TUT'),
        ('从北非玩到诺曼底，印象深的是地图换了面貌，还是前后章节对应起来？', '六角格上的地形和配色变了|时间线上几段终于接成一条', 'a s', 'UOCII_VE UOCII_MAP'),
        ('领到一个里程碑时，你记的是奖章图案，还是那一关自己用过的路线？', '记得是哪枚奖章亮了|记得是怎么把目标补完的', 'c p', 'UOCII_CONF UOCII_MAP'),
    )),
    ('learned', '回顾实际教学经历中的学习反馈。', (
        ('T 分队从路易斯安那到了突尼斯。你更记得一路进步，还是终于把这一串章走完？', '好几个界面从不懂变熟|完整走完 T 分队这一段', 't q', 'UOCII_TUT'),
        ('额外回合帮你过了一关。后来你高兴的是完成目标，还是想着再打能少用这一次？', '这关终于有了收尾|学会之后想少用一次加时', 'q t', 'UOCII_TUT'),
        ('拿到西线的分支标记，你记住的是打开了新内容，还是弄懂几章如何接上？', '终于有一条新线能玩|看懂这几关怎么连起来', 'w p', 'UOCII_MAP UOCII_BRANCH'),
    )),
    ('style', '在回顾分数和部件时区分不同满足感。', (
        ('重看一次通关成绩，你是想知道分差在哪，还是专门数自己收过的里程碑？', '翻看每关差在什么地方|把点亮过的里程碑数一遍', 'p c', 'UOCII_CONF'),
        ('回看会议买过的牌，你喜欢攒出顺手的组合，还是用了平常不敢买的一张？', '把熟悉的几张搭成一套|试过了一张本来不会选的', 'b i', 'UOCII_CONF'),
        ('在单位卡上看到跟了几章的同一支队伍，你更在意它成长了，还是觉得记录好查？', '带了几章，终于看出成长|界面一眼能把记录对上', 'g y', 'UOCII_BASE UOCII_REV'),
    )),
    ('back', '回想真正会驱动下一次打开游戏的部分。', (
        ('再开统一指挥2，你是想把没走的西线分支打开，还是刷新某一关的成绩？', '继续把缺的剧情线走出来|回同一关，提高之前的分数', 'w k', 'UOCII_VE UOCII_CONF'),
        ('结束一张别人做的图后，你记得更牢的是那个地图的留白，还是想自己也摆一张？', '觉得那张图留的空当有意思|想照着自己做一关', 'a i', 'UOCII_CN UOCII_BASE'),
        ('跟朋友介绍这作，你更想说 T 分队怎样让你学会，还是西线图能分出多少段？', '先讲教程怎么一点点带我|先讲西线由哪些分支组成', 't y', 'UOCII_TUT UOCII_VE UOCII_MAP'),
    )),
]


PACKS = [pack(
    'unityofcommandtwopc', '统一指挥2', ['steam-809230'],
    '2x2 Games 原生 Windows 标准本体，西线、T 分队和已实装的公开免费更新。',
    [three_situations(index, key, purpose, *variants)
     for index, (key, purpose, variants) in enumerate(SCENES, 1)],
    notes=('不依赖独立 DLC。题材限游戏的会议、菜单、剧本结构、历史叙事和关卡编辑。',
           '每个位置至少有一条早期或西线基础体感。'))]
PACKS[0]['sources'] = SOURCES
