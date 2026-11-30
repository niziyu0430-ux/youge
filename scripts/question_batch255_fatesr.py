"""Edo, character routes, and planning in the original Fate/Samurai Remnant campaign."""

from question_authoring import SIGNALS, pack


PREFIX = 'FSR1902690'


def reference(key, title, url, kind, supports, limits):
    return {
        'id': f'{PREFIX}_{key}', 'title': title, 'url': url,
        'kind': kind, 'checked_at': '2026-12-01', 'supports': supports, 'limits': limits,
    }


SOURCES = [
    reference('STEAM', '光荣特库摩：Steam 本体简体中文商店页',
              'https://store.steampowered.com/app/1902690/FateSamurai_Remnant/?l=schinese', 'publisher',
              ['Steam App 1902690，Windows 单人', '宫本伊织、Saber、盈月之仪、江户各町'],
              '使用独立本体条目；季票及追加剧情不参与本题包。'),
    reference('PATCH', '光荣特库摩：1.3.2 和此前的免费系统更新',
              'https://www.gamecity.com.tw/fate-sr/update/?a=update20240125', 'publisher',
              ['1.3.2 于 2024-09-20 发布', '杂记本的未读、关联与完成率',
               '地图异传已完成标记、招式宝珠、回想战斗的可操作角色'],
              '只使用本体免费系统；不使用页面同列的三部付费断章。'),
    reference('BUILD', 'Steam Windows 公开分支和本体仓库',
              'https://steamdb.info/app/1902690/depots/', 'store_build_history',
              ['本体 PC public build 15597839'], '与光荣特库摩补丁记录交叉核对公开版。'),
    reference('EDO', '光荣特库摩：城镇、居民、同心和灵地争夺',
              'https://www.gamecity.ne.jp/fate-sr/system/', 'publisher',
              ['浅草、吉原、神田、赤坂', '摊子、商店、猫狗、居民',
               '同心助之进的委托、无主从者交流、灵地连接和各类剧情事件'],
              '使用探索和叙事机制，省去路线地图和实战打法。'),
    reference('CN', '光荣特库摩：中文系统说明与伊织的架式',
              'https://www.gamecity.com.tw/fate-sr/system/', 'publisher',
              ['地之架式善防御，水之架式段数较多', 'Saber 共鸣绝技及无主从者协力'],
              '只问游戏内架式或角色选择。'),
    reference('MAKERS', 'PlayStation Blog：Omega Force 与 TYPE-MOON 制作访谈',
              'https://blog.ja.playstation.com/2023/09/27/20230927-fatesr/', 'developer_interview',
              ['伊织与 Saber 的同行设计', '江户探索和灵地争夺设计'],
              '用来核验场景与玩法背景；实际选择另据对应流程。'),
    reference('ASAKUSA', 'Altema/Gest：浅草地图原图与调查点记录',
              'https://al-gest.com/fate-sr/fate-sr-asakusa/', 'firsthand_gameplay',
              ['浅草长屋、食摊、猫狗、名所、旧社、瓦版和拾取点'],
              '部分调查点随主线开放；题面按已可见处理。'),
    reference('TRIALS', 'Altema/Gest：江户各町考验记录',
              'https://al-gest.com/fate-sr/fate-sr-town-trials/', 'firsthand_gameplay',
              ['浅草的旧社和摊位，吉原的猫和助之进，御徒町看客及摊位'],
              '不考计数、奖励量或地图坐标。'),
    reference('AKASAKA', 'Altema/Gest：赤坂的调查点与店铺',
              'https://al-gest.com/fate-sr/fate-sr-akasaka/', 'firsthand_gameplay',
              ['赤坂的瓦版、名所、摊位和魔术刀装'], '以已开放的街区与调查点为条件。'),
    reference('KANDA', 'Altema/Gest：神田的调查点与收集品',
              'https://al-gest.com/fate-sr/fate-sr-kanda/', 'firsthand_gameplay',
              ['神田的瓦版、名所、招式宝珠与刀装'], '不考具体数值、地图坐标和物品编号。'),
    reference('SHINAGAWA', 'Altema/Gest：品川地图与赏花客',
              'https://al-gest.com/fate-sr/fate-sr-shinagawa/', 'firsthand_gameplay',
              ['品川有赏花客、瓦版、刀装等'], '仅核对可在本体街区体验的内容。'),
    reference('BOARD', 'Destructoid：实测灵地争夺的回合、路径与礼装',
              'https://www.destructoid.com/fate-samurai-remnant-spirit-font-conflicts-explained/',
              'firsthand_gameplay', ['回合时限、灵地延时、主从分开走', '援护礼装可用于跳至地图点'],
              '只用游戏地图与资源 UI，礼装须已持有且当前可用。'),
    reference('CH3', 'AppMedia：第三章流程、灵地分歧及上野协力',
              'https://appmedia.jp/fatesr/77237999', 'firsthand_gameplay',
              ['小石川盘面可分开操作伊织和 Saber', '上野可召唤无主 Rider 增加行动次数',
               '长屋的等等力／川崎大师分歧', '吉原的武藏异传'],
              '第三章只问去哪一处与如何走盘面；结局分歧另据 ROUTES。'),
    reference('PCPLAY', '简体中文玩家分章节实录：江户异传与两次主线分歧',
              'https://www.bilibili.com/video/BV12C4y1o7nM/', 'firsthand_gameplay',
              ['第三章两条灵地路线', '吉原的武藏异传、第四章的 Saber 异传'],
              '只使用本体分集；视频同列的付费断章不出题。'),
    reference('ROUTES', 'RPG Site 作者实玩：本体四条结局与分歧',
              'https://www.rpgsite.net/feature/14917-fatesamurai-remnant-endings-guide-how-to-get-all-endings-and-the-order-to-get-them',
              'firsthand_gameplay', ['第四章土御门／Assassin', '武藏后盈月选择', '少当家异传可接受或拒绝',
                                     '二周目有新场景并可自动快进已读台词'],
              '场景需要进到明确分歧，选项不带攻略结论。'),
    reference('LOCALE', '巴哈姆特玩家本体各路线及中文杂记本实测',
              'https://forum.gamer.com.tw/C.php?bsn=9009&snA=18830', 'firsthand_gameplay',
              ['等等力、川崎大师、讨伐土御门、追击 Assassin、破坏盈月', '杂记本及盈月录'],
              '用来核对中文菜单及分歧名，对照官方补丁与实玩记录。'),
    reference('WORK', '生臭坊主：魔术工房管理实测',
              'https://bozumemo.blogspot.com/2023/09/workshop.html', 'firsthand_gameplay',
              ['花费钱和素材获得工房技能', '制作援护礼装、炼成宝石、工房管理强化'],
              '功能须已解锁；不使用具体价格、素材数量或概率。'),
    reference('MOUNT', '生臭坊主：魔术刀装类别和工房拆解',
              'https://bozumemo.blogspot.com/2023/10/katana.html', 'firsthand_gameplay',
              ['刀鞘、刀镡、柄卷、目贯有不同数值或效果', '刀装强化及拆解回收素材'],
              '选项以相应项目已经可用为条件，不指定将获得的数值。'),
    reference('SKILL', '玩家实测：伊织地、水等架式的技能树',
              'https://tannbura.com/2023/10/10/%E3%80%90fate-samurai-remnant%EF%BC%88%E3%82%B5%E3%83%A0%E3%83%A9%E3%82%A4-%E3%83%AC%E3%83%A0%E3%83%8A%E3%83%B3%E3%83%88%EF%BC%89%E3%80%91%E5%AE%AE%E6%9C%AC%E4%BC%8A%E7%B9%94%E3%81%8A%E3%81%99/',
              'firsthand_gameplay', ['伊织的地、水架式分别有可点的技能'], '取菜单事实，省去推荐顺序。'),
    reference('DAILY', '生臭坊主：长屋的刀剑保养和雕佛实测',
              'https://bozumemo.blogspot.com/2023/10/buddha.html', 'firsthand_gameplay',
              ['一章刀剑保养小游戏、二章雕佛', '木料、佛像品质、出售和工房材料'],
              '仅使用游戏内菜单与虚拟资源。'),
    reference('CARVE', '玩家完整流程实录：二章雕佛及工房材料',
              'https://www.youtube.com/watch?v=95ZAMaQXaXo', 'firsthand_gameplay',
              ['4:31:47 的雕佛流程', '售卖或留下作为工房改装材料'],
              '只用章节中的本体小游戏；不考小游戏操作步骤。'),
]


SLOTS = [
    ('浅草闲逛', '区分当下的休整、观察街巷和留下街头见闻。', [
        ('在浅草长屋外，伊织刚和 Saber 出门。食摊开着，巷口还有只猫。你先去哪儿？',
         'EDO ASAKUSA', [('去食摊吃点东西再出发', 'g'), ('过去摸摸猫，顺便逛逛那条巷子', 'h')]),
        ('浅草的旧社和一张还没读的瓦版就在两头。你想先去哪边？',
         'ASAKUSA TRIALS', [('拐去旧社，看看以前没走到的角落', 'w'), ('拿起瓦版，读读这条街的事', 's')]),
        ('浅草地图上，名所和一件没拾取的素材都看得见。离开前只绕一趟，你选哪边？',
         'ASAKUSA EDO', [('去看名所，记住这条街的样子', 'a'), ('去拾素材，回长屋就能用', 'g')]),
    ]),
    ('几条城镇考验', '区分跟住一项任务、找店和由遇见的人物决定去处。', [
        ('在吉原，你还差一次摸猫，也能去和助之进说话。城镇考验两项都没做完，你先做哪项？',
         'TRIALS EDO', [('回猫待的地方，把这项做完', 'q'), ('去找助之进，听听他有什么事', 'r')]),
        ('御徒町的看客和摊位考验都没完成。你还有空逛一圈，会先去做什么？',
         'TRIALS EDO', [('找没聊过的看客说话', 'r'), ('顺着街找还没逛的摊位', 'w')]),
        ('回到浅草，助之进有新委托，旧社的考验也还差一处。你先往哪儿走？',
         'ASAKUSA TRIALS EDO', [('先接委托，看看这次要帮谁', 'r'), ('先找最后一座旧社，把浅草这项结掉', 'q')]),
    ]),
    ('灵地棋盘上的一个回合', '区分节点分工、使用礼装和盘面的时间预算。', [
        ('去小石川的灵地盘面上，前方分成两条相连的线。伊织和 Saber 都能动，你怎么走？',
         'BOARD CH3', [('分开走，两个人各连一边', 'y'), ('一起走，先把同一条线接下去', 'h')]),
        ('已经连到上野，可以召无主 Rider 增加行动次数。也能直接走往下一个灵地。你选哪个？',
         'CH3 BOARD', [('召无主 Rider，再排这轮剩下的步数', 'y'), ('直接走，把眼下能连的点先接上', 'q')]),
        ('灵地争夺还剩几回合，手里的援护礼装能跳到前面的点。你现在怎么用？',
         'BOARD WORK', [('现在用礼装，少走几步', 'b'), ('先沿相连的点走，把礼装留着', 'y')]),
    ]),
    ('盈月主线的分岔', '区分在剧情分岔追查对象、路线和角色给出的邀约。', [
        ('第四章末尾，武藏问你接下来怎么办。一周目走到这里，你跟哪条线？',
         'ROUTES LOCALE', [('选讨伐土御门，看主谋这条线怎么收场', 'p'), ('选追击 Assassin，先弄清对方的去向', 'w')]),
        ('第三章回到长屋，伊织得先定下一个目的地。等等力和川崎大师，你更想先去哪儿？',
         'CH3 PCPLAY LOCALE', [('去等等力，跟着香耶这边的线索走', 'r'), ('去川崎大师，从多罗蒂娅那边找人', 'p')]),
        ('少当家的异传里，他问伊织要不要成为他的随从，Saber 在旁边反对。你怎么答？',
         'ROUTES', [('答应，看看这个岔路会演到哪儿', 'i'), ('拒绝，继续走伊织和 Saber 的路', 'r')]),
    ]),
    ('魔术工房的开支', '区分给常用玩法投入、开启新功能和暂存资源。', [
        ('工房里，可以开宝石炼成，也能开援护礼装制作。钱先够开一项，你选哪个？',
         'WORK BOARD', [('先开宝石炼成，给伊织备好施术用的宝石', 'b'), ('先开援护礼装制作，给下一张灵地盘面留办法', 'y')]),
        ('回到魔术工房，钱够做一份礼装，也可以攒给还没点的管理技能。你打算怎么花？',
         'WORK BOARD', [('先做好一份，下次走灵地时带上', 'q'), ('先留下，等凑齐管理技能需要的料', 'g')]),
        ('你能把一件闲置刀装拆成材料，也能先留下它的效果。工房刚开拆解，你怎么处理？',
         'MOUNT WORK', [('拆掉，给手上常用的刀装腾点材料', 'g'), ('把它留着，想换搭配时还能用', 'b')]),
    ]),
    ('伊织的招式与刀装', '区分深练常用架式、试新搭配和观察装备反馈。', [
        ('伊织用惯了地之架式。地和水都有新技能能点，你会把这次的点数给谁？',
         'CN SKILL PATCH', [('继续点地，把习惯用的招式补齐', 't'), ('先点水，下一次出门换个架式试', 'i')]),
        ('技能点还差一点，手里的招式宝珠够补。伊织有个想试的技能，你什么时候点？',
         'PATCH CN', [('现在用宝珠点出来，出门就试', 'i'), ('等下次再拿到技能点，把宝珠留着', 'g')]),
        ('伊织捡到一件同部位的魔术刀装，效果和正在用的不同。下一次出门前，你怎么换？',
         'MOUNT CN', [('先装上新件，在熟悉的场景看有什么变化', 'f'), ('沿用那件熟悉的，先强化手上的搭配', 'b')]),
    ]),
    ('长屋的手作小游戏', '区分投入小游戏、准备常用回报和保存成品。', [
        ('二章学会雕佛后，你刚回浅草长屋，木料也有。要出门了，你想先做什么？',
         'DAILY CARVE', [('先雕一尊，看看这次能做出什么品质', 't'), ('先出门，把木料留到回长屋再用', 'g')]),
        ('新雕好的佛像能卖，工房下一项也要用到它。少当家的店已开，你怎么处理？',
         'DAILY CARVE ASAKUSA', [('卖了换钱，先添别的东西', 'y'), ('给工房留着，等其他材料凑齐', 'g')]),
        ('伊织回长屋了，刀剑保养还有材料。下一段主线已经开了，你先做哪件事？',
         'DAILY', [('先玩一轮保养，给出门做准备', 'g'), ('直接出门，接着看主线', 's')]),
    ]),
    ('异传和回想', '区分跟随人物视角、重访系统与继续主线。', [
        ('第三章的小石川走完，地图上冒出吉原的武藏异传。浅草主线也能去，你点哪边？',
         'CH3 PCPLAY PATCH', [('去吉原，从武藏那边看看同一段时间', 'r'), ('先回浅草，跟着伊织的主线走', 's')]),
        ('回想战斗已经开了，这一场的名单里伊织和无主从者都能选。你想用谁重打？',
         'PATCH CN', [('用伊织重跑，重新试试熟悉的架式', 't'), ('换无主从者，看同一场玩起来有何不同', 'i')]),
        ('第四章地图上，Saber 的异传亮了，杂记本里也有未读条目。你会先打开哪个？',
         'PCPLAY PATCH', [('点异传，看看这次 Saber 和谁说话', 'r'), ('翻未读，先补刚发现的见闻', 'c')]),
    ]),
    ('伊织和 Saber 的同行', '区分记住的人物相处、观看演出与亲手玩到的变化。', [
        ('想起伊织和 Saber 一起在江户的日子，你更想重看哪一段？',
         'EDO CN MAKERS', [('两个人闲逛时说的那些家常话', 'r'), ('Saber 第一次使出共鸣绝技的演出', 'a')]),
        ('你跟着伊织学过新架式，也操作过 Saber。回想这段同行，哪种变化更让你记得住？',
         'CN EDO MAKERS', [('伊织原来的一套打法，慢慢有了新用法', 'g'), ('换到 Saber 手里，原来熟悉的场面忽然变了', 'i')]),
        ('你看过伊织和 Saber 的浅草日常，也看过少当家问要不要当随从。想重看哪一面？',
         'EDO ROUTES', [('看两人在浅草相处的样子', 'h'), ('看他们对少当家的提议怎么各说各的', 'r')]),
    ]),
    ('记住的江户街景', '区分地图探索、日常互动与记下街头内容。', [
        ('你在赤坂见过名所，也留意过瓦版和食摊。再路过一次，你想在哪儿停一停？',
         'AKASAKA EDO', [('往名所走，想再看看街景', 'a'), ('回到那家食摊歇一会', 'h'), ('多看一眼瓦版里的赤坂', 'c')]),
        ('神田的瓦版和路边的招式宝珠都拾过。隔了几章再想起神田，你先想到哪件事？',
         'KANDA PATCH', [('瓦版上写的神田见闻', 's'), ('顺着街摸到那颗宝珠的过程', 'w')]),
        ('你在品川跟赏花客聊过，也逛过那里的摊位。再回品川，哪件事更让你想多待会儿？',
         'SHINAGAWA TRIALS EDO', [('听听赏花的人还有什么话', 'r'), ('沿熟悉的路在摊子前转转', 'h')]),
    ]),
    ('回想灵地争夺', '区分发现路线、对照棋盘结果和感受伙伴在盘面中的作用。', [
        ('打完去小石川的灵地争夺，想起上野的无主 Rider。你更记得她出现，还是行动次数变多后盘面好走了？',
         'CH3 BOARD', [('记得她在上野应召来帮忙', 'r'), ('记得能多走几步之后，接上的那段路', 'y')]),
        ('你在灵地争夺中用过援护礼装跳点，也试过沿原来的线走。重打一张熟图，你更想看什么？',
         'BOARD WORK', [('用一次以前没试过的跳点路线', 'i'), ('按原路再走，看看哪个点最费回合', 'f')]),
        ('如果等等力和川崎大师两边都走过，你更想回去看哪一部分？',
         'CH3 PCPLAY LOCALE', [('看两张灵地盘面上，路线在哪里分开', 'y'), ('看伊织在两条线上遇到的人有什么不同', 'r')]),
    ]),
    ('二周目的回看', '区分补剧情、回到熟悉演出与主动尝试新的分支后果。', [
        ('二周目重读一段伊织和 Saber 的对话，已读能自动快进。你想怎么回看？',
         'ROUTES MAKERS', [('让旧台词快进，留时间看新台词', 'q'), ('按原速度，再听两个人怎么说', 's')]),
        ('二周目武藏那一段之后，终于能选破坏或不破坏盈月。哪一个分支让你更想点进去？',
         'ROUTES LOCALE', [('破坏盈月，看看此前选的那条路线如何收尾', 's'), ('不破坏，看看伊织的这个决定会把故事带到哪儿', 'i')]),
        ('打完一条路线，你在杂记本看到盈月录还有缺项，也有几条未读。你通常先翻什么？',
         'PATCH LOCALE ROUTES', [('先看完成情况，找自己还没走的章节', 'c'), ('先筛未读，读完刚走完这条线的见闻', 's')]),
    ]),
]


def authored_slot(number, scene, design_purpose, rows):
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
            'design_purpose': design_purpose,
            'interpretation_boundary': '按自己玩过的江户街区、章节或已开放的游戏菜单作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.fate-samurai-remnant-pc', 'Fate/Samurai Remnant', ['steam-1902690'],
    'Windows 本体 1.3.2 · 单人',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=(
        'Steam App 1902690，Windows 公开 build 15597839，本体补丁 Ver 1.3.2。',
        '范围为单人本体和本体免费更新；三部季票断章、试玩版、豪华版附加物及其他 Fate 游戏均不纳入。',
        '题面包含主线分歧、异传和二周目；没体验过的情境可替换为同一题位的其他本体情境。',
    ),
)]
