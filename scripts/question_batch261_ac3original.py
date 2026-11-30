"""The 2012 PC release of Assassin's Creed III and its single-player Animus memories."""

from question_authoring import SIGNALS, pack


PREFIX = 'AC3208480'


def reference(key, title, url, kind, supports, limits):
    return {
        'id': f'{PREFIX}_{key}', 'title': title, 'url': url,
        'kind': kind, 'checked_at': '2026-12-01', 'supports': supports, 'limits': limits,
    }


SOURCES = [
    reference('STEAM', 'Steam 本体原版发布记录', 'https://store.steampowered.com/oldnews/9364', 'publisher',
              ['2012 年 PC 原版；标准版与额外内容另列'], '不使用豪华版附带的任务、笔记或季票。'),
    reference('BUILD', 'SteamDB：Windows 原版公开构建及仓库',
              'https://steamdb.info/app/208480/depots/', 'store_build_history',
              ['App 208480，public build 13712883'], 'Steam 构建号含启动器仓库，以单人原始玩法为范围。'),
    reference('OFFLINE', '育碧：2012 原版仍可玩离线内容',
              'https://www.ubisoft.com/en-us/help/purchases-and-rewards/article/decommissioning-of-online-services-for-older-legacy-ubisoft-games-a-m/000064576',
              'developer', ['2012 PC 原版在线服务结束，离线功能保留'], '不用原版多人和限时在线项目。'),
    reference('REMASTER', '育碧：2019 重制版对照发布', 'https://www.youtube.com/watch?v=eAoYyn8eI54',
              'developer', ['原版与重制版的范围区分', '重制合集另含《解放》和额外剧情'], '不用重制版的界面或仅在合集内的内容。'),
    reference('MANUAL', '育碧：原版 PC 控制手册', 'https://static2.cdn.ubi.com/manuals/assassinscreed/3/AC3_PC_ControlGuide.pdf',
              'official_manual', ['原版 Windows 的地图、暂停和互动按键'], '题目无需记键位。'),
    reference('HOME', 'Prima：达文波特家园、账本、原料和贸易',
              'https://primagames.com/eguides/assassins-creed-iii-eguide/reference-analysis/the-homestead',
              'firsthand_gameplay', ['招募工匠与采集者、仓储、制作、货队及货商', '捕猎地图与资料'],
              '只取原版单人菜单与经济，不涉及袭击或防守方案。'),
    reference('WALK', 'Jet2x5 原版 PC 实玩：主线记忆和家园任务',
              'https://gamefaqs.gamespot.com/pc/703202-assassins-creed-iii-the-redemption/faqs/66470', 'firsthand_gameplay',
              ['原版海尔森、康纳和戴斯蒙德', '普通人百科、庄园工匠、室内外棋戏、橡树岛谜题'],
              '只读原版单人段落，避开额外章节和暴力操作。'),
    reference('LOCALE', '2016 中文原版玩家记录：家园、账本和收集',
              'https://www.gamersky.com/handbook/201607/782575.shtml', 'firsthand_gameplay',
              ['家园账本、车队、富兰克林发明、阿基里斯', '中文通行名称'],
              '使用有明确指向的译名，不将同义叫法当成正式 UI 标签。'),
    reference('VILLAGE', '2012 中文实玩：庄园招募与各人职责',
              'https://www.gamersky.com/handbook/201212/221868_13.shtml', 'firsthand_gameplay',
              ['木匠兰斯、猎人米莉恩、矿工诺里斯、村民支线'], '只取家园剧情与机制。'),
    reference('BOSTON', 'Prima：原版初到波士顿与遇到富兰克林',
              'https://primagames.com/eguides/assassins-creed-iii-eguide/walkthrough/sequence-02', 'firsthand_gameplay',
              ['海尔森抵达波士顿、年鉴页引入、鸟瞰点'], '只用所见地点、剧情过场和 UI。'),
    reference('COLLECT', 'Prima：原版年鉴页、羽毛、饰物及地图',
              'https://primagames.com/eguides/assassins-creed-iii-eguide/side-quests/collectibles', 'firsthand_gameplay',
              ['波士顿与纽约的年鉴页会随风飘走', '边境羽毛、独腿商人的饰物与海图'],
              '条件以相关地图图标已经开放为准。'),
    reference('TRAVEL', 'Prima：原版地图、跨区快速旅行与地道出口',
              'https://primagames.com/eguides/assassins-creed-iii-eguide/reference-analysis/fast-travel-network', 'firsthand_gameplay',
              ['波士顿和纽约地道、家园与地图缩放、已开港务官节点'], '只用地图和传送系统。'),
    reference('TUNNEL', 'Prima：原版地道的灯笼和幻灯谜题',
              'https://primagames.com/eguides/assassins-creed-iii-eguide/side-quests/the-underground', 'firsthand_gameplay',
              ['举灯笼或用鹰眼找路、幻灯图案谜题、地道出口解锁与同步'], '不提供谜题答案或开锁细节。'),
    reference('SYNC', 'Prima：原版同步、检查点与 DNA 记忆重玩',
              'https://primagames.com/eguides/assassins-creed-iii-eguide/primer/synchronization-100-completion', 'firsthand_gameplay',
              ['可选目标、读上个检查点、暂停菜单 DNA，回放后更新同步'], '只讨论非暴力的时间、收集与移动目标。'),
    reference('YOUTH', '2012 PC 同步实录：羽毛与树的可选目标',
              'https://www.youtube.com/watch?v=e-IjOxOrvxw', 'firsthand_gameplay',
              ['少年康纳上树找羽毛、不接触地面及水、额外羽毛'], '不使用按键攻略。'),
    reference('OAK', '原版玩家实录：橡树岛的地标谜题',
              'https://www.gamerguides.com/assassins-creed-iii/guide/side-quests/peg-legs-hidden-treasure/oak-island/part-1-exploration_2',
              'firsthand_gameplay', ['橡树岛解谜限时、查看发亮的地标及图案'], '只取探索和计时谜题。'),
    reference('MODERN', 'Prima：原版第三序列后的现代内容',
              'https://primagames.com/eguides/assassins-creed-iii-eguide/walkthrough/sequence-03', 'firsthand_gameplay',
              ['第三序列后可问队友、查看终端邮件、重新入 Animus'], '只用现代段已经可自由互动的时刻。'),
    reference('SHIP', 'Prima：原版 Aquila 的港务官菜单和海图',
              'https://primagames.com/eguides/assassins-creed-iii-eguide/side-quests/naval-primer', 'firsthand_gameplay',
              ['家园造船设施、上舰、航海界面和升级'], '不选择真实驾驶或作战技术，只问游戏内内容。'),
    reference('SHOP', 'Prima：原版杂货铺与 Aquila 的非武器升级',
              'https://primagames.com/eguides/assassins-creed-iii-eguide/reference-analysis/shops', 'firsthand_gameplay',
              ['港务官账本、改良船舵、船壳强化', '杂货铺物品和地图'], '题面省去武装升级和固定数值。'),
    reference('CRAFT', '原版玩家的制作实录：富兰克林发明与原料',
              'https://www.trueachievements.com/game/assassins-creed-iii/walkthrough/5', 'firsthand_gameplay',
              ['原版工匠等级、多项发明、实物与货队制作'], '仅取游戏中的制作选项。'),
]


SLOTS = [
    ('达文波特又添一户', '区分优先做支线、继续主线和经营已入驻的工匠。', [
        ('达文波特地图上，木匠兰斯的家园任务亮了，康纳的主线也开着。你这趟先去哪儿？',
         'HOME WALK VILLAGE', [('找兰斯，看看新工匠能不能留下', 'r'), ('按现在的主线标记走，晚点回家园', 's')]),
        ('米莉恩已经住下，家园里她的新任务和账本都能打开。你回来的第一件事是什么？',
         'HOME WALK VILLAGE', [('先找米莉恩，听听她最近遇到了什么', 'r'), ('先开账本，看看她现在能供应什么', 'y')]),
        ('康纳从外地回家，矿工诺里斯有家园任务，账本里也开了兰斯的新配方。你先看哪边？',
         'HOME WALK', [('找诺里斯，看看他这回需要什么', 'r'), ('翻账本用兰斯的新配方，把正缺的东西做出来', 'b')]),
    ]),
    ('庄园账本的三页', '区分补买原料、积累收藏和保留支出。', [
        ('家园账本里已经能买木料，也有兰斯能做的物品。钱还想留一点，你先怎么办？',
         'HOME CRAFT', [('买进现在缺的木料，把库存先补上', 'g'), ('用现有料交给兰斯，先看看成品', 'b')]),
        ('富兰克林的一套年鉴页找齐了。账本里新发明和实用物品都能做，你先点什么？',
         'HOME COLLECT CRAFT', [('先做发明，想在庄园里看看它的样子', 'c'), ('先做平时用得上的物品，给下一段记忆备好', 'b')]),
        ('裁缝艾伦的扩容袋配方能做，城里商店售卖的地图也买得起。今天只花一笔钱，你选哪个？',
         'HOME SHOP COLLECT', [('做扩容袋，先把康纳的装备整理好', 'b'), ('买地图，想把剩下的几处收集点找出来', 'c')]),
    ]),
    ('发不发这一班货队', '区分回报、运货时间与尝试另一个游戏渠道。', [
        ('家园账本里，波士顿和边境两家店都收这批货。一家快，另一家给价高。你发往哪家？',
         'HOME LOCALE', [('发去路短的店，先让货队回来', 'q'), ('发到出价高的店，愿意多等一阵', 'y')]),
        ('家园陆路货队能出发了，也刚开了海运。装的是同样一批可卖货，你愿意用哪边？',
         'HOME LOCALE', [('照旧走陆路，手上账好算', 'h'), ('试新开的海运，看看账本的回报差多少', 'i')]),
        ('在纽约杂货铺也能开家园账本。这批货现在能发，但还有一个空位。你会怎么安排？',
         'HOME WALK SHOP', [('当场发车，接着做纽约的事', 'q'), ('先从库存补一件，让这趟装齐再走', 'y')]),
    ]),
    ('城市的地图怎么开', '区分自己找地道、直接前往任务和从高处看城市。', [
        ('波士顿的地道入口能进了，地面的鸟瞰点也亮着。今天只看一个地方，你往哪去？',
         'BOSTON TRAVEL TUNNEL', [('进地道，想多开一处快速旅行出口', 'p'), ('上鸟瞰点，想把周围街区先看全', 'a')]),
        ('纽约地道里又开了一处出口，能传到下一段，也能从刚走过的岔道继续找。你怎么走？',
         'TRAVEL TUNNEL', [('用已开的出口省时间，继续原来要去的地方', 'q'), ('沿地道再走一截，想看看岔路通到哪', 'w')]),
        ('康纳已经能从地图回达文波特。出城前，波士顿街上还有一页年鉴。你先做什么？',
         'TRAVEL COLLECT', [('回家园，先把账本里的事处理掉', 'y'), ('去街上追这页年鉴，再走也不迟', 'c')]),
    ]),
    ('一张图上的收集物', '区分追具体收集物、探索地景和使用地图线索。', [
        ('富兰克林的年鉴就差几页。波士顿街口刚飘走一页，附近也有没同步的鸟瞰点。你接下来去哪儿？',
         'COLLECT BOSTON TRAVEL', [('去已开放的传送点再回来，重追那页', 't'), ('先上鸟瞰点，看看这区还有哪些地方', 'w')]),
        ('回到边境，地图上有还没摘的羽毛，也有未补全的动物记录。你这次进林子想找什么？',
         'COLLECT HOME', [('找羽毛，把眼前还空着的那一枚补上', 'c'), ('去没认完动物的那一片，看看图鉴会多什么', 'w')]),
        ('你手里的饰物已经够交给家园码头的独腿人。康纳刚在边境看到另一处收集点，你先去哪？',
         'COLLECT WALK', [('回码头交饰物，看看能开的海图', 'q'), ('先把边境新标出的收集点走一趟', 'w')]),
    ]),
    ('可选同步还差一个', '区分练好当前操作、带着缺项看后续和回放验证。', [
        ('少年康纳找羽毛那段，刚落到地上，丢了不落地的可选同步。你会怎样走完？',
         'YOUTH SYNC', [('立刻读检查点，再练一次树上那段', 't'), ('先找羽毛做完剧情，有空再补同步', 's')]),
        ('橡树岛的地标谜题刚开始计时。你想先冲限时同步，还是按自己的步调解谜？',
         'OAK SYNC WALK', [('盯着计时，争取这次就做完限时同步', 't'), ('逐个查地标，把几个图案都看懂再解', 'p')]),
        ('DNA 里，童年捉迷藏只差一次限时目标。刚打完这段，下一段也能开。你先点哪个？',
         'SYNC WALK', [('从 DNA 重玩，想把孩子们及时找齐', 'f'), ('先开下一段，继续看少年康纳的故事', 's')]),
    ]),
    ('Animus 暂时停下时', '区分先问人、翻阅现代资料和接上下一段历史。', [
        ('第三序列末尾，戴斯蒙德离开 Animus。旁边的终端能查邮件，也能直接回去。你先点哪里？',
         'MODERN WALK', [('先看终端邮件，补上现代这边的事', 's'), ('先回 Animus，看看记忆接到谁身上', 'w')]),
        ('现代遗迹里，队友还在，终端也能开。戴斯蒙德在下一次同步前还有一会儿，你想用在哪儿？',
         'MODERN WALK', [('先去找队友聊一会，听他们怎么看', 'r'), ('先开终端，看看有哪些旧消息', 'p')]),
        ('按下暂停，DNA 菜单里海尔森的开场能重玩。康纳的主线还没走完，今晚只玩一段，你选谁？',
         'SYNC WALK MODERN', [('重看海尔森开场，把前面的线索接起来', 'p'), ('回康纳的主线，想知道接下来发生什么', 's')]),
    ]),
    ('从家园码头出发', '区分调手感、给已有资源作规划和选择海上记忆。', [
        ('Aquila 的港务官账本开了，船舵和船壳都能升级。英镑只够先买一个，你点什么？',
         'SHIP SHOP', [('先改船舵，下次出航试试转向', 'f'), ('先给船壳加固，把这道升级补上', 'g')]),
        ('在码头，橡树岛已开，海图上也还有未做的海上记忆。你这回想去哪儿？',
         'SHIP OAK COLLECT', [('去橡树岛，想把那些地标的谜拼起来', 'p'), ('先选一段没玩过的海上记忆', 'w')]),
        ('家园刚有一笔货队进账，可以去港务官那升级 Aquila，也可以继续在账本备货。你怎么花？',
         'HOME SHOP SHIP', [('拿来整修船，能感到这几趟出货的成果', 'b'), ('继续备货，先把家园这条生意做顺', 'y')]),
    ]),
    ('普通人百科里的人', '区分追记录、留意人物日常和回看关系变化。', [
        ('帮阿基里斯写普通人百科时，你记录过伐木工，也记过庄园其他居民。哪件事让家园更生动？',
         'WALK HOME VILLAGE', [('好不容易撞见没记过的一件活', 'c'), ('看见戈佛雷和泰瑞平时怎么相处', 'r')]),
        ('你看过诺里斯为米莉恩准备东西，也看到后来家园办婚礼。哪一段更想再看？',
         'WALK VILLAGE', [('看诺里斯不知该送什么的那一段', 'r'), ('看大家聚在庄园为两人办婚礼', 'o')]),
        ('第一次补齐某位工匠的百科记录后，你更常想起哪个画面？',
         'WALK HOME', [('在庄园撞见他做一件之前错过的活', 'w'), ('几次观察后，他的记录终于全亮了', 'c')]),
    ]),
    ('庄园的小棋局', '区分亲手练小游戏、留在有声音的地方和完成自己的记录。', [
        ('你在家园玩过法诺罗纳棋，也在户外玩过滚球。回庄园休息时，想再开哪一局？',
         'WALK LOCALE', [('开法诺罗纳，想在熟棋上试一个新走法', 'i'), ('去玩滚球，看看这回手感顺不顺', 'f')]),
        ('当年海尔森乘船上路，船里能和船员聊天，也能玩莫里斯棋。那段路你最想回到哪儿？',
         'WALK BOSTON', [('听船员在航程中还说了些什么', 'r'), ('坐下再下盘棋，看看现在能不能赢', 't')]),
        ('你在家园下过莫里斯棋，也在账本里做过富兰克林的发明。最想回去看哪一个成果？',
         'WALK HOME COLLECT CRAFT', [('再开一盘，记住自己逐渐能下赢的过程', 'g'), ('回庄园找做出的发明，看看成品细节', 'a')]),
    ]),
    ('最想重走的地方', '区分地点气氛、识路成就感和发现当时的线索。', [
        ('你走过波士顿街面，也在提灯的地道里找过出口。回想这城，哪边更让你想再走一遍？',
         'BOSTON TRAVEL TUNNEL', [('走市场和屋顶，再看看记住的街景', 'a'), ('回地道，认一认当时自己找到的岔口', 'p')]),
        ('从树梢找羽毛和从城里追回年鉴页，你都玩过。最希望再遇到哪一瞬？',
         'YOUTH COLLECT', [('树梢上看见前面还藏着一枚羽毛', 'w'), ('在街尽头把快飘走的年鉴抓到手', 'f')]),
        ('登过 Aquila，也解过橡树岛的地标谜。回看码头那条支线，哪种画面最想留一眼？',
         'SHIP OAK WALK', [('船一出发时，画面上整条海岸铺开', 'a'), ('最后一处地标和前面几处终于对上', 'p')]),
    ]),
    ('先记住谁的故事', '区分人物背景、叙事视角的变换和一块地方对角色的意义。', [
        ('原版先跟海尔森渡海到了波士顿，后来切到少年康纳。放下游戏后，你更想重看谁的开场？',
         'WALK BOSTON YOUTH', [('海尔森进波士顿，回头看故事先让你知道了什么', 's'), ('少年康纳在家乡树林里活动的那一段', 'r')]),
        ('初到达文波特时，阿基里斯还不愿收留康纳，后来看见家园有人陆续住下。哪一段留得更深？',
         'WALK VILLAGE HOME', [('门口那段，想再看看两个人怎样认识', 'r'), ('跑回家时不断看到多出一户人家', 'g')]),
        ('你看过现代遗迹里的戴斯蒙德，也跑过康纳的边境。重开这作，什么更想花时间细看？',
         'MODERN WALK', [('戴斯蒙德和队友说的话怎么牵上前几作', 's'), ('康纳在熟悉的树林与村子之间走动', 'h')]),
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
            'interpretation_boundary': '按自己玩过的原版单人记忆和当时已开放的菜单作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.assassins-creed-iii-2012-pc', '刺客信条III', ['steam-208480'],
    'Windows 2012 原版 · 单人',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=(
        'Steam App 208480，Windows 公开构建 13712883。范围为 2012 本体原版的单人记忆。',
        '重制版、Liberation、《华盛顿王的暴政》、豪华版额外任务及已停止的多人模式均不计入。',
        '中文采用原版 PC 当年实录与玩家常用名；备选依其它实际开放的游戏情境。',
    ),
)]
