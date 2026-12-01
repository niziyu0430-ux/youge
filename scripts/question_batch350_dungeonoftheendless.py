"""Dungeon of the ENDLESS, original 2014 Windows game, app 249050."""

from question_authoring import pack, source, three_situations


STEAM = 'https://store.steampowered.com/app/249050/Dungeon_of_the_ENDLESS/?l=schinese'
MANUAL = 'https://dlassets-ssl.xboxlive.com/public/content/6c79f08f-0bf5-4193-83bd-6ecb0803d2df/GameManual/8713c23a-35fe-4354-ae1f-d990c00cb4aa/en-US/index.html'
PC_GUIDE = 'https://steamcommunity.com/sharedfiles/filedetails/?id=343149704'
HEROES = 'https://steamcommunity.com/app/249050/discussions/0/3008927444665577249/'
DUST = 'https://community.amplitude-studios.com/amplitude-studios/dungeon-of-the-endless/forums/53-faq/threads/17878-things-every-new-player-needs-to-know'
SCIENCE = 'https://store.steampowered.com/news/posts/?appids=249050&enddate=1395654241'
CN = 'https://news.17173.com/z/wjdn/content/06042020/144440616.shtml'

SOURCES = [
    source('DOTE_PC', 'Steam 本体 · Dungeon of the ENDLESS，2014 Windows', STEAM, 'official_store',
           'Auriga 上的坠毁逃生舱，像素画面，随机实验室楼层，搬水晶去升降梯。'),
    source('DOTE_POWER', 'Amplitude 原版手册 · 房间与水晶', MANUAL, 'developer',
           '开门结算一回合，星尘供电，断开的房间不能独立通电，每层升降梯和队员确认。'),
    source('DOTE_MODULES', 'Amplitude 原版手册 · 资源、模组、英雄', MANUAL, 'developer',
           '食物用于升级、招人和恢复；工业建模组；科技研究。大模组可由具备能力的英雄操作。'),
    source('DOTE_PC_GUIDE', 'Steam 本体亲玩 · 模组、箱子、货币与楼层', PC_GUIDE,
           'firsthand_gameplay_reference', '大模组生产、操作岗位、触发开门、商人每位只收一种货币，箱内可见武器装备。'),
    source('DOTE_CREW', 'Steam 2014 本体亲玩 · Max、Gork 与招募', HEROES,
           'firsthand_gameplay_reference', '初始可选 Max 与 Gork，Max 打开房门产生的科技、英雄升级、后续招募、可操作模组。'),
    source('DOTE_DUST', 'Amplitude 社区 PC 玩家 · 星尘与商店', DUST,
           'firsthand_gameplay_reference', '星尘跨层重置，发现过用星尘交易的商人，开门推进经济。'),
    source('DOTE_RESEARCH', 'Amplitude Steam 研发说明 · 遗物与研究进度', SCIENCE,
           'developer', '遗物开启研究，研究消耗科技，通过数次开门完成，可能开发新模组或升级已知模组。',
           '只使用在原版手册和本体实玩中仍然存在的机制。'),
    source('DOTE_CN', '17173 编辑的中文实玩记录 · 无尽地牢', CN,
           'firsthand_gameplay_reference', '旧作中文通称，以及开门、供电和四种资源。', '核对原版 Windows 资料，移动端界面与改动不入题。'),
    source('DOTE_TW', '巴哈姆特电玩疯 · 2014 无尽的地下城发售介绍',
           'https://www.youtube.com/watch?v=wNB6hlM8yFs', 'firsthand_gameplay_reference',
           '台湾中文标题与准确英文副标，发售初期实机。'),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ('逃生舱的第一步', '从队员和坠毁舱的分路看熟悉感、角色和探路。', (
        ('选好 Max 和 Gork 后，逃生舱边有两扇门。你先让 Max 去开门，还是先把两人放在同一间？',
         '让 Max 去开，先看看这一层给了什么|先让两个人站在一起，再选开哪扇', 'w o', 'DOTE_PC DOTE_CREW DOTE_POWER'),
        ('开新档选起始队员时，你更想先保留一个用熟的人，还是挑个从没带下过地牢的？',
         '留熟面孔，我还有一套想接着玩的配合|带新人，想看看开场会被他带成什么样', 't r', 'DOTE_PC DOTE_CREW'),
        ('飞船刚坠毁，你想先让一个人顺着逃生舱门往外走，还是停一下认清两个人各有什么技能？',
         '先开门，看看落到这里究竟能找到什么|先看技能，分清接下来想把谁留在哪', 'w y', 'DOTE_PC DOTE_MODULES'),
    )),
    ('有限星尘照亮哪里', '同为点亮房间，选眼前连通、使用模组或改变关注范围。', (
        ('星尘只够再亮一间。水晶外有岔路，一边通向新门，另一边有空的模组座。你先亮哪边？',
         '先亮靠近新门的，我想接着往那边走|先亮带底座的，打算把这块地方用起来', 'w b', 'DOTE_POWER DOTE_PC_GUIDE'),
        ('刚捡到星尘，回头发现还能把水晶边一条暗岔道照亮。你会现在点上，还是先留着看下一间？',
         '现在点，这段路接通了玩起来才顺|再开一间，想知道星尘还能用在哪儿', 'y w', 'DOTE_POWER DOTE_DUST'),
        ('走到这层的升降梯后，剩下的星尘只够亮一间。你更想照亮回水晶的路，还是亮旁边有空位的房间？',
         '亮水晶那条路，下一步想直接搬过去|亮有底座的房间，还想在这一层多留一会儿', 'q b', 'DOTE_POWER DOTE_PC_GUIDE'),
    )),
    ('一个大模组座先用来做什么', '观察资源供给怎样影响玩家的下一件事。', (
        ('这层刚开出一个大模组座，手头工业只够造一座。你会先产食物养人，还是先产工业做下一批模组？',
         '先产食物，想把现在这几个人养起来|先产工业，留着把后面亮起来的房间用好', 'g b', 'DOTE_MODULES DOTE_PC_GUIDE'),
        ('有一座科技模组在亮着的房间生产。第二个空位出来后，你会接着多攒科技，还是转去补食物？',
         '多攒科技，想等到遗物房就有得挑|补食物，想尽早有余粮养队员', 'p g', 'DOTE_MODULES DOTE_RESEARCH DOTE_PC_GUIDE'),
        ('楼层已经开了大半，亮着的房间还空一个大模组座。你会现在补产量，还是把工业带去下一层？',
         '现在补，想把这一层还没开的门利用上|带去下一层，想一落地就有资源可花', 'b y', 'DOTE_MODULES DOTE_DUST DOTE_PC_GUIDE'),
    )),
    ('这一份食物怎么花', '区分新成员、既有队员和保留的实际选择。', (
        ('门后碰到一个能招进队的人。食物只够招他或升一个老队员，你会怎么花？',
         '招进来，想用多一个人的队伍再往下走|升老队员，想把一直用的能力继续养出来', 'o g', 'DOTE_MODULES DOTE_CREW'),
        ('替 Gork 存够了升级的食物，另一名队员刚掉了不少血。你会先投等级，还是先拿食物做恢复？',
         '先升级，正想看看熟悉角色养上去的变化|先恢复，想带着当前这个阵容接着探路', 'g h', 'DOTE_MODULES DOTE_CREW'),
        ('升降梯只差搬水晶，队里刚好攒到能升一级。你想现在升，还是带着食物去下一层再决定？',
         '现在升，让这轮练的人跟着队伍走下去|先带过去，到新楼层再看谁更需要这笔食物', 'g y', 'DOTE_MODULES DOTE_POWER'),
    )),
    ('操作模组的队员是否继续留岗', '比较留人生产、结伴探查和临时分配。', (
        ('有人已经在操作食物模组，另一人旁边还有一扇门。你让操作的人留着，还是两个人一起去看看？',
         '让他留着，开门时还想多存一点食物|一起去，想看两人的技能在新房间怎么接上', 'y o', 'DOTE_MODULES DOTE_PC_GUIDE'),
        ('两个队员都会操作，你只留一个给科技模组。让机智更高的留下，还是留那个这段路用不到技能的？',
         '让机智高的留，想把遗物研究先推起来|留此刻用不到技能的，常用的人跟我走', 'y r', 'DOTE_MODULES DOTE_PC_GUIDE'),
        ('准备去一条侧路时，正操作工业模组的队员跑得快。你会让他离岗去探路，还是继续在这里生产？',
         '调他出去，想尽快看完这条侧路|让他留下，原来这轮资源分配还有用', 'w y', 'DOTE_MODULES DOTE_PC_GUIDE'),
    )),
    ('研究遗物先点哪项', '以实际资源和研究进度辨别深挖、尝试和优先级。', (
        ('遗物界面一边是食物模组的升级，另一边有没造过的小模组。你只够研究一项，会点哪个？',
         '升级食物模组，想把现在这套生产接着做|研究新模组，想知道它跟现有的能不能配起来', 'g b', 'DOTE_RESEARCH DOTE_MODULES'),
        ('遗物旁已经快开完门，手里科技够开一项研究。你会点下去，还是留到下一层再花？',
         '现在点，想试试能不能在这层把进度走完|先留，想让下一层还有挑研究项目的余地', 'i y', 'DOTE_RESEARCH DOTE_POWER'),
        ('一项研究刚完成，遗物又能交互。你会翻看新一轮的选项，还是先去空底座看看刚学到的模组？',
         '看遗物，想知道现在还能顺着研究什么|去底座，想先看看新模组能建在哪里', 'p b', 'DOTE_RESEARCH DOTE_PC_GUIDE'),
    )),
    ('商人手里的装备值不值得换', '保留货币、调整装备和探索是不同取舍。', (
        ('商人卖一件你很想试的装备，他只收工业。你会当场换，还是留下工业开下一间的大模组？',
         '先换装备，下次开门就想试一下手感|留工业，下一间如果有空座就能直接用', 'i b', 'DOTE_PC_GUIDE DOTE_MODULES'),
        ('碰到只收食物的商人，他货架上有新装备。你会用食物买，还是继续留着招下一名队员？',
         '买装备，想先把手里的队员用出点变化|留着招人，我更期待有人加入原来的搭档', 'r o', 'DOTE_PC_GUIDE DOTE_CREW'),
        ('快下楼时碰到收星尘的商人，还买得起一件物品。你会花掉一部分，还是留给最后几间房供电？',
         '买件物品，想留给队员带去下一层|先留星尘，这一层的路还可以再理一下', 'g y', 'DOTE_DUST DOTE_PC_GUIDE DOTE_POWER'),
    )),
    ('发现升降梯以后先收尾什么', '对比完成楼层、查看遗漏与完成队伍的状态。', (
        ('找到升降梯时，地图上还有一扇贴在岔路边的门。你会先回去取水晶，还是最后开这扇看看？',
         '取水晶，想把这层顺利接到下一层|开门，不想留一块除我以外谁都不知道的地方', 'q w', 'DOTE_PC DOTE_POWER'),
        ('水晶还在舱里，升降梯旁刚翻出一件没装备的物品。你会先处理它，还是直接开始搬水晶？',
         '先给队员或背包腾地方，这件东西想带走|去搬水晶，已经可以看看下面一层了', 'c q', 'DOTE_MODULES DOTE_POWER'),
        ('发现升降梯时还有一个人留在大模组旁。你会先把人叫到出口附近，还是再开一扇门让他多生产一次？',
         '先叫人，让大家在同一处把这一层收好|再开一次，想把还在运行的生产用到最后', 'o y', 'DOTE_POWER DOTE_PC_GUIDE'),
    )),
    ('像素地牢在记忆里的样子', '区分对地图留白、氛围和旅程的感受。', (
        ('提起《无尽地牢》，你最先想起的是坠毁舱那块亮水晶，还是地图上迟迟没亮起来的岔路？',
         '亮水晶，最记得暗地牢里还有一处能回去|岔路，最记得开门前还不知道外面会通到哪', 'a w', 'DOTE_PC DOTE_TW DOTE_POWER'),
        ('想起 Auriga 的实验室，你记得更多的是像素房间里的光，还是一层层朝地表挪的那趟旅程？',
         '那些光，房间一亮整个画面像换了个地方|那趟旅程，搬着同一块水晶往上才像故事', 'a s', 'DOTE_PC DOTE_POWER'),
        ('一次开门后最让你记住的，是第一次从暗处看见升降梯，还是转头遇见一个可以同行的陌生人？',
         '升降梯，马上就觉得一层有了着落|陌生人，那次队伍后来跟刚开局完全不同', 'q r', 'DOTE_POWER DOTE_CREW'),
    )),
    ('开门为什么让一局好玩', '区分未知结果、回合反馈和设计累积。', (
        ('每开一扇门，左上的资源也会跳一下。更吸引你的是门后还没揭开的东西，还是每次结算能看到的变化？',
         '门后，下一间给什么才是我点开的理由|结算，喜欢看出刚改的那座模组有没有用', 'w f', 'DOTE_PC_GUIDE DOTE_POWER'),
        ('换一局，同样的两人从逃生舱出来，路却又变了。你最享受重新认路，还是用熟悉的资源规则慢慢理顺？',
         '重新认路，每次开局都有点新鲜|理顺资源，能把没见过的图过成自己的节奏', 'w y', 'DOTE_PC DOTE_MODULES'),
        ('记得遗物研究还差最后一次开门时，你更盼研究跳成完成，还是更想知道接下来会开到什么房间？',
         '盼研究完成，想知道铺了几回合的事能不能接上|想看房间，这个时候开门比等进度更吸引我', 'g w', 'DOTE_RESEARCH DOTE_POWER'),
    )),
    ('一路攒下的资源和队员', '以本游戏内的资源用途反映成长、收集或团队。', (
        ('回想把食物留进下一层的一局，你记得更清楚的是终于把老队员升起来，还是后来招来的新人？',
         '老队员，一路带他的感觉比开局时深了|新人，遇见他后我才开始重新分队员的活', 'g r', 'DOTE_MODULES DOTE_CREW'),
        ('从宝箱翻出一件物品后，你更喜欢把它穿给一直用的队员，还是把没见过的装备先收进背包？',
         '先穿上，想知道老搭档遇到新装备是什么感觉|先收着，捡到没见过的东西本身就开心', 'r c', 'DOTE_MODULES DOTE_PC_GUIDE'),
        ('想起一场工业和食物都很宽裕的楼层，你更高兴有余地布新模组，还是高兴能一直把原来的小队带下去？',
         '有余地布模组，终于可以用上自己想配的几台|原来的小队，舍得花资源把这些人一直带在身边', 'b o', 'DOTE_MODULES DOTE_PC_GUIDE'),
    )),
    ('把水晶送进升降梯时记住什么', '从同一目标辨别过关、阵容和回合对应的感受。', (
        ('搬水晶那段，最让你松口气的是看见升降梯已经到了，还是看到每个队员也都进了房间？',
         '升降梯到了，这层终于过完|队员到齐，他们全在我才觉得真的走了', 'q o', 'DOTE_POWER DOTE_PC'),
        ('上到新一层时，星尘重新开始算。你喜欢重新点亮第一间的感觉，还是喜欢食物和工业还能带着走？',
         '重新点灯，有一点又从未知开始|带着资源，能看出上一层为这一层留了什么', 'w y', 'DOTE_POWER DOTE_DUST'),
        ('再想起一次没能把水晶送上去的楼层，你更想重来比较哪次开门改变了局面，还是换两个队员开新局？',
         '回想开门，想弄明白那一局从哪儿变了|换两个队员，想经历一趟真正不一样的逃生', 'f r', 'DOTE_PC DOTE_POWER DOTE_CREW'),
    )),
]


PACKS = [pack(
    'dungeonoftheendlesspc', '无尽地牢（2014）', ['steam-249050'],
    'Amplitude 2014 Steam Windows 原版 Dungeon of the ENDLESS。使用原版逃生舱和可核实的随机楼层房型。',
    [three_situations(number, topic, purpose, *variants)
     for number, (topic, purpose, variants) in enumerate(SCENES, 1)],
    notes=(
        '可把未在自己档里遇见的队员、货币、商人、装备或遗物情境换掉。',
        '不采用 2023 年 ENDLESS Dungeon 的水晶机器人，也没有付费附加角色和额外舱型题。',
    ),
)]
PACKS[0]['sources'] = SOURCES
