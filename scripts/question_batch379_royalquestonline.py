from question_authoring import SIGNALS, pack


PREFIX = 'RQONLINE'
GUIDE = 'https://mmochronicles.com/en/guides/royal-quest/royal-quest-a-comprehensive-and-complete-guide-for-beginners'
STATS = 'https://steamcommunity.com/achievements/2962300'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('PC', 'Lesta Games Steam 商品及免费网游客户端', 'https://store.steampowered.com/app/2962300/?l=schinese', 'official_store', 'Windows、在线、四个初始职业、八个进阶职业及中文商店名称。', '当前语言表不含简中游戏界面。'),
    reference('BUILD', 'Royal Quest Online Windows public 分支', 'https://steamdb.info/app/2962300/depots/', 'platform_metadata', 'Steam Windows public 26874214。', '仅确认客户端范围。'),
    reference('LIVE', 'Lesta Games Steam 官方公告', 'https://steamcommunity.com/app/2962300/announcements/', 'developer', '2026 年 11 月正式客户端更新、维护公告及归档。', '不使用即将上线的地区及限时内容。'),
    reference('CREATE', 'Steam 当前服开局与职业体验', GUIDE, 'firsthand_gameplay', 'Character Creation、The Four Classes、Level 20 栏，初始外观、职业、进阶任务。', '用游戏菜单和职业角色，不列实战动作。'),
    reference('MAP', 'Steam 正式客户端 Elgore 和 Varlone 路线记录', 'https://steamcommunity.com/app/2962300/discussions/0/510696183800344971/', 'firsthand_gameplay', '玩家确认 Elgore 的地图出口通往王都，世界地图可查看相邻区域。', '只问地图或剧情体验。'),
    reference('ROADS', '正式服王都、地区与 Maidens 地图体验', GUIDE, 'firsthand_gameplay', '1 to 65 栏，Varlone、Taskona Valley、Forest of Shadows、Maragorne、城内传送 NPC。', '传送题明确已登记，只用游戏内金币。'),
    reference('HANDBOOK', 'Lesta Games 2025 年 10 月正式内置指南更新', 'https://store.steampowered.com/news/posts/?enddate=1759408366&feed=steam_community_announcements', 'developer', '内置指南的角色发展、物品、NPC 与服务、地区、社交分类。', '仅游戏界面分类。'),
    reference('KING', 'Steam 正式成就里的国王委托和传送', STATS, 'official_game_data', 'Audience with the King、Teleport from Maiden to Maiden、等级里程碑。', '不泛化为随时能接到国王任务。'),
    reference('GEAR', 'Steam 正式服装备栏与市场体验', GUIDE, 'firsthand_gameplay', 'Equipment、Seals、Cards 栏，装备品级、印记、卡槽与金币市场。', '仅游戏界面的物品取舍。'),
    reference('COLLECT', 'Steam 正式服收集、制作、商店与公会成就', STATS, 'official_game_data', '宝箱计数、第一张怪物卡、宠物、+1、附加印记、制作、摊位、公会。', '仅用已公布的里程碑。'),
    reference('OPENING', '当前 Steam PC 的开局实机', 'https://www.youtube.com/watch?v=vMbhK8zb-0g', 'firsthand_gameplay', 'Steam PC 角色、城镇、早期任务和角色菜单。', '不把展示角色视作固定默认。'),
]


SLOTS = [
    ('捏一个新角色', '初始职业、外观和账号内另建角色各是一种选择。', [
        ('开《皇室任务》新角色，你先想玩法师，还是想从战士起步？', 'PC CREATE OPENING',
         [('选法师，想看元素法术能走到哪一步', 'b'), ('选战士，想以后照顾队友', 'o')]),
        ('角色创建页能调外观，也能直接用默认脸。你会先捏一会儿，还是立刻进 Elenia？', 'PC CREATE OPENING',
         [('先把外观调顺眼，这个人之后要看很久', 'a'), ('用默认脸，想先看看王国长什么样', 'w')]),
        ('老角色已玩熟。新号是选另一个初始职业，还是用熟悉的职业换个外观重来？', 'CREATE OPENING',
         [('换职业，这回想试一套没用过的天赋', 'b'), ('留原职业，想按自己喜欢的样子再玩一遍', 'r')]),
    ]),
    ('有两条路先去哪边', '王都、谷地与登记点对应不同地图体验。', [
        ('在 Elgore 的地图上看到通往王都 Varlone 的出口。你先过去，还是留在本地把手头任务做完？', 'MAP ROADS OPENING',
         [('去王都，先看看那里有哪些新地方', 'w'), ('做完本地任务，回来就不用再跑一趟', 'q')]),
        ('Varlone 和 Taskona Valley 的传送点都已登记。今晚你先回城整理背包，还是继续在谷地转一圈？', 'ROADS KING GEAR',
         [('先回城，把这一路捡的东西归一归', 'y'), ('先留在谷地，有块地方还没仔细逛', 'w')]),
        ('刚走到 Forest of Shadows 的边上。你会先进林子看看，还是往熟悉的 Taskona Valley 回头转转？', 'ROADS PC',
         [('进林子，第一次来最想看看这里的样子', 'w'), ('回谷地，想再走一遍已经熟悉的路', 'h')]),
    ]),
    ('内置指南先查哪类', '真实入门分类各给一个具体要解决的问题。', [
        ('第一次进 Varlone，想看都有哪些服务。你会先开指南里的 NPC 分类，还是直接在街上找？', 'HANDBOOK ROADS MAP',
         [('查 NPC，先找准今天要去的那一家', 'q'), ('上街看看，想顺便熟悉王都长什么样', 'w')]),
        ('背包里第一次出了怪物卡。你会先翻指南的物品栏，还是先发给一起玩的朋友看看？', 'HANDBOOK GEAR COLLECT',
         [('读说明，想弄清能装在哪件装备上', 'b'), ('给朋友看看，想一起猜猜这张好不好用', 'o')]),
        ('手册里既能查新地区，也能了解公会。你下次上线想先按哪一页的线索去玩？', 'HANDBOOK ROADS COLLECT',
         [('按地区页走，找张自己没踏进去的图', 'w'), ('看公会那页，想找些能一起玩的玩家', 'o')]),
    ]),
    ('20 级转职怎么定', '只用确切存在的进阶职业与当前客户端的预览。', [
        ('法师到了 20 级。你想选 Sorcerer 照应队友，还是选 Warlock 试另一套魔法？', 'PC CREATE',
         [('选 Sorcerer，和朋友玩时有人需要我照应', 'o'), ('选 Warlock，想看看混沌魔法怎么搭配', 'b')]),
        ('战士的进阶任务开了。你会先读两条职业的技能，还是直接选自己喜欢的角色设定？', 'PC CREATE',
         [('先看技能说明，确认它玩起来像不像我想的', 'p'), ('先按角色设定选，想当什么样的人更重要', 'r')]),
        ('弓手到了选 Hunter 或 Sniper 的时候。你会为喜欢的职业自己定，还是先听常组队的朋友怎么看？', 'PC CREATE',
         [('自己做决定，这个角色要按我喜欢的方式养', 'r'), ('和朋友先聊聊，想知道哪种更适合一起玩', 'o')]),
    ]),
    ('装备怎么花手上的游戏道具', '分别用卡槽、印记与强化三套独立系统。', [
        ('手上有一张合用的怪物卡，身上的装备也有空槽。你会现在插卡，还是等下一件常用装备？', 'GEAR COLLECT',
         [('现在插，想早点试出穿上有什么变化', 'f'), ('先留着，等拿到打算长期穿的那件', 'g')]),
        ('装备已有一个能用的印记。你会保留它，还是拿现有材料再试一个印记？', 'GEAR COLLECT',
         [('保留，省下材料给还空着的装备', 'y'), ('再试一次，想找更合我这套配装的属性', 'b')]),
        ('背包的材料刚够给一件装备做第一次强化。你会先升常用的装备，还是留给打算换上的那件？', 'GEAR COLLECT',
         [('先升常穿的，玩这一段就能看到变化', 'f'), ('留给下一件，它在我的配装里会穿更久', 'g')]),
    ]),
    ('王都里怎么处理背包', '游戏摊位、市场与制作菜单的确切安排。', [
        ('捡到一张用不上的怪物卡。你会按王都市场里的行情挂出去，还是留作第一张收藏？', 'GEAR COLLECT',
         [('挂出去，刚好攒金币换个更常用的东西', 'y'), ('留着，想把自己遇到的怪物卡一点点存起来', 'c')]),
        ('手里有足够的游戏材料，市面也在卖同一件成品。你会在游戏里自己做，还是直接用金币买？', 'COLLECT GEAR',
         [('自己做，想看看材料终于凑齐能换来什么', 'i'), ('买现成的，想把今晚的时间留给任务', 'q')]),
        ('开过一轮宝箱后攒出几样可卖的东西。你会现在摆摊，还是等再攒一批一起处理？', 'COLLECT GEAR',
         [('现在摆，顺手看看有人需要什么', 'o'), ('等一批，下回回城一次清干净', 'y')]),
    ]),
    ('一次上线只够办一件', '国王任务、公会与角色界面是不同短时选择。', [
        ('已经能接“觐见国王”，手头还压着一条支线。你会先去见 Roland，还是先把支线收尾？', 'KING PC OPENING',
         [('先见国王，想听他为什么召集志愿者', 's'), ('先收尾，已经做到这一步想要个交代', 'q')]),
        ('在王都收到公会邀请。你会先去跟成员打个招呼，还是照原计划一个人去谷地走走？', 'HANDBOOK COLLECT ROADS',
         [('先去打招呼，下次就能约着一起玩', 'o'), ('照原计划走，今天想按自己的步调看地图', 'w')]),
        ('升级了，新天赋在列表里，背包也有新装备。你会先读能开的天赋，还是先换装备看看面板？', 'CREATE GEAR',
         [('先看天赋，想决定下一步往哪条路养', 'b'), ('先换装备，看看角色数值马上变了多少', 'f')]),
    ]),
    ('今晚先留下什么成果', '不同游戏记录提供可选择且不依赖限时活动的落点。', [
        ('宝箱成就还差一两个。你会沿已经熟悉的地图继续找，还是坐传送去没逛过的地区？', 'COLLECT ROADS KING',
         [('留在熟地方，把这段宝箱计数做完', 'c'), ('换个地方，想看没去过的地图里有什么', 'w')]),
        ('拿到第一只宠物后，你会先带它在 Varlone 转转，还是直接带它出城接着做任务？', 'COLLECT MAP ROADS',
         [('先在城里转转，想看它跟在后面是什么样', 'h'), ('带它出城，正好有一段委托想做完', 'q')]),
        ('一级一级升上来后，装备已做过 +1。你会把下一份材料用在别的装备上，还是留着给这件往上升？', 'COLLECT GEAR',
         [('换一件补上，想先把整套装备配得差不多', 'y'), ('留给这件，想看看它还能被我养到什么样', 'g')]),
    ]),
    ('回想 Elenia 最先浮现哪一站', '王都王宫、地区视觉与往返进度均有出处。', [
        ('做完“觐见国王”时，你更记得 Roland 说了什么，还是自己终于站到王都里的那一下？', 'KING MAP PC',
         [('记得国王的话，开始懂得王国在等谁来帮忙', 's'), ('记得自己站在王都，角色像真的走到故事里面了', 'r')]),
        ('想到 Forest of Shadows，你更记得刚踏进林子的感觉，还是和 Taskona Valley 很不一样的画面？', 'ROADS PC',
         [('第一次踏进去，最想看看地图另一头接什么', 'w'), ('画面的反差，走过以后这两张图很容易认', 'a')]),
        ('反复往返 Varlone 和外面的地图时，你更喜欢推着任务去新地方，还是兜一圈回到熟悉的王都？', 'MAP ROADS OPENING',
         [('沿任务去新地方，想知道下一段会遇见谁', 's'), ('回到王都，最喜欢把它当起点慢慢逛', 'h')]),
    ]),
    ('哪段养成最有印象', '进阶选择、第一件强化与印记结果分别回顾。', [
        ('角色第一次选好进阶职业后，你更喜欢终于定下玩法，还是一下子有了许多新天赋可研究？', 'CREATE PC',
         [('定下玩法，喜欢这个角色越来越像自己想的样子', 'r'), ('新天赋，想看看哪些以后能配到一起', 'b')]),
        ('第一次给装备升到 +1，你更记得数值变了，还是记得慢慢攒到材料的过程？', 'COLLECT GEAR',
         [('数值变了，拿起来对比那下最清楚', 'f'), ('攒材料，玩了好几段才做成这件事', 'g')]),
        ('给装备做过印记后，你先想起哪一种乐趣？', 'COLLECT GEAR',
         [('第一次出现我想要的属性，看到结果时很高兴', 'f'), ('把印记和已有的卡片搭得合适，后来越穿越顺', 'b')]),
    ]),
    ('你更喜欢什么时候有人一起', '公会、玩家摊位及道具分享记录对应社交或现场对照偏好。', [
        ('在《皇室任务》进过公会后，你更记得第一次认识熟人，还是终于找到愿意一起清委托的人？', 'COLLECT HANDBOOK PC',
         [('认识熟人，每次上线都还有人可以说两句', 'o'), ('一起完成委托，原本拖着的几件事终于做了', 'q')]),
        ('在王都摆过摊后，你更记得玩家来买时的热闹，还是那次终于攒到了想要的金币？', 'COLLECT GEAR',
         [('摊位热闹，站在那里能看到别人在找什么', 'o'), ('攒到金币，前面捡的零碎真的派上了用场', 'g')]),
        ('跟朋友在聊天里分享过装备时，你更喜欢一起讨论属性，还是等自己穿一段以后再说感受？', 'GEAR CREATE',
         [('一起讨论，别人能想到我没考虑的搭法', 'o'), ('先自己穿一段，回来能说清楚到底哪里好用', 'f')]),
    ]),
    ('哪些东西值得留作纪念', '卡片、宠物和宝箱都来自本客户端确定的收集项目。', [
        ('现在再看第一张怪物卡，你先想起终于捡到它，还是第一次拿它给装备配出效果？', 'COLLECT GEAR',
         [('捡到它，那张卡留着能想起早期玩过的地方', 'c'), ('配出效果，真正装上以后才明白能做什么', 'b')]),
        ('回想第一只宠物，你更在意它后来经常跟着你，还是成就第一次亮起来的那一下？', 'COLLECT PC',
         [('跟着我，跑再熟的图也多了个小伙伴', 'h'), ('成就亮了，第一次有宠物的记录留在这了', 'c')]),
        ('宝箱成就涨到十个、五十个时，你更爱看数字留下记录，还是想起自己在哪些地方遇到过箱子？', 'COLLECT ROADS',
         [('看数字，每过一个里程碑想再添几件', 'c'), ('想起路过的地方，几张图是在找箱子时认识的', 'w')]),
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
            'interpretation_boundary': '仅按 Royal Quest Online 现行 Steam Windows 公服内的游戏世界与付费无关的体验选择。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.royal-quest-online', '皇室任务 Royal Quest Online', ['steam-2962300'],
    'Lesta Games／East Games 旗下 Steam Windows 正式在线客户端（public 26874214，本体）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('标题采用 Steam 官方中文商店名称，界面原文与中文说明并用，当前正式版语言表列英语和俄语。',
           '网络服务必需，以正式服已实装的永久游戏进度为准，无需订阅、外部工具或限时活动。',
           '角色分支、城镇服务、收集与日常进度均为虚构游戏内容。'),
)]
