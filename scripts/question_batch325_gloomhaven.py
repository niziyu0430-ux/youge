from question_authoring import SIGNALS, pack


PREFIX = 'GH780290'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('STEAM', 'Twin Sails 正式 Windows 数字版', 'https://store.steampowered.com/app/780290/Gloomhaven/?l=schinese', 'developer', '2021 PC 正式发售、本体战役、公会、手牌及语言范围。', '不要求 DLC 或民间汉化。'),
    reference('BUILD', 'Windows public 20286313', 'https://steamdb.info/app/780290/depots/', 'store_build_history', '2025-10-10 更新的公开构建。', '排除 beta 和旧跨平台测试。'),
    reference('CN', 'PC 国区正版零售中文名', 'https://shop.3dmgame.com/game/1840.html', 'firsthand_gameplay', 'PC 数字版 Gloomhaven 通用中文名为幽港迷城。', '用来识别同一商品；不用它推断界面语言。'),
    reference('GUILD', '发行商数字公会帮助', 'https://asmodee.helpshift.com/hc/en/75-gloomhaven/faq/956-what-is-the-guildmaster-mode-exclusive-to-gloomhaven-digital/', 'developer', '公会独立存档、旅行/角色故事/遗物任务和自由名单。', '只作单人可玩的数字内容。'),
    reference('TRAIN', 'Flaming Fowl 公会顾问与教学公告', 'https://store.steampowered.com/news/posts/?appids=780290&enddate=1604596365&feed=steam_community_announcements', 'developer', '训练师、商人、附魔师、公会角色与故事。', '只用正式版仍存在的入口。'),
    reference('JOURNEY', 'Flaming Fowl 公会任务类型说明', 'https://store.steampowered.com/news/posts/?appids=780290&enddate=1597134913&feed=steam_community_announcements', 'developer', '旅行开地点、角色故事、遗物和有金币等回报的工作任务。', '只用地图、任务入口和回报。'),
    reference('OPTIONS', 'Twin Sails 正式可选规则与地图预览', 'https://store.steampowered.com/news/posts/?appids=780290&enddate=1647624395&feed=steam_community_announcements', 'developer', '共享金币、永久附魔选项、个人任务 UI 和未开宝箱图标。', '按题目标注模式，排除资料片任务。'),
    reference('REST', 'Flaming Fowl 手短休、长休和旧任务更新', 'https://store.steampowered.com/news/posts/?appids=780290&enddate=1619734489&feed=steam_community_announcements', 'developer', '数字版短休和长休、织法者魔法牌及公会任务可重打。', '不引用漏洞机制。'),
    reference('MAPUI', 'Gloomhaven PC 双模式界面亲玩', 'https://www.youtube.com/watch?v=VI5EC7bXf4s', 'firsthand_gameplay', '手牌、先攻、专长、角色装备、附魔、战役城市事件与公会成就。', '不复刻原有卡片或牌面。'),
    reference('CAM', 'Asmodee 公开数字战役前两章实录', 'https://www.youtube.com/watch?v=EmAS2xGfWr4', 'firsthand_gameplay', 'Black Barrow、Barrow Lair、城市遇事、商人、开始前看场景概况。', '只用数字版可见的地点和事件界面。'),
    reference('BRANCH', '原生 PC 战役地图解锁实玩索引', 'https://steamcommunity.com/sharedfiles/filedetails/?id=2644507562', 'firsthand_gameplay', 'Black Barrow、Inox Encampment、Crypt of the Damned 及个人任务与地图。', '题面只用已核对的本体章节。'),
    reference('RETIRE', 'PC 战役角色退休实玩讨论', 'https://steamcommunity.com/app/780290/discussions/0/592889031515254005/', 'firsthand_gameplay', '数字战役个人目标与退休的实际流程，公会没有退休流程。', '题目不提供延迟已经触发的强制退休选项。'),
    reference('PROS', '数字版繁荣度和个人任务实玩', 'https://www.reddit.com/r/GloomhavenDigital/comments/1tk4soq/starting_a_new_class_and_losing_everything/', 'firsthand_gameplay', '单人战役新角色开放、起始进度、城市繁荣。', '不采用玩家争议精确阈值。'),
    reference('TALLY', 'Twin Sails 数字公会完整版本日志', 'https://steamcommunity.com/app/780290/discussions/0/1643169167151064379/', 'developer', '公会任务奖励、正式训练目标、天赋和佣兵角色管理。', '仅已发布的 PC 本体菜单。'),
]


SLOTS = [
    ('从故事还是公会开场', '用不同模式可玩的具体入口比较故事、探索或学习。', [
        ('你先接杰克赛拉（Jekserah）的委托去黑色墓穴，还是去公会开新路线？', 'STEAM GUILD CAM BUILD CN',
         [('跟战役委托，想知道雇主到底在找什么', 's'), ('先开公会路线，想决定下一站自己去哪', 'w')]),
        ('公会地图上能接旅行任务，训练师那儿也列着训练目标。你先看哪一页？', 'GUILD TRAIN JOURNEY',
         [('先看训练目标，想知道下一趟还能练些什么', 't'), ('先看旅行，想去地图上还没亮的地方', 'w')]),
        ('做完一关，地图还有没完成的目标，几位佣兵也有新的配置可看。你先接任务还是先配角色？', 'STEAM MAPUI',
         [('接下一关，我想把当前这份任务继续做完', 'q'), ('先看角色，想看看新卡能不能接上原来的牌', 'b')]),
    ]),
    ('地图上下一站先选什么', '并列实际战役分支、公会旅行和数字地图箱子预览。', [
        ('墓穴第二关后，地图上有伊诺克斯营地和诅咒地穴。你先接回城后的事，还是先追地图上那条地穴线索？', 'CAM BRANCH',
         [('去伊诺克斯营地，想先继续城里交代的事', 'q'), ('去地穴，想弄明白地底的线索指向什么', 'p')]),
        ('公会新开的那处有旅行任务，旧地图也有一条佣兵故事。你想先去新地方，还是先看完老队员的故事？', 'GUILD JOURNEY',
         [('先旅行，想看看地图还能延伸到哪里', 'w'), ('先玩角色故事，我想知道这个人后来怎样', 's')]),
        ('地图预览标着旧关还有没开的箱子，边上也有没打过的新关。你先去哪处？', 'OPTIONS REST MAPUI',
         [('回旧关补箱子，有个格子空着一直惦记', 'c'), ('先去新关，想看看地图还有什么', 'w')]),
    ]),
    ('在城里先做哪件小事', '用数字版城市事件、顾问和交易界面比较人情、反馈及资源。', [
        ('回到幽港城，城市事件能点开，商人也有新货。你先去看街上发生了什么，还是先查货架？', 'CAM MAPUI',
         [('看城市事件，想知道这次遇到谁来求助', 'o'), ('先查货架，金币留了几关就想看看新东西', 'c')]),
        ('公会刚打通一段旅程，商人可能有新货，训练师也在。你先去看商人，还是看有哪些目标可练？', 'TRAIN JOURNEY TALLY',
         [('先找商人，想知道走完这一站多了什么', 'c'), ('先去训练师，想给下次出发定一件事', 'q')]),
        ('商店有一件道具刚好付得起。你直接用了这笔金币，还是先看看能不能卖掉一件不用的旧物？', 'MAPUI CAM TRAIN',
         [('直接买，想把已经看中的道具带去试', 'i'), ('先翻旧物，想让这次的钱和背包都宽松些', 'y')]),
    ]),
    ('出发前这次手牌怎么备', '把选择限制为手牌编组、短长休和虚构的牌面能力。', [
        ('战役进黑色墓穴前，角色能重新选起始手牌。你沿用教学里认识的那套，还是带一张还没用过的牌？', 'STEAM CAM MAPUI',
         [('带熟悉的，我想先把这套牌的节奏玩熟', 't'), ('换一张新的，想看看这次会碰出什么搭配', 'i')]),
        ('公会连做几关，同伴的配置已经能拿来轮换。你让熟悉的织法者接着出门，还是换一位角色练手？', 'GUILD TALLY REST',
         [('还用织法者，我想看看这套能不能玩熟', 't'), ('换角色，今天想试另一副手牌', 'i')]),
        ('弃牌堆攒了不少。长休能自选要丢的牌，短休不用空一轮。你这次怎么选？', 'REST STEAM MAPUI',
         [('长休，我想把那张要用的牌留住', 'y'), ('短休，我想马上接着玩下一轮', 'q')]),
    ]),
    ('佣兵接下来怎样培养', '三条真实入口分别是战役新角色、公会名册和角色等级选卡。', [
        ('战役老队员完成个人目标退休了。你让新开放的职业补位，还是新建一个熟悉职业的角色？', 'RETIRE OPTIONS PROS',
         [('用新职业，我想试这个角色的全新手牌', 'i'), ('用熟职业，我想把原来的成长心得接上', 'g')]),
        ('公会名册里有刚开的角色和已经带过几次的角色。你把哪个放进下一次队伍？', 'GUILD TRAIN TALLY',
         [('带新角色出去，想看看他有怎样的故事', 's'), ('留旧队员，我想让手头的人继续长起来', 'g')]),
        ('佣兵升级后可选一张新能力牌。一张接得上原来的牌，另一张的效果你没试过。你挑哪张？', 'STEAM MAPUI TALLY',
         [('选能接上的，想让这副牌配合得更好', 'b'), ('选没试过的，想玩玩不一样的效果', 'i')]),
    ]),
    ('下一笔金币花在哪', '情境用数字版的规则开关、附魔师和实在的手牌预算。', [
        ('战役新档能开永久附魔。你想让同职业的新角色继承附魔，还是让附魔只跟原先那个佣兵？', 'OPTIONS RETIRE',
         [('让同职业继承，想让前一个角色的投入留得久些', 'g'), ('只给原佣兵，我想让每个人都自己发展', 'r')]),
        ('公会附魔师已经开放，一张常用卡能加效果。你现在付钱强化，还是攒给商店里看中的道具？', 'TRAIN JOURNEY MAPUI',
         [('先加卡，想让它和原先那套牌更配', 'b'), ('先等道具，有件东西我一直留钱在等', 'q')]),
        ('新档能选金币平分或各拿各的。你让全队平分，还是保留个人的捡金币记录？', 'OPTIONS',
         [('选平分，金币怎么花可以一起想', 'o'), ('各拿各的，想留住每个角色自己攒的进度', 'r')]),
    ]),
    ('本轮画面先看哪一栏', '用个人任务、训练目标和任务牌作为不同信息取舍。', [
        ('战役个人任务页还差一小项。你先把下一趟按个人任务安排，还是接着看地图主线？', 'OPTIONS RETIRE BRANCH',
         [('先做个人任务，想让这位角色的事有个收尾', 'r'), ('接主线，想趁还记得上下文继续看故事', 's')]),
        ('公会训练目标亮起来，地图还有一件遗物任务。你先做训练师那页，还是先去找遗物？', 'GUILD TRAIN JOURNEY TALLY',
         [('先训练，想把这项要求一口气做完', 'q'), ('先找遗物，地图上的稀罕东西想亲自拿到', 'c')]),
        ('角色页可看专长，也能翻它的修正牌堆。你先读能选的新专长，还是数一遍现在有哪些修正牌？', 'MAPUI TALLY',
         [('先读新专长，想知道能给角色添什么', 'g'), ('先数修正牌，想弄清抽卡时哪些会出现', 'p')]),
    ]),
    ('这一趟怎么接着玩', '用本体章节、任务回放与游戏难度等真实选项。', [
        ('走完黑色墓穴后，可以接墓穴第二关。你先读新关简报，还是回城找商人？', 'CAM BRANCH',
         [('读简报，想沿现有线索接着往下走', 's'), ('先回城，刚拿到的金币想看看能换什么', 'c')]),
        ('公会旧任务能重打，现在地图又亮了一条新路线。你先重打一关，还是往新地方走？', 'GUILD REST JOURNEY',
         [('重打旧关，想把原来没玩顺的地方练一下', 't'), ('走新路线，想看看接下来会遇到谁', 'w')]),
        ('场景预览显示了这关的推荐等级，队伍配置还能改。你直接进一回，还是回去先调手牌？', 'MAPUI CAM STEAM',
         [('直接进，先看看目前这套打起来怎么样', 'f'), ('先调牌，想让这次的几个人配起来', 'b')]),
    ]),
    ('哪段冒险最能想起来', '让战役序幕与公会地图各自有真实的经历回顾。', [
        ('想到战役开头，你更记得杰克赛拉那份委托，还是第一次在图上看见黑色墓穴？', 'CAM BRANCH',
         [('记得委托，当时就想知道她为什么来找人', 's'), ('记得地点，第一次点亮地图印象就很深', 'w')]),
        ('公会第一次打通几处地点后，你最记得新图一路亮起来，还是某位佣兵那段独立故事？', 'GUILD JOURNEY',
         [('记得开地图，每打开一段就想再多看一点', 'w'), ('记得那个人的故事，其他事忘了那段还在', 's')]),
        ('玩过一阵再翻地图，你更记得追着一条任务走的过程，还是临时看到一处宝箱后来真拿到了？', 'OPTIONS STEAM MAPUI',
         [('记得那条任务，我想看它最后指到哪', 's'), ('记得那个宝箱，发现还有东西没拿时很在意', 'c')]),
    ]),
    ('回城后哪一页记得最清楚', '回顾正式地图角色事件、顾问和道具页。', [
        ('战役回城时，你更记得一场意外的城市事件，还是商店随城市繁荣多出的货？', 'CAM MAPUI PROS',
         [('记得那场事件，做了选择才知道影响谁', 's'), ('记得货架变化，老东西旁边终于有新货', 'c')]),
        ('公会里第一次在训练师那儿开出遗物，你更记得完成面板上的条件，还是拿走奖励那下？', 'TRAIN JOURNEY TALLY',
         [('记得那几条条件，我还记得先做了哪件事', 'q'), ('记得奖励，拿到一直缺的那件最有感觉', 'c')]),
        ('翻过几次道具商店后，你更记得手头金币终于够买，还是城里某件道具和自己那张卡刚好搭上？', 'MAPUI CAM TRAIN',
         [('记得终于买得起，前几关每笔都留着', 'g'), ('记得那套搭配，后来一想到卡就会想到它', 'b')]),
    ]),
    ('怎样记住自己的佣兵', '回想退休、轮换和手牌这三种不同的职业投入。', [
        ('第一个佣兵退休后，你先想起他要完成的个人目标，还是第一次看到新职业的那一刻？', 'OPTIONS RETIRE PROS',
         [('想起个人目标，做完那件事才像给他画句号', 's'), ('想起新职业，打开时我就想去玩他的牌', 'i')]),
        ('公会队员来来回回换过，你更记得最早那几个人一直跟着，还是试出来的一套新阵容？', 'GUILD TALLY',
         [('记得最早的几个人，他们后来一直有自己的位置', 'o'), ('记得新组合，几副牌碰在一起挺新鲜', 'b')]),
        ('一关里休过好几轮，你更记得自己保住了那张想用的牌，还是第一次用长休把手牌节奏做顺？', 'STEAM REST MAPUI',
         [('记得那张牌，我宁可少拿别的也想留它', 'r'), ('记得休完的节奏，终于弄清什么时候该歇', 't')]),
    ]),
    ('再开一回想留什么习惯', '回顾数字版附魔、看地图和队伍界面。', [
        ('玩过战役永久附魔后，回想最有印象的是当时亲手增强的那张牌，还是后来同职业接上它？', 'OPTIONS RETIRE MAPUI',
         [('记得当时那张牌，想起自己选它的理由', 'r'), ('记得后来的接手，一次投入在另一人身上延续', 'g')]),
        ('公会有旧关可重打。你更记得重新选手牌后的感觉，还是第一次在地图上看到那关的样子？', 'REST GUILD JOURNEY',
         [('记得新牌，熟关换一套玩起来像重学一遍', 'i'), ('记得第一次开图，后来换多少次牌还是先想到它', 'w')]),
        ('在数字版把一队人配好后，你更想留住自己的牌组搭配，还是记下这几位佣兵一路去过哪些地方？', 'STEAM MAPUI GUILD',
         [('留牌组，我想以后还能看当时怎么配的', 'b'), ('记地点，这几个角色和那趟路一直连在一起', 's')]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (key, (prompt, source_keys, choices)) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows, strict=True)):
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': key, 'text': prompt, 'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{source_key}' for source_key in source_keys.split()],
            'modes': [],
            'options': [{'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                        for letter, (label, signal) in zip('ABCD', ordered)],
            'design_purpose': purpose,
            'interpretation_boundary': '按 Steam Windows《幽港迷城》数字本体作答。只玩过其中一种模式，可换到另一道。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.gloomhaven-digital', '幽港迷城', ['steam-780290'],
    'Steam Windows 正式数字本体（public 20286313）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('Steam App 780290，Windows public 20286313；“幽港迷城”是 PC 中文通称，Steam 商品仍用 Gloomhaven，暂不含官方简中界面。',
           '同一题包覆盖原版数字战役与 Guildmaster，每个槽有跨场景替代题。个别地名用中译描述，英语名见逐题出处。',
           '不假定付费雄狮猛颚、佣兵挑战、后续《冰封迷城》或桌游二版功能。'),
)]
