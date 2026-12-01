from question_authoring import SIGNALS, pack


PREFIX = 'CS1578650'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('SITE', '《深空梦里人》Steam 简体中文商品页', 'https://store.steampowered.com/app/1578650/?l=schinese', 'developer', '官方简中名称、厄灵之眼、行动骰和三个并入现行版的附加章节。', '题目取初代本篇剧情。'),
    reference('BUILD', 'Steam Windows Depot 1578651 的构建 24315934', 'https://steamdb.info/depot/1578651/', 'store_build_history', '2026-07-21 Windows 正式文件，平台分支随后另更新 macOS。', '用作 Windows 版的交付边界。'),
    reference('PUBLISH', 'Fellow Traveller 初代介绍与 1.4.14 官方资讯', 'https://www.fellowtraveller.games/citizen-sleeper', 'developer', '行动骰、时钟、驱动力、厄灵之眼人物及叙事。', '本题包聚焦发行本篇。'),
    reference('INTERVIEW', '机核与开发者 Gareth Damian Martin 访谈', 'https://www.gcores.com/articles/177213', 'developer', '空间站生活、分支关系、日常与骰子的叙事节奏。', '只作为叙事及玩法设计证据。'),
    reference('CN', '简中 PC 本体实玩与成就分支', 'https://steamcommunity.com/sharedfiles/filedetails/?id=3234238839', 'firsthand_gameplay', '官方汉化后的地点、人名、列姆和米娜、德拉戈斯、冬日之光号、园丁。', '不用文件修改与外部恢复方法。'),
    reference('NAMES', '官方汉化后的 PC 玩家通关实录', 'https://www.bilibili.com/read/cv33824393/', 'firsthand_gameplay', '星平线号、货币冰棍、萨宾和各人工作路线。', '只用本篇、只引用界面名称和玩家可选事件。'),
    reference('DICE', 'Steam PC 本体双语实玩机制', 'https://steamcommunity.com/sharedfiles/filedetails/?id=2868365938', 'firsthand_gameplay', '三种起点职业、骰子概率、身体状况与能量、食物、升级和行动时钟。', '不写任何网络操作细节。'),
    reference('LEM', 'Neoseeker 初代 PC 实玩：列姆与米娜', 'https://www.neoseeker.com/citizen-sleeper/Lem_%26_Mina', 'firsthand_gameplay', '造船厂搬料与帮工、照顾米娜、登船和留下取舍。', '根据当档可选结局作答。'),
    reference('RICO', 'Neoseeker 初代 PC 实玩：理子和菌丝公社', 'https://www.neoseeker.com/citizen-sleeper/Riko_the_Botanist', 'firsthand_gameplay', '菇林两种行动、栽培、理子与园丁的种子。', '只采用屏幕内虚构材料。'),
    reference('SAB', 'Neoseeker 初代 PC 实玩：萨宾诊室', 'https://www.neoseeker.com/citizen-sleeper/Sabine_the_Slum_Doctor', 'firsthand_gameplay', '稳定剂、萨宾诊室与角色故事。', '只涉及虚构物品。'),
    reference('TALA', 'Neoseeker 初代 PC 实玩：塔拉与酿造', 'https://www.neoseeker.com/citizen-sleeper/Tala_the_Distiller', 'firsthand_gameplay', '观景酒吧工作、塔拉、酿造和菇林来源。', '不写实际酿造步骤。'),
    reference('PATCH', 'Windows 原版 1.0.15 官方更新存档', 'https://steamdb.info/patchnotes/8764408/', 'developer', '结算行动、剧情连贯性、蘑菇栽培描述和后续菜单。', '用作仍有的本篇机制证据，省略早期数值。'),
    reference('CLOCK', 'Journal of Cinema and Media Studies 游戏实玩分析', 'https://quod.lib.umich.edu/j/jcms/images/64.3_InFocus.pdf#page=21', 'firsthand_gameplay', '厄灵之眼、分段计时、骰子投入和行动时间。', '只使用电子游戏玩法，不采用桌游衍生版。'),
]


SLOTS = [
    ('新循环剩哪些骰子', '看玩家将有限点数给大概率行动、生活需要还是不确定的新经历。', [
        ('新循环只剩一颗高点数骰。船厂缺帮手，德拉戈斯那边也能工作，你投去哪？', 'SITE DICE LEM CN',
         [('放船厂，想先见到造船后面那段故事', 'q'), ('给德拉戈斯的活，先把已经开始的事做稳', 'g')]),
        ('只剩一颗低点数骰，想做的事标着有风险，另一项比较稳。你怎么花？', 'DICE CLOCK PATCH',
         [('给稳妥的活，拿到多少就算多少', 'y'), ('给想做的事，想看看不顺利会发生什么', 'i')]),
        ('桌上有一大一小两颗骰。有风险的工作能挣钱，另一个人也等你帮忙。你把大的留给谁？', 'DICE CLOCK PUBLISH',
         [('留给工作，这回需要先把开销补上', 'y'), ('留给来找我的人，想让他这条线继续下去', 'o')]),
    ]),
    ('能量与身体状况', '看玩家如何顾及当轮余量与下一轮骰数。', [
        ('能量和身体状况都低，手头冰棍只够一边。你先买吃的，还是先给稳定剂留钱？', 'DICE SAB CN',
         [('先吃点东西，今天想把还剩的几件事走完', 'q'), ('留给稳定剂，想让下一循环多几颗骰子', 'y')]),
        ('手里有稳定剂，身体状况已经掉了一截。你现在用，还是等下一次休息前再用？', 'SAB DICE',
         [('现在用，想让接下来几次行动的状态先稳住', 'g'), ('先收着，想看看没耗完的这一轮还能做到哪', 'y')]),
        ('能量快空时，附近能买顿饭，也有能带来能量的工作。你先去哪？', 'DICE LEM CN',
         [('买饭，先把撑完本轮需要的能量补回来', 'h'), ('试那份活，想看看能否顺便把造船厂进度往前推', 'i')]),
    ]),
    ('一份人情还是一次工作', '看玩家愿意用骰数兑现帮忙、填生活费用还是继续眼下任务。', [
        ('列姆请你照顾米娜，船厂另有能拿冰棍的活。今天只够做一件，你先去哪？', 'LEM CN CLOCK',
         [('去看米娜，想让列姆能把他手里的事办下去', 'o'), ('先去帮工，想把这个循环的开销挣到手', 'y')]),
        ('造船厂两项工作都能推同一只钟。你要帮造船工，还是去搬材料？', 'LEM CLOCK',
         [('帮造船工，想试试能不能多拿些冰棍回去', 'q'), ('搬材料，这会儿更想补能量再接别的活', 'y')]),
        ('德拉戈斯的债已经还完。冬日之光号还能去看，你现在查，还是先等约好的报酬？', 'CN DICE PUBLISH',
         [('去查船，想知道里面以前发生过什么', 'w'), ('等报酬，想先把这笔钱留给下一轮生活', 'y')]),
    ]),
    ('时钟催哪桩事', '看玩家区分随时间推进和投入骰子推进的事。', [
        ('星平线号出发的时钟开始走，米娜那边还需要你。最后一颗骰先给谁？', 'LEM CN CLOCK NAMES',
         [('先顾出发这条线，怕一过这几个循环就赶不上', 'q'), ('给米娜，今天更想守住眼前答应过的事', 'o')]),
        ('安锡塔的龙涎香号和塔拉的酒吧都有进度。最后一颗好骰子你放哪？', 'CN TALA PUBLISH',
         [('给龙涎香号，想先看这艘船之后去哪', 'w'), ('给酒吧，想让塔拉在站上有个能做起来的地方', 'g')]),
        ('理子的培养在等时间，菇林还有样品可找。你花掉这颗骰，还是结束循环等培养？', 'RICO DICE CLOCK',
         [('去找样品，等的时候顺手补上还缺的一份', 'c'), ('结束循环，先看这一批培养长成什么', 'f')]),
    ]),
    ('绿道与菇林', '看玩家把探索收获优先留给人、观察培养或计划现场用途。', [
        ('菇林两项活都能做。你先拿菌盖，还是先找理子要的样品？', 'RICO CN DICE',
         [('先拿菌盖，想让手里的储备更宽裕一点', 'y'), ('先找样品，想把理子正在做的事往下接', 'q')]),
        ('塔拉的酒吧和理子的培养都用得到蘑菇。这次采到的材料你准备先给哪边？', 'RICO TALA CN',
         [('给塔拉，想看酒吧做好后会有什么人来', 'o'), ('给理子，想把这一批蘑菇的变化看完整', 'g')]),
        ('理子的种植床开了，菇林还有能收的东西。你下一颗骰用在哪？', 'RICO CN PATCH',
         [('先去种植床，想看新的那株什么时候长成', 'g'), ('先去菇林，想补几种还没有收过的样品', 'c')]),
    ]),
    ('出发还是留下', '看玩家处理有明确后果的本篇去留和告别。', [
        ('已经能告诉列姆船票的事，你是把票交给他，还是把票撕掉留在站上？', 'LEM CN',
         [('把票给他，想让这份去留由他和米娜自己决定', 'o'), ('撕票，我想为他们已经有的生活留在这里', 'r')]),
        ('布利斯和安锡塔那条线走到龙涎香号。能上船，也能留下，你选哪边？', 'CN PUBLISH',
         [('上船，想和他们看看外面又会遇到什么', 'w'), ('留下，厄灵之眼还有我想接着做的事', 'h')]),
        ('理子那条线已经走到能与园丁谈去留。你想跟它走，还是在这里继续生活？', 'CN RICO',
         [('跟园丁走，想看看另一种生活会长成什么样', 'i'), ('留在站上，想把现在认识的人再见一遍', 'o')]),
    ]),
    ('先开哪类能力', '看玩家在职业、技能栏与未来行动之间安排有限升级点。', [
        ('开局选职业，你想先用机械师、作业员，还是去试开采员？', 'DICE SITE PUBLISH',
         [('机械师，想从跟空间站设施打交道开始', 'y'), ('作业员，想从另一种行动加成摸清这张图', 'p'), ('开采员，想试第一轮能不能靠自己的活站稳', 'g')]),
        ('能力页只够先升一处。你要补经常做的那类活，还是补你还没见过结果的那类？', 'DICE PUBLISH',
         [('升常做的，想让固定的生活安排少翻车', 'y'), ('升少做的，想让以前没走过的选项多一些', 'w')]),
        ('你已经选了机械师，一次升级还能往原技能加，也能补自己弱的类型。你选哪边？', 'DICE PATCH',
         [('继续加熟的，看看同类行动以后能做到哪', 'g'), ('补弱项，这次想让手里骰子到更多地方都有用', 'b')]),
    ]),
    ('我在厄灵之眼去哪', '看玩家在新地点、熟人和借宿处之间安排一轮。', [
        ('圆厅和萨宾的诊室都可以去。你手上刚好有空，先绕去哪一处？', 'CN SAB SITE',
         [('去圆厅，想看看这一区的人平常都在忙什么', 'w'), ('去诊室，想先把答应萨宾的事接下去', 'q')]),
        ('刚到菌丝公社，塔拉的酒吧也有事。你先逛哪边？', 'RICO TALA CN',
         [('先看公社，想认识这里的人怎么住在一起', 's'), ('先去塔拉那边，想把上回聊到的事做出来', 'q')]),
        ('还住在集装箱，也找到了无主单元。这颗骰用来安顿住处，还是去办人物任务？', 'CN DICE PUBLISH',
         [('先布置住处，想给每日循环留个地方安顿下来', 'h'), ('先办任务，今天更想看那个人下一段怎么说', 's')]),
    ]),
    ('开头是谁伸手拉了一把', '回顾玩家记住对话、物资和角色相处的方式。', [
        ('想起德拉戈斯，最先浮出来的是那个集装箱，还是后来在冬日之光号里发现的东西？', 'CN DICE INTERVIEW',
         [('是集装箱，第一次有能过夜的地方很难忘', 'h'), ('是船里的发现，那时才明白这里还有多少过去', 'w')]),
        ('想起萨宾的诊室，你记得帮你恢复的稳定剂，还是你俩后来谈的那些事？', 'SAB CN INTERVIEW',
         [('记得稳定剂，后来才发现一轮能多拿几颗骰有多重要', 'f'), ('记得谈话，本来只是来找药却听到一段人的故事', 's')]),
        ('回想和列姆说话，最让你记住的是他的造船工作，还是他跟米娜相处的样子？', 'LEM CN PUBLISH',
         [('是船厂，才发现有人一直在等这艘船', 's'), ('是他俩相处的样子，之后就忍不住每次想去看他们', 'o')]),
    ]),
    ('想起一只停住的时钟', '回顾计时、选择的结果和玩家愿意投入的原因。', [
        ('看见最后一格填满的时候，你更记得列姆说了什么，还是自己怎样赶在时钟之前走到那里？', 'LEM CLOCK CN',
         [('记得那句对话，前面几次帮忙终于有了回声', 's'), ('记得赶时间，几次只能挑一件事做印象很深', 't')]),
        ('手里只剩小骰子的一轮，你更记得试了结果怎样，还是最后留出的那次机会给了谁？', 'DICE CLOCK PATCH',
         [('记得结果，第一次看到低点数也能把事情往前推', 'f'), ('记得给了谁，现在想起还是想完成那一段', 'o')]),
        ('最想重看的一轮，是快结束时攒到够用的冰棍，还是没做完工作但见到了要找的人？', 'DICE INTERVIEW PUBLISH',
         [('看冰棍，想知道什么时候开始不用每轮都慌', 'y'), ('看见人的时候，正好把那一轮的事变了个方向', 's')]),
    ]),
    ('环站哪个地方还想去', '回顾环境、社区和被探索发现吸引的差异。', [
        ('还想找个地方坐一会儿的话，你想在塔拉的酒吧，还是去理子的种植床旁？', 'TALA RICO CN',
         [('去酒吧，喜欢看人从不同地方聚到这里', 'o'), ('去种植床，喜欢那里一点点长起来的变化', 'h')]),
        ('回看厄灵之眼的地图，你更记得怎么摸到绿道，还是在那里遇到的几个地方？', 'SITE CN RICO',
         [('记得过去的路，第一次才发现地图还连着另一段', 'w'), ('记得那些地方，它们给空间站添了生活的气息', 'a')]),
        ('这趟玩完，你更想再读菇林和理子的那条线，还是回开局再用另一套骰子加成？', 'CN RICO DICE',
         [('重读理子那段，想看自己漏过了哪句', 's'), ('换开局能力，想试同样的事还能怎样安排', 'i')]),
    ]),
    ('回头怎样想那个结局', '回顾玩家觉得出发、照顾他人或在站上生活最能延续故事。', [
        ('看见列姆和米娜有机会登船，你最记得站在他们旁边，还是最后自己决定去哪的那刻？', 'LEM CN PUBLISH',
         [('记得站一起，后来怎么走都想先把他们送到', 'o'), ('记得自己选去哪，才知道我把哪个地方当家', 'r')]),
        ('龙涎香号那段过去以后，你还想看船离站的画面，还是再听布利斯聊她这一路的事？', 'CN PUBLISH INTERVIEW',
         [('看船离站，想起在环站边看出去的那一幕', 'a'), ('回去找布利斯，前面听见的事还想再对一遍', 's')]),
        ('重开游戏，你更想走当时没选的园丁结局，还是留下来慢慢看完没来得及做的事？', 'CN RICO BUILD',
         [('走另一结局，想看看不同决定会把我带到哪', 'w'), ('留下慢慢做，记得站上还有几件事想收好', 'c')]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (key, (prompt, references, choices)) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows, strict=True)):
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': key, 'text': prompt, 'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{source_key}' for source_key in references.split()],
            'modes': [],
            'options': [{'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                        for letter, (label, signal) in zip('ABCD', ordered)],
            'design_purpose': purpose,
            'interpretation_boundary': '按 Steam Windows 初代本篇、存档中已开放的行动、人物和剧情分支作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.citizen-sleeper', '深空梦里人', ['steam-1578650'],
    'Windows Steam 初代 1.4.14（Windows depot build 24315934）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('Steam App 1578650，Windows 2022-05-05 发行。1.4.14 Windows 构建 24315934（2026-07-21）。',
           '题目聚焦初代的厄灵之眼本篇，三个附加章节同样随现行游戏提供。',
           '仅使用游戏内行动骰、人物、物资和时钟。'),
)]
