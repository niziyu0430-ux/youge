"""STRANGER OF PARADISE FINAL FANTASY ORIGIN, Steam Windows base game (1358700)."""

from question_authoring import SIGNALS, pack, source


def _source(key, title, url, kind, supports, limits):
    return {**source('FF319_' + key, title, url, kind, supports, limits), 'checked_at': '2026-12-01'}


SOURCES = [
    _source('PC', 'Steam 简中：STRANGER OF PARADISE FINAL FANTASY ORIGIN',
            'https://store.steampowered.com/app/1358700/STRANGER_OF_PARADISE_FINAL_FANTASY_ORIGIN/?l=schinese',
            'official_product', '2023 Steam Windows、简中文本|柯内利亚、海盗据点、纯白灵峰|三篇季票内容',
            'Windows 的其他首发平台是 2022 年；问卷只用本篇。'),
    _source('NAME', 'IGN 中国与台湾的同作双译名和实玩',
            'https://www.youtube.com/watch?v=zE7mkdQb8kc', 'firsthand_gameplay_reference',
            '简中天堂的异乡人、繁中乐园的异乡人均指同一作',
            '厂商 Steam 产品栏保留英文，问卷用可辨识的简中名称。'),
    _source('STEAM', 'Square Enix 宣布正式版在 Steam 推出',
            'https://www.square-enix-games.com/en_US/news/stranger-of-paradise-final-fantasy-origin-steam',
            'official_product', '2023 Steam 上线|杰克和同伴|本作与系列初代的关联',
            '与 2022 其他平台首发分开。'),
    _source('JOBOFF', 'Square Enix 本体职业与铁匠铺说明',
            'https://www.square-enix-games.com/en_GB/news/stranger-of-paradise-final-fantasy-origin-fiends-jobs-more',
            'official_product', '杰克两组职业、适性、铁匠铺升级与分解|海底神殿、地灵洞窟',
            '仅使用本体职业、普通装备与界面。'),
    _source('CAST', '官方繁中作品页：主角、同伴和原作地点',
            'https://www.playstation.com/zh-hant-tw/games/stranger-of-paradise-final-fantasy-origin/',
            'official_product', '杰克·加兰德、亚修、杰德、妮翁、索菲娅、莎拉|水晶、原版不同难度',
            '使用跨平台的本体角色和剧情，避开平台按键。'),
    _source('DEVICE', '制作人访谈：杰克的设备与角色设计',
            'https://blog.zh-hant.playstation.com/2022/02/07/20220207-ffo/',
            'official_product', '野村和开发团队谈杰克手持设备、服装、职业与初代主题',
            '只采用游戏内表现。'),
    _source('PATCH', '光荣与 Square Enix 正式通用更新：预设与外观',
            'https://www.gamecity.com.tw/finalfantasy_origin/eng/topics/221025.html',
            'official_update', '通用补丁中的预设复制、外观、仅换杰克、任务目的显示及筛选',
            '只取所有版本可用的更新段，避开次元迷宫。'),
    _source('JOBS', '玩家实测的本体职业树及装备分组',
            'https://eip.gg/ffo/guides/jobs/', 'firsthand_gameplay_reference',
            '白魔道士、黑魔道士、赤魔道士、贤者|职业点、灵魂碎片、魔方打开职业树',
            '只用 Basic/Advanced/Expert 本体部分。'),
    _source('GEAR', '玩家实测装备、两套职业和适性菜单',
            'https://eip.gg/ffo/guides/equipment/', 'firsthand_gameplay_reference',
            '战斗设置、装备等级与适性、两组装备、同伴限制、拆解、双槽防具',
            '不使用武器操作。'),
    _source('FIRST', '玩家实录与说明：序章、魔方、世界地图',
            'https://eip.gg/ffo/guides/prologue-and-illusion-at-journeys-end-walkthrough/',
            'firsthand_gameplay_reference', '初到柯内利亚、柯内利亚居民菜单|混沌神殿的魔方和困难设置',
            '只采用正式版已存在选项和安全情境。'),
    _source('WIND', '玩家实录与说明：风之水晶任务后的同伴职业',
            'https://eip.gg/ffo/guides/memories-of-wind-walkthrough/',
            'firsthand_gameplay_reference', '妮翁骑士、杰德武士、亚修狂战士、索菲娅龙骑士的解锁时点',
            '这些同伴职业都在本体开放。'),
    _source('QUEST', 'Steam 同版实玩：隐藏支线记忆与通关后',
            'https://steamcommunity.com/sharedfiles/filedetails/?id=2968721217',
            'firsthand_gameplay_reference', '湿地、熔岩山、地灵洞窟等主线的隐藏记忆|本体混沌难度、主支线和成就',
            '只取追加篇之前的本体章节。'),
    _source('CN', '简中版职业菜单的实玩截图',
            'https://www.gamersky.com/handbook/202203/1468871.shtml',
            'firsthand_gameplay_reference', '格斗家、赤魔道士、贤者等简中职业名称及职业树',
            '使用 PC 正式版仍对应的职业和机制。'),
    _source('RUN', 'Windows 本体全流程实录',
            'https://www.youtube.com/watch?v=OQX2vnw3oHg', 'firsthand_gameplay_reference',
            '原作柯内利亚、彩色珊瑚和雪山、回忆及结尾',
            '仅采用章节见闻，不提供战斗步骤。'),
    _source('MULTI', '玩家实测同版在线合作说明',
            'https://eip.gg/ffo/guides/multiplayer/', 'firsthand_gameplay_reference',
            '同任务主客选择、配队、单人和多人、在线短语',
            '不使用主机按键，单人玩家在同一题位有替代。'),
]


def _slot(number, topic, purpose, cases):
    variants = []
    for index, (scene, text, references, choices) in enumerate(cases):
        offset = (number + index - 1) % len(choices)
        variants.append({
            'key': ('V1', 'ALT1', 'ALT2')[index], 'scene': scene, 'text': text,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': ['FF319_' + key for key in references.split()], 'modes': [],
            'options': [
                {'id': chr(65 + position), 'label': label, 'signal': SIGNALS.get(signal, signal)}
                for position, (label, signal) in enumerate(choices[offset:] + choices[:offset])
            ],
            'design_purpose': purpose,
            'interpretation_boundary': '按 Steam 本体玩过的任务或系统作答。没体验过可以换题。',
        })
    return {'number': number, 'scene': topic, 'variants': variants}


PACKS = [pack(
    'strangerofparadisepc319', '天堂的异乡人 最终幻想起源', ['steam-1358700'],
    'STRANGER OF PARADISE FINAL FANTASY ORIGIN，2023 Steam Windows 本体。中文大陆常见名天堂的异乡人，繁中玩家也称乐园的异乡人。',
    [
        _slot(1, '下一关给杰克配什么', '比较延续熟悉职业、尝试新搭配和给队伍补能力。', [
            ('神殿前第一次选两组职业', '进混沌神殿前，杰克有两组职业。你会留开局的搭配，还是换一组格斗家？', 'PC NAME FIRST JOBS CN',
             [('留原来的两组，先把这套摸熟', 't'), ('换一组格斗家，看看玩起来有什么不同', 'i')]),
            ('海底神殿备选白魔道士', '去海底神殿前，白魔道士已经开了。你会把它加进第二套，还是保留当前职业？', 'JOBS JOBOFF CN',
             [('把白魔道士配上，想给队友多留一点支援', 'r'), ('留住第二套，继续练现在的手感', 't')]),
            ('水晶幻境下一趟用新赤魔', '重玩水晶幻境前，你会先装上新开的赤魔道士，还是继续用已经配熟的职业？', 'QUEST JOBS JOBOFF',
             [('装赤魔道士，试着把两种法术放一组', 'b'), ('继续用熟悉的职业，看能不能玩得更顺', 't')]),
        ]),
        _slot(2, '职业点用在眼前还是下个职业', '观察延续、达成职业目标与扩宽玩法。', [
            ('白魔黑魔树的贤者路', '白魔道士和黑魔道士的树都开了，离贤者还差几项。你打算先把点花在哪？', 'JOBS JOBOFF',
             [('先点通贤者需要的节点', 'g'), ('先学这两组现在就会用到的能力', 'b')]),
            ('迷宫魔方前看到职业点够用', '主线走到一个魔方，当前职业正有点数。你会停下来点树，还是打完这段再看？', 'FIRST JOBS JOBOFF',
             [('停一下，把这次能用的点数花掉', 'b'), ('继续下一个房间，出了迷宫再一起整理', 'g')]),
            ('给新职业花灵魂碎片', '刚开了一个想试的职业，手里有灵魂碎片。你会马上用，还是留着以后？', 'JOBS QUEST',
             [('用一点，想马上把这个职业试起来', 'i'), ('先攒下来，这组靠上场慢慢练', 't')]),
        ]),
        _slot(3, '两件装备之间怎么挑', '比较职业适性、装备等级和留材的取舍。', [
            ('去地灵洞窟前比较手套', '去地灵洞窟前，有一双手套等级更高，旧的职业适性更合。你先穿哪双？', 'JOBOFF GEAR',
             [('先穿高等级的，接近任务推荐等级', 'g'), ('留旧的，想保住这套职业给的加成', 'b')]),
            ('任务结束后整理重复装备', '带了几件用不上的防具回铁匠铺。你会分解，还是把它们留在背包？', 'JOBOFF GEAR FIRST',
             [('分解，先把别的装备要用的材料攒起来', 'y'), ('留几件不同适性的，换职业时还有得挑', 'b')]),
            ('战斗设置比较双槽长袍', '战斗设置里，长袍会占两格，手里也有能分开配的帽子和衣服。你会选哪套？', 'GEAR JOBOFF',
             [('穿一件长袍，想保持这件装备的整套效果', 'g'), ('分开配，想从两件里挑不同适性', 'b')]),
        ]),
        _slot(4, '世界地图上怎么排这一晚', '观察顾剧情、练难度和看清新任务。', [
            ('通过神殿后的柯内利亚居民菜单', '混沌神殿之后回王宫见过大臣，你还会和其他人聊聊吗？', 'FIRST CAST RUN',
             [('先和居民说一圈，想知道城里怎么看这件事', 'r'), ('先继续杰克的主线，把故事往下看', 's')]),
            ('纯白灵峰重复进关调难度', '想重走纯白灵峰，你选剧情难度看场景，还是保留原先的难度？', 'PC CAST FIRST',
             [('换剧情难度，想慢慢看雪和洞里的雕像', 'a'), ('留原来的难度，想练熟这一段', 't')]),
            ('通关后的混沌或补原难度支线', '本体打完，地图上可以切混沌难度，也留着没做的支线。你要先去哪边？', 'PC QUEST STEAM',
             [('试一下混沌难度，看看熟关有多不一样', 't'), ('先按原难度把漏的支线补齐', 'c')]),
        ]),
        _slot(5, '到检查点后怎么继续', '区分记录进度、靠场景找路和设置辅助。', [
            ('混沌神殿开场的魔方', '第一次进混沌神殿，面前就有魔方。你会先碰一下，还是直接看看前面的走廊？', 'FIRST QUEST',
             [('碰一下，先把这个起点记住', 'y'), ('直接往前，先看看神殿是什么样', 'w')]),
            ('海底神殿的任务目的提示', '重走海底神殿时，设置里可以显示当前目的地。你会打开吗？', 'PATCH JOBOFF',
             [('打开，把注意力放到眼前该做的事', 'g'), ('留着关，想自己认神殿的走向', 'w')]),
            ('关卡里临时降低难度', '在任务途中又回到魔方，眼前很难过。你会在这里调低难度吗？', 'FIRST PC CAST',
             [('调低一点，想继续看后面发生什么', 's'), ('保持原样，再试几次熟悉这一段', 't')]),
        ]),
        _slot(6, '有没有必要为线索多走几步', '比较追任务、探索和收藏隐藏记忆。', [
            ('湿地瀑布边还有支路', '湿地主线走到瀑布边，旁边还露出一段可走的路。你进去看吗？', 'QUEST RUN',
             [('去看看瀑布边的路通哪儿', 'w'), ('直接走主路，这轮先推剧情', 'g')]),
            ('地灵洞窟经过紫色区域', '在地灵洞窟的紫色区域看见岔路，你会先把这段逛完，还是回主路？', 'QUEST JOBOFF',
             [('逛一圈，看看会不会碰到一段记忆', 'c'), ('回主路，别把现在的进度停在这里', 'g')]),
            ('在火山里捡到紫色记忆球', '在火山主线捡到记忆球，出来后开了一项隐藏支线。下一趟你想做什么？', 'QUEST RUN',
             [('点开新支线，想知道刚才那段从哪来', 's'), ('先去下一个主线地点，支线留给以后', 'g')]),
        ]),
        _slot(7, '同行的人和这趟怎么配', '观察角色亲近、试职业和为队伍留支援。', [
            ('妮翁加入后留谁在常用队', '妮翁刚入队，杰克可换下一位老搭档。你会现在调队伍，还是保留亚修和杰德？', 'CAST FIRST JOBOFF RUN',
             [('换妮翁进来，想早点体验这位新同伴', 'r'), ('留原来的阵容，先把这趟走熟', 't')]),
            ('风之水晶之后妮翁的新职业', '拿到风之水晶后，妮翁解锁了骑士。你会现在帮她换，还是让她继续当赤魔道士？', 'WIND CAST JOBS',
             [('换成骑士，看看她在新职业里怎么配合', 'b'), ('继续赤魔道士，留住队伍原来的法术搭配', 'y')]),
            ('和朋友重跑已过的海盗据点', '朋友加入准备重跑海盗据点，你想先商量各带什么职业，还是进去后再看？', 'MULTI PC JOBOFF',
             [('先说好谁带支援职业，再进图', 'o'), ('先进去，各用自己顺手的职业试一轮', 'i')]),
        ]),
        _slot(8, '预设里先留哪样', '比较记录布局、重配和保留原队伍。', [
            ('只给杰克应用另一个预设', '应用装备预设时能只改杰克。队友穿得已经顺手，你会把他们也一起换吗？', 'PATCH GEAR JOBOFF',
             [('只换杰克，队友继续用现有搭配', 'y'), ('让全队应用预设，想试整套阵容', 'b')]),
            ('准备两套同职业的装备搭法', '有一套配熟的赤魔道士预设，现在想换几件装备。你会复制一份，还是直接改原来的？', 'PATCH JOBS GEAR',
             [('复制后再试，要回原搭配还找得到', 'y'), ('直接改原来的，想专心用新搭配', 'i')]),
            ('新装保留旧外观', '给杰克换了更合用的装备，预设外观还能留旧造型。你会改回以前的样子吗？', 'PATCH DEVICE GEAR',
             [('会，想保留原来喜欢的造型', 'a'), ('直接看这一套上身的样子', 'i')]),
        ]),
        _slot(9, '角色在哪个时候开始有意思', '区分人物关系、故事疑问和造型表达。', [
            ('柯内利亚初见莎拉和城里水晶', '回想柯内利亚前段，你更记得莎拉和杰克说话时的样子，还是她提到的王国处境？', 'PC CAST RUN',
             [('记得两个人说话时的态度', 'r'), ('记得那些话让我明白城里的局势', 's')]),
            ('杰克手持设备的早期过场', '第一次见杰克拿着像手机的东西，你更留意它放进奇幻世界的样子，还是杰克为什么带着它？', 'DEVICE STEAM RUN',
             [('东西一出现，就觉得和周围装束很不一样', 'a'), ('想弄清他的东西从哪来，和故事有什么关系', 's')]),
            ('后期回到柯内利亚看到四位同伴', '故事后段回到柯内利亚，你更想重看的是杰德他们，还是杰克自己的选择？', 'CAST RUN STEAM',
             [('同行很久后，我先想到那几个队友', 'r'), ('更想弄清杰克那时为何那么做', 's')]),
        ]),
        _slot(10, '熟悉的系列地标留了什么', '区分景观、系列联想和本作探索。', [
            ('珊瑚洞穴和海盗船', '想起海盗据点，你最想再看彩色珊瑚洞，还是一路走到海盗船那边？', 'PC RUN',
             [('想再看看洞里珊瑚的颜色', 'a'), ('想重走一遍洞穴和船之间的路', 'w')]),
            ('纯白灵峰的洞和雪风', '想起纯白灵峰，你先想到外面那场雪，还是洞里那些像睡着的雕像？', 'PC RUN',
             [('先想起在风雪里到处找路', 'w'), ('先想起雕像和洞里安静的画面', 'a')]),
            ('海底神殿的机械', '海底神殿让你记住的是水里那种光，还是机器占满整个迷宫的样子？', 'JOBOFF RUN',
             [('想再看看水能量在神殿里的颜色', 'a'), ('想弄明白机器和整个神殿用途怎么连上', 'p')]),
        ]),
        _slot(11, '玩到熟练会想记住什么', '区分职业收集、角色变化及对游戏反馈的兴趣。', [
            ('第一次凑出兼具黑白魔法的贤者', '终于解锁贤者后，你更享受把两个职业树都点通，还是实际换着用两种魔法？', 'JOBS JOBOFF',
             [('喜欢达成目标，两个职业树终于都通了', 'g'), ('喜欢上场以后试不同的魔法安排', 'i')]),
            ('准备带索菲娅再走一关', '索菲娅拿到新职业后，你最想回味的是她入队时的剧情，还是重新给她配装的过程？', 'WIND CAST GEAR',
             [('更在意她成为同伴那一段', 'r'), ('想继续试试职业和装备怎样配得更顺', 'b')]),
            ('高难任务后看奖励和成效', '混沌难度第一次通掉一项已熟悉的任务，你更在意奖励到了，还是终于把老关走顺了？', 'PC QUEST PATCH',
             [('先想看看这次新给的东西', 'c'), ('更高兴自己把同一关磨得顺了', 't')]),
        ]),
        _slot(12, '再回世界地图想补什么', '分辨故事补读、实际重玩与同伴照顾。', [
            ('从紫球开的支线串联', '做完几项靠紫色记忆球打开的支线，你最喜欢找这些球，还是读它们打开的故事？', 'QUEST RUN',
             [('到没仔细逛的地方再找一点，最有意思', 'w'), ('想把那些记忆背后的前因后果理清', 's')]),
            ('风之水晶后的杰德和亚修', '风之水晶那段打完，你先想到杰德和亚修这一路，还是他们新开的武士和狂战士？', 'WIND CAST RUN',
             [('记得他们一路怎么和杰克说话', 'r'), ('记得又能配两套新职业', 'b')]),
            ('地图上的支线提示和任务清单', '回到任务列表，看到本体主线都过了。你更想把支线补齐，还是挑一关带朋友重走？', 'QUEST MULTI PC',
             [('按列表看看哪条支线还没有完成', 'c'), ('挑自己最喜欢的一关，让朋友也看看', 'o')]),
        ]),
    ],
)]
