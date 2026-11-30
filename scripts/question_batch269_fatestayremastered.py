"""Fate/stay night REMASTERED, Steam Windows edition (2396980)."""

from question_authoring import SIGNALS, pack, source


def _source(key, title, url, kind, supports, limits):
    return {
        **source('FS269_' + key, title, url, kind, supports, limits),
        'checked_at': '2026-12-01',
    }


SOURCES = [
    _source('PC', 'Steam 简中商品页：Fate/stay night REMASTERED',
            'https://store.steampowered.com/app/2396980/Fatestay_night_REMASTERED/?l=schinese',
            'official_product', '2024 年 Steam Windows 正文、简中与日语语音|冬木、卫宫士郎、Saber 和圣杯设定',
            '限 Steam 原生复刻版正文；不覆盖 2004 版、动画或其他 Fate 作品。'),
    _source('ANIPLEX', 'Aniplex 官方：版本沿革',
            'https://www.aniplex.co.jp/lineup/fate-sn-game/', 'official_product',
            '以 2012 PS Vita Réalta Nua 为基础，复刻再布局至 16:9 并加入简中和英文|2024 Steam',
            '旧版路线操作和复刻版设置不混用。'),
    _source('FATE', 'TYPE-MOON：Fate 路线介绍',
            'https://typemoon.com/products/f-sn/introduction/fate/', 'official_story_reference',
            '士郎童年、切嗣与正义的理想|冬木、圣杯仪式、士郎和 Saber 签下契约',
            '只用叙事背景和人物动机。'),
    _source('UBW', 'TYPE-MOON：Unlimited Blade Works 路线介绍',
            'https://typemoon.com/products/f-sn/introduction/ubw/', 'official_story_reference',
            '远坂凛的家族责任、红衣 Archer|凛和士郎的关系及 Archer 对士郎理想的质疑',
            '用于角色和路线差别，不复制台词。'),
    _source('HF', 'TYPE-MOON：Heaven’s Feel 路线介绍',
            'https://typemoon.com/products/f-sn/introduction/hf/', 'official_story_reference',
            '间桐樱与日常，士郎对理想与守护的取舍|Rider 与其他路线相比的重要性',
            '只使用日常、人际与阅读主题。'),
    _source('CAST', 'TYPE-MOON：间桐樱角色介绍',
            'https://typemoon.com/products/f-sn/character/10/', 'official_character_reference',
            '间桐樱与士郎、卫宫家的日常', '用于人物关系，不引用角色原文。'),
    _source('CN', 'Steam 简中复刻版实玩：全成就与流程',
            'https://steamcommunity.com/sharedfiles/filedetails/?id=3306112330&l=schinese',
            'firsthand_gameplay_reference',
            '第一天的功课、学生会、藤姐及送樱，Fate 线第4至8天的询问、公园和卫宫邸|UBW 的学校、日式早餐、道场及两个结局，HF 的招待伊莉雅、Rider 的用餐对话与两结局|流程图、节点跳转、老虎道场、Last Episode 和结局清单',
            '选项用自己的话简述。按路线上已解锁的节点，不用猜测的好感值。'),
    _source('ROUTES', '复刻版实玩：NookGaming 分日记录',
            'https://www.nookgaming.com/fate-stay-night-remastered-walkthrough-guide/',
            'firsthand_gameplay_reference',
            '三线解锁顺序、Fate 日常与动机问题|UBW 的道场和终局分歧、HF 的日常取舍|手动存档与流程图可用于重返分歧',
            '只取复刻版；用原创建议概述行动。'),
    _source('ALT', '复刻版实玩：Otaku Lair 分支核对',
            'https://www.otakulair.com/english-visual-novel-walkthroughs/fate-stay-night-remastered-walkthrough-type-moon-fuzz-inc-aniplex-inc/',
            'firsthand_gameplay_reference',
            'Fate 在家或公园的选择、同意收留伊莉雅后的午饭选择|UBW 放学去向、HF 家务和对伊莉雅的邀约|结局复访及 Last Episode',
            '不以攻略推荐路线给题目设正确答案。'),
    _source('UI', 'Noisy Pixel 复刻版实玩：流程图、声音设置和鉴赏菜单',
            'https://noisypixel.net/fate-stay-night-remastered-review/', 'firsthand_gameplay_reference',
            '流程图、音乐播放、结局清单、自动存档设置、声音平衡|老虎道场由藤村大河和伊莉雅解说，也可略过',
            '不推定旧版的菜单、按钮或额外玩法。'),
    _source('REPLAY', 'Steam 玩家实测：重读序章与快进已读文本',
            'https://steamcommunity.com/app/2396980/discussions/0/599643530220070020/',
            'firsthand_gameplay_reference',
            '流程图可访问序章，已读快进|游戏内流程图与鉴赏流程图的存档限制不同',
            '回看与存档分开设问，避免把鉴赏重播当作当前进度。'),
    _source('PLAY', '简中 Steam 复刻版实玩：三线分段与 Last Episode',
            'https://www.bilibili.com/video/BV1YU411U7Uz/', 'firsthand_gameplay_reference',
            '官方中文全语音实玩的路线分段，UBW 的儿时理想与三线命名|Fate 的 Last Episode',
            '以公开分段为复核，不照抄字幕或视频画面。'),
]


def _slot(number, topic, purpose, cases):
    variants = []
    for index, (scene, text, references, choices) in enumerate(cases):
        offset = (number + index - 1) % len(choices)
        options = choices[offset:] + choices[:offset]
        variants.append({
            'key': ('V1', 'ALT1', 'ALT2')[index],
            'text': text,
            'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': ['FS269_' + key for key in references.split()],
            'modes': [],
            'options': [
                {'id': chr(65 + position), 'label': label, 'signal': SIGNALS.get(signal, signal)}
                for position, (label, signal) in enumerate(options)
            ],
            'design_purpose': purpose,
            'interpretation_boundary': '只记录这次路线或阅读的取舍，不把游戏内好感值及结局当作答案分。',
        })
    return {'number': number, 'scene': topic, 'variants': variants}


PACKS = [pack(
    'fatesn269', 'Fate stay night 重制版', ['steam-2396980'],
    '《Fate/stay night REMASTERED》2024 年 Steam Windows 本体',
    [
        _slot(1, '共通篇第一天的日常', '用实际小选择区分熟悉的作息、身边的人和已有安排。', [
            ('放学打工或帮学生会', '开场第一天下午，士郎可以去打工，也可以给学生会帮忙。你会选哪个？', 'CN ROUTES ALT',
             (('照原安排去打工', 'g'), ('先去学生会帮忙，看他们缺什么人手', 'r'))),
            ('院子的功课和厨房帮忙', '第一天早上，士郎能继续自己的功课，也能先去给樱帮忙。你会选哪件？', 'CN ROUTES CAST',
             (('把早上的练习做完', 't'), ('去厨房和樱一起忙', 'h'))),
            ('晚饭后的三种去向', '第一天吃完晚饭，樱正要回去，藤姐还在屋里。你会怎么选？', 'CN ROUTES ALT',
             (('送樱回家，和她走一段', 'r'), ('留下来和藤姐玩', 'h'), ('回去休息，让一天到此为止', 'y'))),
        ]),
        _slot(2, '看清真相之前先留哪一档', '比较保留线索、当前进度和重访问法。', [
            ('午饭之后谈起投影', 'Fate 线说到投影魔术，士郎接下来还能问得更细。你想把档留在哪儿？', 'CN ALT',
             (('留在提问前，下次能换个问题', 'p'), ('听完解释再存，下次直接接着读', 'g'), ('保持现有进度档，真想回来时再用流程图', 'navigation_information_review'))),
            ('回家或公园的去向', 'Fate 线第8天能直接回卫宫邸，也能绕去公园。只空出一个档位，你怎么用？', 'CN ROUTES ALT',
             (('存在选之前，以后试试没走那边', 'w'), ('走完想看的那一段再存', 'g'), ('沿用现有进度档，想补时去流程图找', 'navigation_information_review'))),
            ('开场凛与红衣从者', '凛在序章召来 Archer。眼下要退出，你打算下次从哪里读起？', 'UBW UI REPLAY',
             (('在这里手动存，下次继续当晚的事', 'g'), ('下次直接在流程图重看序章开头', 'p'), ('听完凛和 Archer 这段对话再停', 's'))),
        ]),
        _slot(3, '士郎会把话跟谁说', '区别角色立场、愿意求助与对对方动机的关注。', [
            ('凛提出联手', 'Fate 线第4天，凛来卫宫邸提出联手。还在第一次读这条线，你会怎么选？', 'CN ROUTES FATE',
             (('答应合作，让两个人一起弄清局面', 'r'), ('先单独承担，看看士郎怎么应付', 'i'))),
            ('樱线开口请凛帮忙', 'HF 线第9天，凛问士郎打算怎么办。轮到你选，要请她帮忙吗？', 'CN ROUTES HF',
             (('需要远坂帮忙，先把话说开', 'r'), ('先由士郎自己处理', 'i'))),
            ('在学校的 Saber', 'UBW 线有一段放学后的空当，士郎能留在弓道场，也能带 Saber 看校园。你偏哪边？', 'CN ALT ROUTES',
             (('留在弓道场，先看看这里还有什么事', 'g'), ('带 Saber 在学校转转，看看她怎么打量这里', 'r'))),
        ]),
        _slot(4, '卫宫家的日常选择', '看玩家倾向照顾人、恢复作息还是找未见的片段。', [
            ('余下的面包不够', 'UBW 线一早发现没面包了，士郎能改做日式早餐。你更想怎么看这段？', 'CN ROUTES ALT',
             (('选日式早餐，看看这一家今早吃什么', 'h'), ('这次先顺着自己原来的选法，以后再重读', 's'), ('先存下这儿，过后回来试另一种早晨', 'w'))),
            ('伊莉雅是否来做客', 'HF 线第7天，士郎在回家路上遇到伊莉雅。有机会请她来家里，你会怎么选？', 'CN ROUTES ALT',
             (('请她来，想看她坐到饭桌边会怎么说', 'r'), ('只当面谈谈，先别把她带回家', 'y'))),
            ('Fate 线收留伊莉雅之后', 'Fate 线里伊莉雅留下来之后，士郎到了午饭选择。你想先怎么安排？', 'CN ALT',
             (('先去吃午饭，让几个人恢复平常的节奏', 'h'), ('这顿先略过，接着处理还有的事', 'g'))),
        ]),
        _slot(5, '遇见老虎道场后怎么继续', '区分看解释、主动复试、对分支归纳的兴趣。', [
            ('第一个分支走到坏结局', '第一次在 Fate 线遇到坏结局，游戏给出老虎道场的入口。你先点哪里？', 'CN UI',
             (('进道场，看看藤姐和伊莉雅会怎么点评', 'r'), ('回到上一组选项，换个办法自己试', 't'), ('看流程图，先弄清是哪里分开了', 'p'))),
            ('实际跳回失手那一段', '已经听完一回老虎道场，你发现手里还有更早的档。下一次想从哪儿重读？', 'CN ALT UI',
             (('从更早的档开始，看之前的交流有没有影响', 'p'), ('用游戏的返回选项先修正离结局最近的选择', 'g'))),
            ('鉴赏里的结局清单', '解锁了几个老虎道场后，你打开结局清单。接下来更想做什么？', 'CN UI',
             (('记住空位，留到之后有空找齐', 'c'), ('重看一个记得好笑的点评', 'h'), ('回当前存档，把主线往下读', 'g'))),
        ]),
        _slot(6, '用流程图重读早先的日子', '观察想核对分叉、重听一个人或避免反复读相同内容。', [
            ('通关 Fate 后找第3天', 'Fate 线通关后，第3天多出一个决定去向的选项。回前段时你会怎么读？', 'CN ROUTES REPLAY',
             (('跳到已开放的附近节点，重点看差别', 'p'), ('从开头重读，看看这几天的关系是怎么铺的', 's'), ('重开时快进已读的段落，遇到新内容再停', 'g'))),
            ('UBW 第15天回看去向', 'UBW 线第15天，能去道场看看 Saber，也能和凛商量接下来的事。准备试另一边时怎么做？', 'CN ROUTES ALT',
             (('进流程图找第15天的出发点', 'navigation_information_review'), ('读我之前存的档，一路看下来再改选', 'y'), ('先停下，想想前面为什么老去找其中一个人', 'r'))),
            ('两次送樱的片段', '你在晚饭后选了送樱，后来发现共通篇不止一段送樱回家的场景。你最想怎么回看？', 'CN ALT REPLAY',
             (('在流程图找已见的段落，对照两人说了什么', 'p'), ('有别的版本等后续走到再读，先接着当前一线', 'g'), ('单独重听记得最清楚的那一段', 'a'))),
        ]),
        _slot(7, '跟画面和声音读', '用有声阅读区分留意人物、背景音乐或文字进度。', [
            ('言峰在教会讲规则', '言峰在教会解释御主和从者，你已经读完屏上的字。他还没说完时你会怎么办？', 'PC FATE UI',
             (('等他说完，就想听那种平静的语气', 'a'), ('先翻下一段，把规则的来龙去脉串起来', 'p'), ('在这里缓一缓，想士郎听到这些会怎么想', 'r'))),
            ('UBW 序章夜里的凛', '凛带 Archer 走过夜里的冬木，你想让语音听得更清楚。你会怎样用设置？', 'UBW PC UI',
             (('稍微压低背景音乐，让人声出来', 'a'), ('保留音量，只在两人交谈处等说完再翻页', 'r'), ('维持原设置，读完一整段再停', 's'))),
            ('鉴赏里听到走过的章节', '读完 Fate 线，鉴赏里有了听过的曲子。还有时间回味一会儿，你会选做什么？', 'PC ANIPLEX UI',
             (('用音乐播放听一首记得清楚的曲子', 'a'), ('从流程图重看那首曲子出现时的事件', 's'), ('先查结局清单，理一下还想补哪段', 'c'))),
        ]),
        _slot(8, '一段已经完整读过以后', '区分重看、补内容和按自己的节奏让结局落定。', [
            ('先不跟攻略走第一线', '第一次拿到 Fate 的主线结局，流程图还留了分支。今晚只够再读一段，你选什么？', 'FATE CN UI',
             (('重读最想再听一次的 Saber 对话', 'r'), ('回分歧点补一段没见过的内容', 'c'), ('先让这个结尾留一晚，下次再开下一线', 's'))),
            ('樱的两个结局都读过', 'HF 的普通结局和真结局都读过了。你回到鉴赏菜单，会先做哪件事？', 'HF CN ALT UI',
             (('对照清单，想想同一个故事怎么收出了两种味道', 'p'), ('回看我更舍不得的结尾', 'r'), ('看流程图还有没有漏读的日常', 'c'))),
            ('最后一篇在标题出现', '主菜单亮出 Last Episode，你暂时只够读一小段。会怎么安排这次返回？', 'CN ALT PLAY',
             (('先读 Last Episode，想看故事如何续上', 's'), ('先回顾 Saber 线结尾，下次完整读这一篇', 'p'), ('今天先收下这个解锁，留到有整段时间再开', 'y'))),
        ]),
        _slot(9, '最早让你在意的东西', '回忆吸引继续阅读的关系、世界规则或叙述对照。', [
            ('士郎和切嗣的约定', 'Fate 线读到士郎记起切嗣，你最想随着这份旧约往后看什么？', 'FATE PC',
             (('他还会记得养父哪些没有说完的话', 'r'), ('长大后的他会怎么实践童年的理想', 's'), ('童年在冬木发生的事跟今天有什么关系', 'p'))),
            ('Archer 不像凛预想的从者', '凛召来的不是她原先期待的那一类从者。回想序章，你对什么印象最深？', 'UBW ALT',
             (('她明明很有把握，却得和 Archer 重新磨合', 'r'), ('不知道 Archer 的真名，让我一直留意细节', 'p'), ('凛和红衣 Archer 在冬木夜色里的对照', 'a'))),
            ('Saber 第一次在卫宫邸出现', 'Saber 刚在卫宫邸出现时，哪一点最让你想把这条故事读下去？', 'FATE PC',
             (('想知道这名陌生骑士究竟是谁', 'p'), ('想看士郎接下来会怎么和她相处', 'r'), ('那个一眼就能认出来的夜晚和构图', 'a'))),
        ]),
        _slot(10, '几条路线关心的不一样', '看选手记住的是同一设定下的人际变化、伏笔或道德取舍。', [
            ('红衣 Archer 质疑理想', 'UBW 线上 Archer 开始质疑士郎想成为怎样的人，哪部分最让你想停下来看？', 'UBW PLAY',
             (('他为什么对士郎的理想反应那么强烈', 'p'), ('士郎被这么说以后怎样面对自己', 'r'), ('这几句怎么接回儿时那个理想', 's'))),
            ('Saber 对圣杯的心愿', 'Fate 线里，士郎想了解 Saber 为什么追求圣杯。后来回想起来，你更在意什么？', 'FATE CN ROUTES',
             (('她当时想托付给圣杯的是什么', 'r'), ('几个御主和从者对愿望各有理解', 'f'), ('两人的相处为何必须说到各自的愿望', 'p'))),
            ('Rider 也能被问到晚饭', 'HF 里士郎会问 Rider 吃不吃饭。这个小问题，哪一点让你印象深？', 'HF CN ALT',
             (('从者突然出现在普通的吃饭话题里', 'h'), ('那个原先没弄清立场的人可以坐下来谈了', 'r'), ('对照别的路线，他们之间的距离变了不少', 'f'))),
        ]),
        _slot(11, '流转到下一线时的兴趣', '区分追同一人物、整理路线差别和珍惜不必齐全的阅读。', [
            ('凛线两个结局回看', 'UBW 的两个结局都解锁了，哪种回看更有意思？', 'UBW CN ROUTES',
             (('从相近的安排出发，对照后段哪些事变了', 'p'), ('只回看我最喜欢的那一边', 'r'), ('按结局清单确认两个节点都留在里面', 'c'))),
            ('樱经常到卫宫家', '从共通篇看到 HF，樱来卫宫家的日常有了别的分量。你回头最想补读哪种场面？', 'HF CAST CN',
             (('两人还没把事情说开时的早饭', 'h'), ('第一次从走路和吃饭里察觉樱有心事', 'r'), ('同一件小事在不同路线换了说法的地方', 'f'))),
            ('Saber 说明她从哪里来', 'Fate 线第4天，士郎有机会问 Saber 的来历。哪种内容更让你想往后读？', 'CN ALT FATE',
             (('她怎么回应第一次有人认真问起这件事', 'r'), ('问完后有什么线索能和初次见面接上', 'p'), ('下一段两个人能不能更自在地聊下去', 's'))),
        ]),
        _slot(12, '隔几天还会想起什么', '从生活片段、舞台声音或回访余韵看留下的印象。', [
            ('正事之外的老虎道场', '通关后，想起藤姐和伊莉雅在老虎道场对你说话。你最愿意重看它的哪部分？', 'CN UI',
             (('两个人一唱一和，把前一幕的紧张打断', 'h'), ('听她们怎么提醒我前面的地方漏想了什么', 'p'), ('不同坏结局后还能遇到不同的点评', 'c'))),
            ('樱线第六天的下午', 'HF 线第6天午饭后，士郎可以出门买东西，也可以留着看电视。这个空当你最喜欢什么？', 'CN ALT',
             (('在卫宫家歇一会儿，听听平常在说什么', 'h'), ('能跟着士郎看这一带平常是什么样', 'w'), ('看两个不起眼的选择把这天下午带到哪里', 'p'))),
            ('最后一篇把开头带了回来', '看过 Last Episode 再想第一次见到 Saber，你更想记住什么？', 'CN PLAY FATE',
             (('两个人一直牵挂着什么', 'r'), ('开头的相遇到后来才读出的含义', 'p'), ('标题和最后的画面收在一起的感觉', 'a'))),
        ]),
    ],
    notes=(
        '每槽有一个主情境及两个独立替换。成立的剧情分歧限 Steam 复刻版，阅读方式用流程图、存读档、音量与鉴赏。',
        '保留共通篇和 Fate 早期替换。UBW、HF、结局比较及 Last Episode 按玩家已经解锁和体验为前提。',
        '中文角色名参照商店、官方资料与简中实玩。选项是原创概述，限日常、人际和阅读取舍。',
    ),
)]
