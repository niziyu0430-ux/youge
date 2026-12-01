from question_authoring import SIGNALS, pack


PREFIX = 'H515170'
MANUAL = 'https://www.mogelpower.de/manuals/HOMM5_Englisch_Manual.pdf'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('STEAM', '育碧 Windows 五代原版', 'https://store.steampowered.com/app/15170/Heroes_of_Might__Magic_V/?l=schinese', 'developer', 'Nival 2006 年五代原版、六族、3D 地图与战役。', '排除另行分发的资料片。'),
    reference('BUILD', 'Steam Windows public 19081271', 'https://steamdb.info/app/15170/depots/', 'store_build_history', '15170 Steam Windows 正式分支 19081271。', '区分 15370。'),
    reference('PATCH', '育碧五代本体 1.6 公告镜像', 'https://www.celestialheavens.com/710', 'developer', '原版 1.6 正式更新和本体存档版本。', '不引用已停联机。'),
    reference('CN', '育碧原版中文产品和森林资料', 'https://games.sina.com.cn/o/n/2005-10-01/1234127761.shtml', 'developer', '魔法门系列之英雄无敌5、森林族和爱罗兰原宣中文。', 'Steam 支持语言另按商品页。'),
    reference('START', '育碧 Windows 原版手册 6–7 页', MANUAL + '#page=3', 'developer', '难度、旗色、阵营、开局英雄和奖励。', '只用本体单人。'),
    reference('MAP', '育碧 Windows 原版手册冒险界面', MANUAL + '#page=5', 'developer', '一回合一天、地上地下切换、法术书和地图。', '只采用冒险和 UI。'),
    reference('TREASURE', '育碧 Windows 原版手册资源与亚莎之泪', MANUAL + '#page=7', 'developer', '宝箱金币/经验、海上漂流物、亚莎之泪和宝藏地图。', '只问虚构游戏道具。'),
    reference('TOWN', '育碧 Windows 原版完整手册', 'https://manualzz.com/doc/54686550/games-pc-heroes-of-might-and-magic-v-owner-manual', 'developer', '市场、每日建设、魔法行会、迷你地图、两英雄界面、发展和魔法书。', '只采用本体已有规则。'),
    reference('PLOT', 'PC 五代六战役过场与实玩', 'https://www.youtube.com/watch?v=vT0sptTxh8o', 'firsthand_gameplay', '女王、地狱、亡灵、地牢、森林与学院全部原篇，场景和主角。', '不从战斗段落取题。'),
    reference('STORYCN', '2006 PC 原版中文六线实玩', 'https://www.gamersky.com/handbook/200612/47698.shtml', 'firsthand_gameplay', '伊莎贝尔、戈德里克、马卡尔、雷拉格、芬丹、泽希尔，阿尔·萨菲尔五级行会。', '只问城镇、选择及剧情。'),
    reference('QUEEN', 'PC 原版女王首关实况', 'https://www.youtube.com/watch?v=PsccFNbSchg', 'firsthand_gameplay', '白崖、伊莎贝尔开场及原篇最初的学习段。', '忽略操作攻略。'),
    reference('DUNMOOR', 'PC 原版女王第五关 Dunmoor', 'https://www.gamepressure.com/heroesofmightandmagic5/missions-iv-v-campaign-1-the-queen/ze49a', 'firsthand_gameplay', '邓穆尔、三个方尖碑、任务地图与伊莎贝尔和戈德里克。', '不使用关卡打法。'),
    reference('FINDAN', '2006 PC 原版森林篇第三关', 'https://www.celestialheavens.com/584', 'firsthand_gameplay', '芬丹、塔拉纳尔和迪拉尔跨章；森林剧情与建筑。', '只问剧情、地图和成长。'),
    reference('ZFINAL', 'PC 原版学院终章泽希尔的希望', 'https://www.youtube.com/watch?v=sjfAnF1Nbsc', 'firsthand_gameplay', '学院末章及其他三主角的旧人物面板。', '不采用战斗做法。'),
    reference('ZEPLOT', 'PC 原版学院篇结尾剧情记录', 'https://mightandmagic.fandom.com/wiki/Zehir%27s_Hope', 'firsthand_gameplay', '泽希尔终章、教堂、伊莎贝尔与戈德里克。', '使用资料片续篇之前的情节。'),
    reference('THIRTY', '原版 PC 经典三十关逐章核对', 'https://steamcommunity.com/sharedfiles/filedetails/?id=1866563706', 'firsthand_gameplay', '原篇六个阵营战役，具体地图与名字。', '只用五代原篇，不用战斗操作。'),
]


SLOTS = [
    ('开原篇先看什么', '用存档、章节选择和自定义开局的三个具体菜单。', [
        ('原篇第一次开伊莎贝尔的女王战役。你选更轻松的难度先看故事，还是保留常规难度边学边玩？', 'START PLOT QUEEN',
         [('选轻松点，想不费劲地记住她和戈德里克', 's'), ('留常规难度，想自己试着摸懂城镇和资源', 'i')]),
        ('在旧存档里女王和地狱篇都已完成。你重看白崖的开场，还是重开阿格雷尔视角的早期关卡？', 'START PLOT QUEEN THIRTY',
         [('回白崖，已经很久没看故事开头', 't'), ('回阿格雷尔，想把另一边怎么说再记一遍', 'p')]),
        ('原版单人自定义地图能设开局奖励。手上这一局，你先拿金币做一笔建设，还是选一件开局宝物？', 'START TOWN',
         [('拿金币，想先把头几天准备好', 'g'), ('选宝物，想看看这回碰到什么', 'i')]),
    ]),
    ('亚莎之泪先找哪一步', '用邓穆尔的真实支线、拼图和回城安置分开问。', [
        ('女王篇走到邓穆尔，戈德里克提到亚莎之泪。你先去找方尖碑，还是把手边未完成的城内建设做了？', 'DUNMOOR TREASURE STORYCN',
         [('先找方尖碑，想弄懂这条寻宝线', 'w'), ('先把城修好，材料正好够做原来的安排', 'g')]),
        ('亚莎之泪的拼图已经露出能认出的地形。你现在过去试着找，还是再补一块拼图确认位置？', 'TREASURE TOWN DUNMOOR',
         [('现在过去，想试试能不能凭地形认出来', 'i'), ('补一块，想更有把握再花一天去找', 'p')]),
        ('已经找到亚莎之泪，返程又看到未打开的箱子。你直回邓穆尔完成任务，还是顺路绕一趟捡箱子？', 'DUNMOOR TREASURE STORYCN',
         [('直回邓穆尔，想早点看城里的奇迹', 'f'), ('先去箱子那儿，来过这张图还想再看一点', 'w')]),
    ]),
    ('一天的路程先留给什么', '通过原版地面地下、漂流物、英雄会面三个动作决策。', [
        ('还剩一点当天行动力。你让主英雄先通过入口去地下看看，还是把还没走完的地面路段看完？', 'MAP TOWN',
         [('下去看看，想知道地底和地表有什么差别', 'w'), ('留地面，原来想去的那个地方就快到了', 't')]),
        ('英雄已经上船，前面有漂流物也有能靠岸的地块。今天先过去拿漂流物，还是抓紧上岸？', 'TREASURE MAP',
         [('去捡漂流物，想知道这次是不是有东西', 'i'), ('先靠岸，那边地图上还有一大片没打开', 'w')]),
        ('明天两个英雄能会面。你今天就让一个朝对方走准备交换宝物，还是先各自完成手头那段路？', 'TOWN MAP',
         [('先会面，有件物品已经想交给另一个人', 'o'), ('各走各的，今天还有两个地点没看完', 'r')]),
    ]),
    ('城镇今天这一次建造', '用本体每日建设、森林和学院的各自功能来选。', [
        ('今天城里只能再建一栋。你先升级议事厅增加每天金币，还是新建一级魔法行会让英雄学法术？', 'TOWN START MAP',
         [('升议事厅，想让后面几天买得起更多东西', 'g'), ('开行会，想先给英雄的法术书添点东西', 'i')]),
        ('芬丹的森林篇里已有一座城。你先用木材补招募建筑，还是留着等可以升行会？', 'TOWN FINDAN STORYCN',
         [('补招募楼，想把森林城等级先慢慢接上', 'b'), ('等行会，刚看到想让芬丹尝试的法术', 'y')]),
        ('泽希尔那关要求阿尔·萨菲尔的行会达到五级。你优先攒材料做完，还是先花一部分补其他银色城邦？', 'STORYCN TOWN THIRTY',
         [('先做满行会，想早点让这项目标亮起来', 'q'), ('先补别的城，收回来的城也想经营起来', 'g')]),
    ]),
    ('宝箱开完先做什么', '问金币经验、替换装备、城镇买宝三个互异场景。', [
        ('伊莎贝尔捡到能选金币或经验的宝箱。你拿现金给手头工地补缺口，还是让她先升一级？', 'TREASURE TOWN QUEEN',
         [('拿金币，现在能把等着的那栋楼修了', 'f'), ('拿经验，想早点看到她的新能力', 'i')]),
        ('游侠身上有两件同位置的宝物。你试刚捡到的属性，还是先留着自己已经用顺的一件？', 'TOWN FINDAN',
         [('换新的，想亲眼看面板改了哪几格', 'p'), ('留旧的，对它有什么效果已经比较熟', 't')]),
        ('学院的宝物商店摆着想买的东西，金币也能留去修别的城。你现在买，还是暂时存着？', 'TOWN STORYCN',
         [('现在买，这类道具我走了几个回合才遇上', 'i'), ('先存，下一栋建筑想按自己的计划来', 'y')]),
    ]),
    ('升级以后先看哪一栏', '从原篇技能选择、行会和等候其他英雄构成养成。', [
        ('泽希尔升级时能点熟悉的法系，也出现一门没学过的技能。你先深化，还是先试新技能？', 'TOWN PLOT ZFINAL',
         [('深化，现有那条已经快学到下一阶', 'q'), ('学新的，想看这个人还有什么成长方向', 'i')]),
        ('魔法行会新一层刚建完。你让跑在外面的英雄绕回来看法术，还是先让城里的英雄把能学的记下来？', 'TOWN MAP',
         [('让外面的回来，这本书一直给他留着位置', 't'), ('先让城里的人学，不想耽误外面原定的路', 'g')]),
        ('一关快结束，芬丹也接近本关等级上限。你先把剩下的成长机会用一点，还是现在结束给后续章节留时间？', 'FINDAN THIRTY PLOT',
         [('给芬丹再养一点，想带着这次成长接下一关', 'y'), ('先收章节，已经很想知道接下来轮到谁', 's')]),
    ]),
    ('几个角色谁先动', '以原篇需要接力的真实角色和界面做取舍。', [
        ('到学院终段，芬丹、戈德里克等人的头像一起进了列表。你先翻自己养得最久的，还是先看泽希尔的新任务？', 'ZFINAL PLOT TOWN',
         [('看熟悉的，想知道他上回选的东西还在不在', 'o'), ('看泽希尔，想先把最后几关的线索接上', 's')]),
        ('雷拉格篇地图里有莎蒂娅。你先看她的角色页，还是先让雷拉格去接着做这一段的目标？', 'STORYCN PLOT THIRTY',
         [('看莎蒂娅，想先认清跟着雷拉格的人', 'o'), ('先走目标，这一篇现在发生的事更想看', 'f')]),
        ('到了白崖之后的圣堂几关。你先去访问地图上的补给点，还是回伊莎贝尔界面看她刚学会的能力？', 'QUEEN STORYCN TOWN',
         [('去看补给点，还想知道城外的路怎么走', 'w'), ('先翻她的能力，刚选完想记住改变在哪', 'p')]),
    ]),
    ('新地图上先完成哪件事', '通过相邻的地图小目标、城镇交易和开局选项完成场景变化。', [
        ('自定义地图给你几个可选阵营。你挑圣堂的熟面孔，还是试学院法师从第一天开始经营？', 'STEAM START PLOT',
         [('挑圣堂，已经知道怎样把第一座城开起来', 't'), ('试学院，想看看不同城镇到底怎么过头几天', 'i')]),
        ('今天城里木材不足，新来的英雄又等着去找矿点。你从市场先换木材，还是预留金币靠地图补？', 'TOWN MAP TREASURE',
         [('先换木材，想把今天这次建造机会用上', 'f'), ('留金币，地图上这几个点也还没完整逛过', 'w')]),
        ('森林篇走到群岛那章，地图上不只一条路。你先去已看见的岛，还是多转一下镜头看看其他的陆块？', 'THIRTY PLOT MAP',
         [('先去看得见的岛，想亲自看看那块地方', 'f'), ('再看一圈，想知道几座岛之间怎么分布', 'p')]),
    ]),
    ('早期故事最先想起谁', '回顾伊莎贝尔、阿格雷尔与马卡尔三个本体节点。', [
        ('想起原篇刚开始，你先想到伊莎贝尔在白崖出现，还是戈德里克后来陪她处理邓穆尔的事？', 'PLOT QUEEN DUNMOOR',
         [('想到白崖，开头的她和后来很不一样', 's'), ('想到戈德里克，那段里他跟她说的话更留得住', 'o')]),
        ('从女王换到阿格雷尔视角后，更让你印象深的是地狱城第一次打开的画面，还是终于知道他自己的打算？', 'PLOT THIRTY STORYCN',
         [('记得看城，和前一篇的画面差太多', 'w'), ('记得他的打算，故事突然不只女王那一面', 'p')]),
        ('亡灵篇里马卡尔在伊莎贝尔身边时，你更记得他的说辞，还是戈德里克对这件事的态度？', 'STORYCN PLOT',
         [('记得马卡尔，想再看他到底说了什么', 's'), ('记得戈德里克，他对几个人的反应最有印象', 'o')]),
    ]),
    ('靠近结尾的地图或人物', '回顾地牢、森林和学院的后段角色与节点。', [
        ('想起地牢篇的雷拉格，你更想再看他和莎蒂娅一起出现，还是看看地图上一开始属于他的城？', 'PLOT STORYCN THIRTY',
         [('看两人，后来知道真相再看前面会不同', 's'), ('看那座城，想起地牢篇刚开时的样子', 'b')]),
        ('芬丹的森林篇里，你更记得一段穿过群岛的地图，还是王城那里对旧精灵往事的讲述？', 'PLOT FINDAN STORYCN',
         [('记得群岛，路上几个方向都是自己找的', 'w'), ('记得往事，场景背后的故事比地图更清楚', 's')]),
        ('原篇终章，泽希尔让几个旧主角走到了一起。你想再看他们出现在同一张地图，还是看最后回到教堂？', 'ZFINAL ZEPLOT PLOT',
         [('看主角聚齐，各篇的熟面孔终于在一起', 'o'), ('看教堂，回到开头那种感觉印象很深', 's')]),
    ]),
    ('地图记住的是哪一种发现', '回看原版城景、拼图和日程的具体反馈。', [
        ('第一次从地面切到地底界面，你更记得颜色突然变了，还是原来同一张地图会在下面继续？', 'MAP TOWN',
         [('记得颜色，那下很快就认出自己换了地方', 'w'), ('记得地下还有路，当时一下多了很多地方能去', 'i')]),
        ('女王篇找到亚莎之泪时，你更记得拼图上那块终于对上的图，还是把它带回邓穆尔后的回报？', 'TREASURE DUNMOOR STORYCN',
         [('记得对上拼图，几块地形靠自己认出来了', 'p'), ('记得回城，那处新建筑值得再看一次', 'b')]),
        ('换到学院城镇以后，你更想重看银色城邦的建筑，还是回森林城看环绕树木的 3D 景？', 'STEAM PLOT FINDAN',
         [('看学院，记得几栋楼点进去各有东西', 'g'), ('看森林，城景跟外面地图的颜色很像', 'w')]),
    ]),
    ('关档之后最想留哪一项', '用章节记录、英雄养成和自定义开局收藏收尾。', [
        ('原篇六篇都解锁后，你更想留着现在的章节列表，还是选一章重开看漏过的支路？', 'START THIRTY PLOT',
         [('留章节列表，六条线一个个亮起来记得很清楚', 'c'), ('重开一章，有几块没走到的地方还记得', 'w')]),
        ('回看原篇旧档，你最常翻泽希尔或芬丹的技能页，还是翻一座自己已经盖完主要建筑的城？', 'ZFINAL TOWN FINDAN',
         [('看技能页，几次升级怎么选的还认得出来', 'p'), ('看城镇，喜欢从没有东西到现在建满的样子', 'b')]),
        ('玩过几张本体单人地图后，你更记得那次用金币奖励顺利开张，还是用陌生阵营开始的第一天？', 'START TOWN STEAM',
         [('记得金币，那笔钱把当时差的事接上了', 'q'), ('记得陌生阵营，第一天看到的东西很新鲜', 'i')]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (key, (prompt, source_keys, choices)) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows, strict=True)):
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': key,
            'text': prompt,
            'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{source_key}' for source_key in source_keys.split()],
            'modes': [],
            'options': [{'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                        for letter, (label, signal) in zip('ABCD', ordered)],
            'design_purpose': purpose,
            'interpretation_boundary': '按 Steam Windows《英雄无敌5》2006 年原版单人体验作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.heroes-of-might-and-magic-v', '英雄无敌5', ['steam-15170'],
    'Steam Windows 原版（public 19081271，1.6 规则）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('Steam App 15170，五代 2006 原作，中文官方宣传为《魔法门系列之英雄无敌5》。',
           '采用本体六战役、六城、资源和地图、原版养成。',
           '排除东方部落、命运之锤、起源、整合模组及系列其他作品。'),
)]
