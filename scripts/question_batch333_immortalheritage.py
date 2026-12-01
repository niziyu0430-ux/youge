"""Valor Mortis (Steam Windows, 2828710)."""

from question_authoring import SIGNALS, pack, source


def _source(key, title, url, kind, supports, limits):
    return {**source('VM333_' + key, title, url, kind, supports, limits), 'checked_at': '2026-12-01'}


SOURCES = [
    _source('PC', 'Steam 正式商店：Valor Mortis',
            'https://store.steampowered.com/app/2828710/Valor_Mortis/', 'official_product',
            '原生 Windows 单人正式版和威廉的架空故事', '只使用正式本体已经开放的内容。'),
    _source('CN', 'Steam 中文官方发布与更新',
            'https://steamcommunity.com/app/2828710/allnews/?l=schinese', 'official_product',
            '官方简中名不朽遗志、正式发行及剧情和支线修复', '未实装的新周目不用于出题。'),
    _source('FIRST', 'PowerPyx 正式版第一章收集实测',
            'https://www.powerpyx.com/valor-mortis-chapter-1-revival-collectible-locations/',
            'firsthand_gameplay_reference', '复苏、第一盏冥灯、猛攻拱门藤蔓和战壕宝箱', '只涉及虚构路径和收集。'),
    _source('LAMP', '完整实玩流程：冥灯名与快速传送',
            'https://www.gamersky.com/handbook/202610/2227791.shtml', 'firsthand_gameplay_reference',
            '传送开放时间及战场、灰烬山谷、村庄、洞穴和郊区目的地', '只在解锁后比较已点亮的冥灯。'),
    _source('QUEST', 'PowerPyx 正式版逐项实玩：20 个支线',
            'https://www.powerpyx.com/valor-mortis-all-side-quest-locations/',
            'firsthand_gameplay_reference', '各支线人物、实有对话、任务物件及顺序', '只采用支线中非暴力的互动与回顾。'),
    _source('FARE', 'PC Gamer 实玩：未竟的告别对话',
            'https://www.pcgamer.com/games/action/valor-mortis-an-unheard-farewell-walkthrough/',
            'firsthand_gameplay_reference', '在灰烬山谷给副官报信，选择实话或谎言', '问扮演体验，不讨论找人过程。'),
    _source('CROW', 'PC Gamer 实玩：稻草人的两件东西',
            'https://www.pcgamer.com/games/action/valor-mortis-the-scarecrow-walkthrough/',
            'firsthand_gameplay_reference', '画信、挂坠、谷仓阁楼和记忆', '不描述受伤或受困手法。'),
    _source('STORY', '正式版界面实拍：睡前故事',
            'https://allthings.how/valor-mortis-bedtime-stories-walkthrough-storybook-location-and-rewards/',
            'firsthand_gameplay_reference', '孩子、故事书、是否读故事和任务日志界面', '仅用可验证的还书对话。'),
    _source('HOME', '正式版界面实拍：洞穴思乡支线',
            'https://allthings.how/valor-mortis-homesick-side-quest-walkthrough-in-the-caverns/',
            'firsthand_gameplay_reference', '最后余晖的思乡来信、母亲记忆、主支线日志',
            '不涉及现实危险操作或书信悲剧细节。'),
    _source('AMBER', 'PC Gamer 实机琥珀页',
            'https://www.pcgamer.com/games/action/valor-mortis-amber-equip/',
            'firsthand_gameplay_reference', '五级开放首格、冥灯换装、重复获得提升效果', '仅及角色成长界面。'),
    _source('COL', 'PowerPyx 正式版琥珀收藏',
            'https://www.powerpyx.com/valor-mortis-all-amber-locations/',
            'firsthand_gameplay_reference', '物品栏琥珀页、各琥珀出处、通关后仍可收齐', '不涉及实物与武器。'),
    _source('PERF', 'TechRadar Windows 实玩与画面设置',
            'https://www.techradar.com/gaming/valor-mortis-review', 'firsthand_gameplay_reference',
            'PC 画质预设、帧生成支持与手柄实玩', '只用玩家设备明确支持的设置。'),
    _source('END', 'PowerPyx 正式版第十一章及通关回返',
            'https://www.powerpyx.com/valor-mortis-chapter-11-reflection-endgame-collectible-locations/',
            'firsthand_gameplay_reference', '倒影、通关后回到世界继续前往旧区域', '不假设新周目与是否重看结尾。'),
]


def _slot(number, topic, purpose, cases):
    variants = []
    for index, (scene, prompt, references, choices) in enumerate(cases):
        offset = (number + index - 1) % len(choices)
        variants.append({
            'key': ('V1', 'ALT1', 'ALT2')[index], 'scene': scene, 'text': prompt,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': ['VM333_' + key for key in references.split()], 'modes': [],
            'options': [
                {'id': chr(65 + position), 'label': label, 'signal': SIGNALS.get(signal, signal)}
                for position, (label, signal) in enumerate(choices[offset:] + choices[:offset])
            ],
            'design_purpose': purpose,
            'interpretation_boundary': '按正式 Steam 版《不朽遗志》的实玩经历作答，没玩过这个情境可换题。',
        })
    return {'number': number, 'scene': topic, 'variants': variants}


PACKS = [pack(
    'valormortispc333', '不朽遗志', ['steam-2828710'],
    'One More Level 的 Valor Mortis，2026 年发行的 Steam Windows 单人本体。',
    [
        _slot(1, '遇见岔路时', '比较顺着目标推进、为好奇或为收藏停步。', [
            ('猛攻拱门第一次走到冥灯', '第一次点亮猛攻拱门的冥灯，你会往前走，还是折回去看看那片金色藤蔓？', 'FIRST LAMP',
             [('沿着大路走，想知道前面有什么', 'q'), ('转回去，想看看藤蔓后面藏着什么', 'w')]),
            ('战壕木台与宝箱方向', '战壕里看见能走的木台，旁边还拐出一条小路。你先去哪边？', 'FIRST',
             [('先走木台，把这段路走通', 'q'), ('先看小路，会留意沿途的箱子', 'c')]),
            ('田野出来看到稻草人', '沦陷的村庄里，田野冒出一段声音。你会先走过去听，还是接着去集市？', 'CROW LAMP',
             [('靠过去，想听是怎么回事', 'r'), ('先找集市，改天再回来听', 'q')]),
        ]),
        _slot(2, '谁来决定人情', '比较照顾对方感受、坦诚或游戏节奏。', [
            ('马车窗口副官问起侦察兵', '回到灰烬山谷的马车旁，副官问起手下的消息。你会说实话，还是瞒着他？', 'FARE',
             [('照实说，让他知道发生了什么', 's'), ('先瞒着他，不想当面告诉他', 'r')]),
            ('村长家的纺车边', '在村长家的纺车旁轮到你选了。你会叫醒睡着的女孩，还是让她继续睡？', 'QUEST',
             [('叫醒她，想看看她醒来会怎样', 'w'), ('让她睡，不打扰她', 'h')]),
            ('故事书还给审判广场孩子', '把书还给审判广场的两个孩子后，你会留下来读一段，还是把书交给他们就走？', 'STORY CN',
             [('留下来给他们读一段', 'r'), ('把书交给他们，继续我手头的事', 'q')]),
        ]),
        _slot(3, '今天在哪盏灯停', '比较传送后选择推进、折返或自由探索。', [
            ('开放传送后从灰烬山谷回旧地', '重整旗鼓结束后，冥灯能传送了。你会先回猛攻拱门补漏，还是接着去沦陷的村庄？', 'FIRST LAMP',
             [('回猛攻拱门，早先有东西没找到', 'c'), ('往沦陷的村庄走，先看看新地方', 'w')]),
            ('村庄激活田野与集市同时有故事', '田野和集市都能传送了。你想先去追稻草人的两件旧物，还是看看集市那张空摇篮？', 'LAMP QUEST',
             [('去田野，想把两件东西找齐', 'c'), ('去集市，空摇篮让我惦记', 'r')]),
            ('郊区灯塔和港口已点亮', '郊区的灯塔和港口都点亮了。你想再去哪个地方，看第一遍漏掉的东西？', 'LAMP',
             [('灯塔，想回去看周围的地形', 'w'), ('港口，想翻翻还没留意的角落', 'c')]),
        ]),
        _slot(4, '琥珀怎么养', '比较熟悉的效果、探索奖励和配装试验。', [
            ('首次五级亮起首个琥珀槽', '威廉升到五级，首个琥珀槽刚亮。手里有两三枚时，你倾向先装哪种？', 'AMBER COL',
             [('先用跟平常玩法最搭的那枚', 'b'), ('装个没见过的效果，在游戏里试试', 'i')]),
            ('收藏页看到熟悉琥珀重复强化', '又开到一枚已经装备的琥珀，效果变强。下次坐冥灯，你会继续用它，还是给别的腾位置？', 'AMBER',
             [('继续用它，想感觉这次强化的差别', 'f'), ('试库存里还没装过的琥珀', 'b')]),
            ('新槽已解锁或熟悉搭配之外留一格', '已经有一枚趁手的琥珀，十五级又亮了一格。你想叠加相近的收益，还是补一个不同效果？', 'AMBER',
             [('把眼下用得顺手的思路再做强', 'b'), ('加一种目前配装没有的效果', 'i')]),
        ]),
        _slot(5, '物件拿到手以后', '比较就地完成、保留悬念或继续手边计划。', [
            ('摇篮曲拿到床上的玩具', '在沦陷的村庄找到床上的玩具，你会现在送回摇篮，还是先逛完集市附近？', 'QUEST LAMP',
             [('带回摇篮，想马上看看会发生什么', 's'), ('把集市这一带逛完再折回', 'w')]),
            ('稻草人拿到其中一件物品', '稻草人要的两件东西已经找到一件。你会回去问问他，还是想先把另一件找齐？', 'CROW QUEST',
             [('回去和他说话，也许有别的话可听', 'r'), ('带齐两件再去，省得来回跑', 'y')]),
            ('米雷克家发现长凳上的纸条', '乌头草田那间房子里，板凳上放着米雷克的纸条。你会停下来细读，还是先逛完这间房？', 'QUEST LAMP',
             [('细读米雷克写了什么', 's'), ('先看看屋里还有哪些东西', 'w')]),
        ]),
        _slot(6, '从手记找线头', '比较追一条线、核对主线与按记忆索引。', [
            ('洞穴一叠来信让支线新增', '在最后余晖附近读完思乡来信，你会在手记里看这条支线，还是翻回当前主线看下一站？', 'HOME',
             [('打开思乡支线，想记住信里的人', 's'), ('翻回主线，把洞穴这一段走完', 'q')]),
            ('日志里同时出现主线复苏和故事条目', '歇下来翻手记，发现复苏那页有图有字。你会看完章节摘要，还是合上手记继续走？', 'PC HOME',
             [('读完，想把威廉刚经历的事情理顺', 's'), ('接着走，我更愿意边走边看', 'w')]),
            ('任务页已完成的迷失男孩和未完成以艺术之名', '手记里能看到迷失男孩已经划掉，以艺术之名还没结束。你会打开哪一条？', 'QUEST STORY',
             [('看迷失男孩，想再理一遍米雷克那段', 's'), ('看以艺术之名，把画家的线索接上', 'p')]),
        ]),
        _slot(7, '老地方还剩什么', '比较补完具体任务、收集检查与随意探索。', [
            ('低语之岛祠边读到伯劳鸟歌谣', '低语之岛的木祠边读到歌谣一段。你会继续找后半首，还是按原路往郊区集市广场走？', 'QUEST LAMP',
             [('留在岛上，想听完整歌谣', 's'), ('往集市广场走，先看看新地段', 'w')]),
            ('熬过第一章后再回战壕', '战壕冥灯能传送了，你还差那里的钢铁之握。你会专门补上，还是等别的事顺路？', 'FIRST COL LAMP',
             [('回战壕把那一枚补上', 'c'), ('有别的事再一起做，先不折返', 'y')]),
            ('倒影走完后继续留在原周目', '走完《倒影》还可以回旧地方。你会多跑几趟补琥珀，还是回之前有支线没讲完的地方？', 'END COL QUEST',
             [('把库存里还缺的几种琥珀找齐', 'c'), ('接着听没走完的人物故事', 's')]),
        ]),
        _slot(8, 'PC 上怎么玩得顺', '比较画面层次、反馈和操控习惯。', [
            ('进郊区前重新试 PC 帧生成', '第一次到郊区，画面细节和帧数只能先顾一头。你更想调哪个？', 'PERF LAMP',
             [('适度降画质，先让走动和转身更流畅', 'f'), ('留住高画质，在街上多看几眼', 'a')]),
            ('接上手柄后回旧路试走', '你手边有手柄也有键鼠。再走一次猛攻拱门时，你会用哪套操作？', 'PERF FIRST',
             [('保持一直用的那套，移动已经习惯', 't'), ('切到另一套，在熟路上试试区别', 'i')]),
            ('回到洞穴看帧生成开关差别', '电脑支持帧生成。再次进旧矿场前，你会开着它让画面更顺，还是先关掉试手感？', 'PERF LAMP',
             [('开着，走矿道时想看清连续的画面', 'a'), ('关掉走一小段，比较转身的反馈', 'f')]),
        ]),
        _slot(9, '记得威廉眼中的什么', '比较记忆叙事、地点和主角代入。', [
            ('威廉开场醒来与架空年代', '回想威廉在战场醒来那一幕，你先想到他的过去，还是那个时代的景象？', 'PC FIRST',
             [('想知道他怎么到了这个地步', 's'), ('仍记得站在那片战场里的感觉', 'a')]),
            ('谷仓阁楼的两个人相见', '稻草人支线回到谷仓阁楼时，你更记得两个人的往事，还是终于猜到挂坠和画信的去处？', 'CROW',
             [('两个人原来在这里见过，最记得这点', 'r'), ('喜欢两件旧物和阁楼接起来的感觉', 'p')]),
            ('洞穴遇到母亲的记忆', '最后余晖那段母亲的记忆，你最记得她牵挂的人，还是洞穴里突然响起的话？', 'HOME',
             [('担心家人的那份心情', 'r'), ('之前还在四处摸索，忽然听到声音', 'a')]),
        ]),
        _slot(10, '回走这条路为了什么', '比较方位认知、搜集和熟练反馈。', [
            ('破败小路与攀登处走通后回到灰烬', '在灰烬山谷把破败小路和攀登处走通后，再回来时你更享受哪一点？', 'LAMP FARE',
             [('几段路终于能在脑子里拼起来了', 'p'), ('还是常会找到第一次走漏的小地方', 'w')]),
            ('旧矿场到矿车轨道回忆地形', '从旧矿场走到矿车轨道后，哪种感觉你更熟悉？', 'LAMP',
             [('再走一次就能认路，喜欢这种熟悉感', 't'), ('地下居然还有不同的景象，想多转转', 'w')]),
            ('首次回到沦陷村庄的果园和田野', '村庄的田野、集市和果园都能来回走时，你最在意冥灯省下的路，还是各地的景象差别？', 'LAMP',
             [('做上次留下的事更方便了', 'y'), ('几个地方光看景色就能认出来', 'a')]),
        ]),
        _slot(11, '奖励进包以后怎么想', '比较收藏、成长验证和角色故事。', [
            ('第一枚无底之井到手', '从金色藤蔓后的箱子拿到无底之井时，你更满意发现了暗处，还是多一种养成选择？', 'FIRST AMBER',
             [('之前没留意的地方藏着东西，很惊喜', 'w'), ('想快点用上，看它会不会改变手感', 'b')]),
            ('村庄完成摇篮曲拿明日之诺', '空摇篮里有了玩具、明日之诺也进了背包。你事后更记得哪一边？', 'QUEST COL',
             [('还是记得那个空摇篮怎么变了', 'r'), ('记得琥珀是这样拿到的，收藏多了一格', 'c')]),
            ('琥珀物品栏已经填了不少', '琥珀页已经摆了不少，但有的从没用过。你平时更在意用处，还是每种都见一次？', 'AMBER COL',
             [('更记得自己确实装过、试过的琥珀', 'b'), ('想看看全收齐时那一页长什么样', 'c')]),
        ]),
        _slot(12, '最留得住的细节', '比较人物评价、叙事拼接与音画印象。', [
            ('第一次走出审判广场进入孤儿之城', '说到孤儿之城，你会先想起审判广场的街景，还是那些在城里说话的孩子？', 'LAMP STORY',
             [('先想到广场和那些街道的样子', 'a'), ('先想到孩子们说的话', 'r')]),
            ('在旧风车附近读到特使来信', '在旧风车附近看到特使的信后，你最想知道写信的人后来怎样，还是怎么会在这里捡到它？', 'QUEST LAMP',
             [('想知道特使后来碰到了什么', 'r'), ('喜欢从落款和地点捋过去的线索', 'p')]),
            ('倒影之后回顾可选故事', '走完《倒影》再回想这一趟，你记得更清楚的是威廉的故事，还是半路上捡过的那些信？', 'END PC QUEST',
             [('更记得威廉这一路知道了哪些事', 'r'), ('那些信里的旁人往事更留得住', 's')]),
        ]),
    ],
)]
