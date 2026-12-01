from question_authoring import SIGNALS, pack


PREFIX = 'WWAG'
MANUAL = 'https://res.cloudinary.com/devolver-digital/image/upload/v1696356821/wizard-with-a-gun/gunmancers-guide.pdf'
NEWS = 'https://steamcommunity.com/app/1150530/allnews/'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('PC', 'Devolver Steam 简中正式本体', 'https://store.steampowered.com/app/1150530/?l=schinese', 'official_store', '《荒野枪巫》、Windows 单人、四人合作、装扮、生态地块。', '只用 1150530 正式商品和免费更新内容。'),
    reference('BUILD', 'Steam Windows 公开版 14446580', 'https://steamdb.info/app/1150530/depots/', 'platform_metadata', 'Steam 公共分支的构建号及 2024-05-21 日期。', '不据补丁号推断此版另有内容。'),
    reference('LOOP', 'Galvanic 官方指南第 6 页：齿轮与重置', MANUAL + '#page=6', 'developer', '齿轮挂轮、回塔、重置新区域和循环，时间在塔内停止。', '只描述游戏内虚构时间与地图。'),
    reference('TOOL', 'Galvanic 官方指南第 7 页：扫描与地块', MANUAL + '#page=7', 'developer', '初版魔书、家具、建造工具、铺地工具及可连接的浮岛。', '建筑均为游戏方格和虚构道具。'),
    reference('TOWER', 'Galvanic 官方指南第 8–9 页：魔塔工作台', MANUAL + '#page=8', 'developer', '研究魔法机、药水工作台、缝纫机、处理材料的设施及轮盘。', '工作台只谈升级、外观和整理。'),
    reference('MAP', 'Galvanic 官方指南第 10 页：碎域装置', MANUAL + '#page=10', 'developer', '地图揭示器、旅行时遇到的设施和角色、合作神像。', '使用可选探索与虚构装置。'),
    reference('DESIGN', 'Galvanic 官方指南第 13 页：储物和任务', MANUAL + '#page=13', 'developer', '附近储物箱的制作取料、任务提醒、铺地在碎域和塔均适用。', '只描述界面内的摆放。'),
    reference('PATCH', 'Galvanic 同心协力正式更新及公告', NEWS, 'developer', '书库、书架配方、四人合作、四档预设与自定难度、Oculus、Voidskimmer 和希尔达海报。', '只用已发布 PC 内容，部分可换的章节题写明条件。'),
    reference('VR', 'Devolver 同心协力官方实机', 'https://www.youtube.com/watch?v=ZTV0rPQ0_ik', 'publisher', '书库、Voidskimmer 船、Oculus、新结局和四人探索。', '可选多人部分只问玩过的存档。'),
    reference('DEVEX', 'Galvanic 碎域探索与角色介绍', 'https://store.steampowered.com/news/posts/?appids=1150530&enddate=1696271469&feed=steam_community_announcements', 'developer', '碎域每轮地图变更、拾取、非玩家角色、Grandma Bogfen 和小约书亚。', '主题限人物、故事与虚构材料。'),
    reference('ACH', 'Steam 正式成就', 'https://steamcommunity.com/achievements/1150530', 'platform_metadata', '单人或主机修好时光轮、研究缝纫附魔、照看书架、地图的可做项目。', '仅作为确有实装的交叉证据。'),
    reference('PLAY', '2023 Steam 正式版键鼠实机', 'https://www.youtube.com/watch?v=nq4TqaUrPKs', 'firsthand_gameplay', '时间轴 19:29 轮盘、20:35 地图、1:01:13 缝纫魔法机等。', '和补丁后仍保留的菜单互证。'),
    reference('GUIDE', '日本正式版现场试玩', 'https://www.indie-freaks.com/blog/impression-wizard-with-a-gun', 'firsthand_gameplay', '默认五分钟、回塔、望远镜、扫描复制、修理研究机与碎域图形。', '不采用文章中的战斗方式。'),
    reference('LAY', '后期公开版本的实际家园记录', 'https://steamcommunity.com/sharedfiles/filedetails/?id=3713213379', 'firsthand_gameplay', '附近柜使用、地板与观赏房间、魔力银行。', '仅功能和场景，距离不写进题目。'),
    reference('START', 'Robert N. Adams 正式 PC 新人实测', 'https://steamcommunity.com/sharedfiles/filedetails/?id=3051642708', 'firsthand_gameplay', '初版魔书的扫描与新条目提示、库存、Arcana Bank、任务与希尔达。', '引用可在同时期实机独立对照。'),
    reference('CN', '中文上手后截图和机制复述', 'https://www.gcores.com/articles/172526', 'firsthand_gameplay', '碎域、时光术士之轮、魔塔、扫描配方、不同地形和音乐。', '正式服可用的术语用 Steam 简中与实机交叉。'),
    reference('BARD', 'Galvanic 免费更新的书库与吟游音乐', 'https://store.steampowered.com/news/posts/?appids=1150530&enddate=1715619636&feed=steam_community_announcements', 'developer', '1.4 同心协力、新的吟游音乐与书架分类。', '不采用后续路线图。'),
]


SLOTS = [
    ('这轮碎域还剩一点时间', '计时、地图和门都在同一游戏循环中，但各自测量不同取舍。', [
        ('碎域倒计时快走完了。回塔的门就在手边，附近却有座没查看的设施。你先去哪？', 'LOOP MAP GUIDE',
         [('回塔整理手里的东西，下轮带着目标再来', 'q'), ('先看设施，这趟已经走到附近了', 'w')]),
        ('碎域的望远镜和下一处地图标记都在附近。你想先把这一片地图点亮，还是直接去已有标记？', 'MAP GUIDE PLAY',
         [('先看望远镜，想知道还有哪些路能走', 'w'), ('先到标记点，免得赶时间时又换目标', 'q')]),
        ('回塔后刚转动时光术士之轮。新一轮地形重排了，你想从熟悉生态出去，还是进新解锁的区？', 'LOOP PC CN',
         [('先逛熟悉生态，看看熟地方这回怎么拼的', 'i'), ('直接去新区，想看没见过的地形', 'w')]),
    ]),
    ('初版魔书先翻哪一页', '区分扫描、解锁功能与想了解的世界内容。', [
        ('第一次看见碎域的缝纫机和喜欢的摆件。只够用初版魔书扫一个，你扫哪个？', 'TOOL MAP GUIDE',
         [('扫缝纫机，想早点把它搬进自己的塔', 'y'), ('扫摆件，这个样子放在家里应该很合适', 'a')]),
        ('初版魔书亮起新条目提示。你先翻着看，还是先回门边把这趟收来的东西存好？', 'START LOOP TOWER',
         [('翻条目，想趁还记得现场仔细看看', 's'), ('先回去收好东西，下轮前再翻书', 'y')]),
        ('研究台可以升级初版魔书。你想先扩充能扫到的内容，还是用现成图纸把塔里缺的设施搭出来？', 'START TOOL TOWER',
         [('先升级魔书，想知道漏了哪些可登记的东西', 'c'), ('先搭设施，眼下这一趟带回来的材料就能用到', 'y')]),
    ]),
    ('回魔塔先改哪里', '用仓储半径、桥和休息区衡量魔塔布置。', [
        ('魔塔添了一台设施。你会把常用箱摆在旁边方便取料，还是留出一整片地方做独立仓库？', 'DESIGN LAY TOWER',
         [('把箱子靠近，做东西不用来回开柜子', 'y'), ('另开仓库，进门扫一眼就知道东西各在哪', 'q')]),
        ('铺地工具刚解锁。你想先补魔塔的缺口，还是带进碎域接通之前够不到的浮岛？', 'TOOL DESIGN GUIDE',
         [('先补魔塔，自己的地方还没整顺', 'h'), ('先接碎域的岛，想看看那块能不能走上去', 'w')]),
        ('魔塔终于有足够空间放新家具。你会围着工作台继续加，还是给读书的位置留一角？', 'TOWER PATCH LAY',
         [('围着设施布置，想让材料少在塔里跑几趟', 'y'), ('腾出阅读角，想给塔留下能慢慢读的地方', 'h')]),
    ]),
    ('这趟收回来的东西归哪', '以修复、奥术储存和任务栏把资源实际用法区分开。', [
        ('魔塔的研究魔法机还没修，手里的材料也够先添储物箱。你先做哪件？', 'TOWER START GUIDE',
         [('先修研究机，想早点看到新研究', 'g'), ('先添箱子，这几轮带回来的东西还没地方放', 'y')]),
        ('回到塔里攒下一笔奥术（Arcana）。你先存进奥术银行，还是现在就用来开看中的研究？', 'START LAY TOWER',
         [('先存着，下回遇到别的研究还有余地', 'q'), ('先用在看中的那项，想早点试出变化', 'b')]),
        ('想做的家具还缺料。你会在菜单加成任务，还是开新一圈边逛边找？', 'DESIGN DEVEX LOOP',
         [('加任务，下一趟出门时知道还缺什么', 'q'), ('先逛，说不定见到新摆件就改主意了', 'w')]),
    ]),
    ('想做哪个样子的巫师', '走服饰造型、功能侧重与试新能力的不同选择。', [
        ('刚给缝纫机腾出位置，现在能给现有衣服附魔，也能先做想戴的帽子。你先做哪件？', 'PC TOWER PLAY',
         [('先附魔，想试试穿现有衣服还能得到什么变化', 'b'), ('先做帽子，我已经想好这身巫师该长什么样', 'a')]),
        ('外出时发现一台没收录的药水设施，也看到一个魔书能扫描的家具。你先给哪样留图纸？', 'TOOL MAP TOWER',
         [('先药水设施，对照塔里手上的道具能多出什么', 'i'), ('先家具，想先给自家做一件外面见过的东西', 'h')]),
        ('缝纫机已经能给衣服附魔。你会先把同一项效果用在常穿的搭配上，还是留料做另一种穿法？', 'TOWER PC ACH',
         [('先做常穿那身，出门用的东西想先定下来', 'q'), ('留料配另一件，想试试看换一种效果会怎样', 'b')]),
    ]),
    ('碎域途中还有件事', '用路遇 NPC、时间轮进度和实际可装配的碎片约束分心。', [
        ('刚遇到会送药水的 Bogfen 婆婆，回塔门也在旁边。你想停下听她说完，还是先带齿轮回去？', 'DEVEX MAP LOOP',
         [('留下听婆婆说完，这种偶遇下轮不一定还在', 's'), ('先把齿轮带回轮盘，下一趟从新路接着走', 'g')]),
        ('轮上还差几枚齿轮，手里也有待整理的蓝图。你先安排下一轮找齿轮，还是暂时留塔研究？', 'LOOP TOWER TOOL',
         [('继续凑齿轮，想让地图往前多开一截', 'g'), ('留塔里，把神秘配方看透再出门', 'p')]),
        ('拿到新齿轮后，碎域地图还有一块会换样的旧地形。你想在重置前再走一眼，还是这趟就回去？', 'LOOP CN PC',
         [('再逛一小段，想记住这轮地形长什么样', 'w'), ('先回塔安上齿轮，想看下一圈会变出什么', 'g')]),
    ]),
    ('同心协力更新给了新去处', '用实装的难度、合作和空艇选择并行补明槛。', [
        ('玩新档时可用四种预设或自定难度。你会照一个预设开，还是先调出一个自在的节奏？', 'PATCH VR BUILD',
         [('先按预设开，想看游戏原来给的节奏', 't'), ('先改自定项，想留些余裕慢慢探图', 'i')]),
        ('三位好友都进了同一座塔。大家想马上进碎域，你想先一起摆放设施。你会怎么选？', 'PATCH VR DESIGN',
         [('直接一起上路，难得这会儿四个人都在', 'o'), ('先请大家在塔里分一下设施和物资的位置', 'y')]),
        ('Voidskimmer 已经修好，塔里也开了 Oculus 的路。你想先看看空艇，还是先进门找故事结尾？', 'PATCH VR',
         [('先看看空艇，修了那么久想先看成品', 'g'), ('先进门，想知道一路说的虚空到底有什么', 's')]),
    ]),
    ('书库还缺一块', '整理文献、装饰和探索各有直接的虚构目标。', [
        ('书库一个分类快收满了。下次出塔你想专找那一类书，还是优先沿齿轮标记开新地？', 'PATCH BARD LOOP',
         [('先找那类书，想把这一排补完整', 'c'), ('先开新地，未见过的碎域可能另有惊喜', 'w')]),
        ('收齐一类文献，刚拿到新书架样式。你会现在把阅读角换掉，还是先读刚补齐的故事？', 'PATCH BARD TOWER',
         [('先试新书架，看看这套款式在塔里合不合适', 'a'), ('先读故事，等的就是这一条之前缺的线索', 's')]),
        ('临近 Oculus 已能看见希尔达的通缉海报。你先停下读它，还是先推刚打开的终段？', 'PATCH VR',
         [('先读它，想知道这回怎么交代希尔达', 's'), ('先推终段，出来后再把附近的记录补上', 'q')]),
    ]),
    ('第一段故事哪里最鲜明', '把角色、世界重新拼接与回塔情绪切开。', [
        ('第一次把齿轮安回时光轮，你更记得轮盘终于转起来，还是再出门时世界已经换了样？', 'LOOP PLAY CN',
         [('轮盘第一次转起来，手上的东西终于用上了', 'g'), ('再次出门看到新地图，刚才熟的地方又陌生了', 'w')]),
        ('见过希尔达以后，你更记得终于见到故事里那个人，还是看见计时的碎域有了落脚的塔？', 'START LOOP CN',
         [('希尔达本人，前面跟着这些痕迹走了很久', 's'), ('回塔时一下安静下来，终于有个可以停的地方', 'h')]),
        ('沼泽和苔原都去过以后，留在你脑海里的是地形突然变了，还是音乐接上新一段的时候？', 'PC CN GUIDE',
         [('地形，原来看惯的路一下不是那个样子了', 'w'), ('音乐，没看地图也能猜出到了另一个地方', 'a')]),
    ]),
    ('回顾在塔里的小进展', '区分配方积累、布局和实际试验体会。', [
        ('塔里从几个小箱子变成完整的工坊后，最让你高兴的是找到东西快了，还是设施真的填满了空塔？', 'TOWER DESIGN LAY',
         [('做东西顺很多，没那么多开箱找料的功夫', 'y'), ('搬出来的设施排齐，看着像终于住下来了', 'h')]),
        ('把碎域看到的图纸带回塔后，最让你想回忆的是扫亮新条目，还是把其中一项真正摆出来？', 'TOOL START GUIDE',
         [('一扫开出新页，就知道这次多认识了一样', 'c'), ('东西摆到眼前，看它从图纸变成自己的设施', 'g')]),
        ('用缝纫魔法机做过附魔后，你更记得整理出合适的一套，还是换上时外观终于对了？', 'PC TOWER PLAY',
         [('选出合适的组合，之后都知道要做什么', 'b'), ('穿上后真的像我心目中的那个巫师', 'a')]),
    ]),
    ('最想再玩一次哪类出门', '用未完成地图、自己争取到的时间和朋友明确区别。', [
        ('几次在碎域的倒计时下回来后，你更怀念压线回塔，还是早一点回去、把下趟安排明白？', 'LOOP GUIDE START',
         [('差一点就没赶回去，回到塔时很有成就感', 'k'), ('早些回塔，清楚下一轮要去哪里找什么', 'q')]),
        ('和朋友共建魔塔之后，你更记得边想边改摆位，还是几个人约了同一晚继续探碎域？', 'PATCH VR DESIGN',
         [('看大家把主意凑成一座塔，很难一个人想到', 'i'), ('几个人说走就走，那天能一起玩最难得', 'o')]),
        ('用铺地工具接到浮岛后，你最记得桥接上那一刻，还是走过去看到没见过的景象？', 'TOOL MAP GUIDE',
         [('最后一块铺上去，看到路终于完整', 'f'), ('踏上了地图上原本没法靠近的地方', 'w')]),
    ]),
    ('通关后还有什么回头的理由', '用后期故事、书库和外观记忆判断停留动机。', [
        ('逛过塔里的新书库后，你更想回去串起碎域往事，还是继续收齐还空着的书架？', 'PATCH BARD VR',
         [('把各处读到的故事接起来，想弄懂世界为何裂开', 's'), ('把空位一个个补齐，想看到最后的样子', 'c')]),
        ('看过 Oculus 后那段结尾，你更想聊它怎么收回前文，还是回到塔里用以前的布置留个纪念？', 'PATCH VR LOOP',
         [('聊结尾里和早先故事接上的地方', 's'), ('回自己的塔看一遍留下的布置，感觉真走完一程', 'h')]),
        ('早期回塔翻过初版魔书后，你更想接着找碎域的人物记录，还是把读书的地方布置好？', 'START TOOL LAY',
         [('更想把书上还没说清的人接着追下去', 's'), ('想先让塔里有个自己愿意停下来的地方', 'a')]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (prompt, source_keys, choices) in enumerate(rows):
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': 'primary' if index == 0 else f'alt-{index}',
            'text': prompt,
            'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{key}' for key in source_keys.split()],
            'modes': [],
            'options': [{'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                        for letter, (label, signal) in zip('ABCD', ordered)],
            'design_purpose': purpose,
            'interpretation_boundary': '按《荒野枪巫》Steam Windows 本体、已发布的同心协力内容和自身存档作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.wizard-with-a-gun', '荒野枪巫', ['steam-1150530'],
    'Devolver Steam Windows 本体（2023-10-17，含同心协力免费更新，public 14446580）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('Steam 官方简中名《荒野枪巫》，英文名 Wizard with a Gun。',
           '主问题可凭单人游玩回答，未打开的多人、书库和终段内容可用同槽换题。',
           '题面限虚构魔塔、时间循环、初版魔书、NPC、设施、图鉴及故事。'),
)]
