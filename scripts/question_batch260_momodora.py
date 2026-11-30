"""Momodora: Reverie Under the Moonlight (Steam 428550), PC base game."""

from question_authoring import SIGNALS, pack, source


def _source(key, title, url, kind, supports, limits):
    return {
        **source('MOM260_' + key, title, url, kind, supports, limits),
        'checked_at': '2026-12-01',
    }


SOURCES = [
    _source('PC', 'Steam PC 本体：Momodora: Reverie Under The Moonlight',
            'https://store.steampowered.com/app/428550/Momodora_Reverie_Under_The_Moonlight/?l=schinese',
            'official_product', 'Bombservice 与 PLAYISM，2016 年，App 428550|各难度与探索本体',
            '第四部作品。题面只用单人原作。'),
    _source('CN', 'PLAYISM 简体中文公告确认前作名称《莫莫多拉：月下遐想》',
            'https://playism.com/cn/news/2024/0111/1546/', 'official_localization_reference',
            '发行商将 428550 所属第四作称为《莫莫多拉：月下遐想》，与《月下告别》区分',
            '本条使用对前作的题名指称。'),
    _source('PUB', 'PLAYISM 本作官网：Kaho、卡斯特、探索与道具',
            'https://playism.com/en/game/momodora-reverie-under-the-moonlight/', 'official_product',
            'Lun 村祭司 Kaho 为解除诅咒去见女王|装备、对话与地方透露故事|像素美术和开局选难度',
            '不采用续作的纹章或伙伴系统。'),
    _source('MANUAL', 'Steam 随游戏提供的 Bombservice 官方手册',
            'https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/428550/manuals/MomodoraReverieUndertheMoonlight-Manual%281%29%281%29.pdf?t=1734415917',
            'official_game_manual', '铃铛存档|星钱可在游戏店铺购买物品|主动、被动栏和道具说明|Kaho、Cath、Askorn 的设定',
            '只用玩家可见规则和人物背景。'),
    _source('PATCH', 'Bombservice Steam 公告：PC 版 1.07 更新',
            'https://steamcommunity.com/app/428550/announcements/', 'developer_patch_notes',
            '地图存档点使用铃铛图标|Ring of Candor 附近有秘密会反复提示|改动城里 Moka 前的铃花位置|确认 Eri 城里重逢',
            '题面依 1.07 说明核对标记和声音，不使用旧版黄色方块。'),
    _source('ROUTE', 'Steam PC 实玩：地图分支、纹章、传送和回访',
            'https://steamcommunity.com/sharedfiles/filedetails/?id=638712055', 'firsthand_gameplay_reference',
            '可在不同地区回访|白叶纪念公园猫球、林地解锁传送的纹章|余烬之间纹章解锁空中闪避|四枚纹章解除去王家画廊方向的封印|结局前还能回图',
            '使用普通流程与实际可达范围，忽略穿序、特定操作连段、成就取巧和首幕旧版摆放。'),
    _source('ITEM', 'Steam PC 实玩物品记录：铃花、钥匙、清明碎片及猫球',
            'https://steamcommunity.com/sharedfiles/filedetails/?id=713876765', 'firsthand_gameplay_reference',
            '铃花是可用的回复物、同类可提升次数|清明碎片让黑暗好看清|猫球和通路|店里的提示戒指和妖精泪|充满秘密的地图、象牙虫与徽章交换',
            '道具的存放、界面和功能与手册及最新补丁核对。避开具体价钱和掉落数值。'),
    _source('MAP', 'Steam PC 亲玩地图：铃铛、象牙虫与体力碎片',
            'https://steamcommunity.com/sharedfiles/filedetails/?id=642031075', 'firsthand_gameplay_reference',
            '林地、城区、公园、余烬之间的相邻空间|分开的商人、铃铛、象牙虫和体力碎片位置',
            '不据旧版图指认铃花的精确位置。玩家选项不包含看外部攻略。'),
    _source('CHAPTERS', 'GameFAQs PC 对应版实玩：林地、城区与猫形态',
            'https://gamefaqs.gamespot.com/pc/186883-momodora-reverie-under-the-moonlight/faqs/75749',
            'firsthand_gameplay_reference', '开场木平台、卡斯特街道梯子和 NPC|铃铛恢复与存档|白叶公园猫形态过窄路，梯子和道具要用人形',
            '核对共通场景。题目不提供路线全解、攻击时序与游戏外按键。'),
    _source('ERI', 'PC 亲玩记载：Eri 在城里与林地的对话和物品交换',
            'https://www.youtube.com/watch?v=YUAJNx0FBi0', 'firsthand_gameplay_reference',
            'Eri 在地下区域、城里及林地的相遇|城里回答会改后续对话|条件具备时可交猫头鹰徽章与 Eri 交换护符',
            '题面只在人物和对应对话出现时使用。对话从不被描述为改变结局。'),
    _source('CNPLAY', 'Steam 中文 PC 实玩：白叶公园的兔子与象牙虫',
            'https://steamcommunity.com/sharedfiles/filedetails/?id=726647485', 'firsthand_gameplay_reference',
            '兔子花匠分批收象牙虫|林边与艾莉见面及换护符|白叶公园、森林木道相关物品',
            '道具外文名以游戏菜单为准，题目不用旧版提示音规则、路线步骤和收集数值。'),
]


def _slot(number, topic, purpose, cases):
    variants = []
    for index, (scene, text, references, choices) in enumerate(cases):
        offset = (number + index - 1) % len(choices)
        options = choices[offset:] + choices[:offset]
        variants.append({
            'key': ('V1', 'ALT1', 'ALT2')[index],
            'scene': scene,
            'text': text,
            'source_ids': ['MOM260_' + key for key in references.split()],
            'modes': [],
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'options': [
                {'id': identifier, 'label': label, 'signal': SIGNALS.get(signal, signal)}
                for identifier, (label, signal) in zip('ABCD', options)
            ],
            'design_purpose': purpose,
            'interpretation_boundary': '只解释游戏里这次取舍。题中地点、道具和对话已出现。',
        })
    return {'number': number, 'scene': topic, 'variants': variants}


QUESTIONS = [
    _slot(1, '走上面还是走下面', '区分先探索未经过的地方与沿已看见的路线推进。', [
        ('圣林开头的木平台', '刚进圣林，木平台上能继续向前，下面也能下去。你想先走哪边？', 'PC CHAPTERS ROUTE', (
            ('下去看看平台底下藏着什么', 'w'), ('顺着上面的路先往前走一段', 'stated_objective_progress'), ('先看下方有没有能爬回来的梯子', 'navigation_information_review'))),
        ('卡斯特街道的红梯', '进了卡斯特城，前面的红梯可以往上，街边还有个人站着。你先去哪儿？', 'CHAPTERS MAP', (
            ('先去聊聊，看城里的人怎么说', 's'), ('先上梯子，看看街道上面还通哪里', 'w'))),
        ('花园门第一次能开', '找到花园钥匙后，回到那扇认得出的门前。开门前，你还想先做什么？', 'ITEM ROUTE MAP', (
            ('直接进白叶纪念公园，看看门后是哪里', 'w'), ('先看地图，记住开门前要回访的地方', 'navigation_information_review'), ('先敲响附近的铃，留个好回来的地方', 'g'))),
    ]),
    _slot(2, '听见铃声就停一下吗', '观察是否把铃铛当作稳住收获、补充或规划下段的地方。', [
        ('第一次找到铃铛', '圣林里的铃铛就在眼前。还没走完前面一小段，你会现在敲响它吗？', 'MANUAL CHAPTERS', (
            ('现在敲，先存住刚走过的路', 'g'), ('先到下一屏看一眼，再回来敲', 'w'))),
        ('城里铃边用了几次铃花', '你带着用掉几次的铃花回到卡斯特城的铃旁。敲过铃后，先去哪儿？', 'MANUAL ITEM CHAPTERS', (
            ('趁次数补好了，试试刚发现的新路', 'w'), ('补好次数，回头找刚才漏掉的物品', 'c'), ('先在铃边整理道具栏，再往前走', 'y'))),
        ('地图上看见铃铛图标', '地图上一边是已经敲过的铃，另一边是还缺一小截的路。你往哪边去？', 'PATCH MANUAL MAP', (
            ('往铃走，先把这段进度存下来', 'g'), ('先补完那一小截，等回来时再存', 'c'), ('停一下，看看展开的地图哪边还连得上', 'navigation_information_review'))),
    ]),
    _slot(3, '猫比人矮一点', '观察新形态到手后想拿它试路，还是先把原形态的事做完。', [
        ('白叶公园找到猫球', '在白叶纪念公园拿到猫球，附近有矮洞，也有梯子。你先做什么？', 'ROUTE ITEM CHAPTERS', (
            ('变猫进矮洞，看看之前够不着的地方', 'w'), ('先保持人形爬梯子，把当前的路接上', 'stated_objective_progress'), ('在这块空地试一次来回变身', 'f'))),
        ('修道院的矮道', '回到修道院，铃附近有之前过不了的矮路。现在能变猫，你要拐进去吗？', 'ROUTE MAP CHAPTERS', (
            ('进去，想知道它是不是通向藏东西的地方', 'c'), ('今天先走主路，等更熟悉这一带再来', 'stated_objective_progress'))),
        ('猫形态走到梯边', '还在猫形态，前面正好有梯子，脚下的窄道也能再走一段。你怎么选？', 'ITEM CHAPTERS', (
            ('变回人形上梯子，去看看上面', 'stated_objective_progress'), ('保持猫形走完脚下这段，再折回来', 'w'))),
    ]),
    _slot(4, '纹章打开的新选项', '区分拿到新能力先回收旧路、练手或沿主线探索。', [
        ('可以在铃前传送了', '回林地找到能传送的纹章，熟悉的铃也在附近。第一次用传送，你会去哪儿？', 'ITEM ROUTE PATCH', (
            ('回之前卡住的地方，把旧路接上', 'c'), ('找靠近新区的可选铃，接着往前', 'stated_objective_progress'), ('先去一处熟地方，弄清哪些铃能选', 'p'))),
        ('第一次有空中闪避', '在余烬之间拿到能空中闪避的纹章。接下来先做哪件事？', 'ROUTE ITEM MAP', (
            ('找一段熟悉的落脚点练几次', 't'), ('回想哪里差一步过不去，原路试过去', 'f'), ('沿这里还没走完的通路继续', 'w'))),
        ('四枚纹章凑齐', '四枚纹章都到手，可以开的白色封印就在城里。你会把下一趟留给哪里？', 'ROUTE ITEM MAP', (
            ('去开城里的封印，往王家画廊走', 'stated_objective_progress'), ('先回一个没逛完的老地区', 'c'), ('先看手里的碎片、道具和地图，再选路', 'y'))),
    ]),
    _slot(5, '星钱和道具栏', '观察稀少货币和道具位先给照明、寻宝或比较实用性。', [
        ('城中商人的戒指', '卡斯特城的商人有提示秘密的戒指，也卖能抗异常的妖精泪。你现在先买哪个？', 'ITEM MANUAL PATCH', (
            ('买戒指，想找出走过却漏了的地方', 'c'), ('买妖精泪，把这一区往前走得安稳一点', 'g'), ('先不买，逛过下一段再看缺什么', 'w'))),
        ('暗道前的照明', '地下墓地的店有能照亮暗处的碎片，你还攒着星钱。你会怎么走过下一段？', 'ITEM MANUAL MAP', (
            ('买来照一下，先看清有没有岔路', 'navigation_information_review'), ('先用原来的道具走一段，星钱留着', 'g'), ('试走短短一段，看这笔钱值不值得花', 'f'))),
        ('圣林刚捡铃花', '圣林里拾到第一朵能回复的铃花，菜单提示可以装备。你会现在怎么做？', 'MANUAL CHAPTERS ITEM', (
            ('先放进可用栏，路上需要时能用', 'g'), ('先看说明，把这个栏位怎么用弄清楚', 'game_reference_first'), ('先把眼前的路走完，再到铃边一起整理', 'w'))),
    ]),
    _slot(6, '路上的人还在说什么', '观察愿不愿停下来听人物、回访或沿当前打算走。', [
        ('城里再遇见艾莉', '在卡斯特城又碰到艾莉，她对逃离这里有些悲观。你会怎样接她的话？', 'PATCH ERI PUB', (
            ('鼓励她，告诉她自己还想再试试', 'r'), ('认同她的担心，先不劝她改变主意', 's'))),
        ('林边把徽章带回来了', '艾莉回到林地，背包正好有她愿换的猫头鹰徽章。你会怎么安排这次见面？', 'ERI ITEM CNPLAY', (
            ('把徽章交给她，看看她想留给我什么', 's'), ('先留下这件收藏，和她聊过再继续走', 'c'))),
        ('街上遇到女骑士', '卡斯特城还有没查过的楼梯，你也刚看见城里的女骑士凯丝。你会先做什么？', 'MANUAL CHAPTERS PUB', (
            ('找凯丝说说话，先听听城里的事', 's'), ('先看那段楼梯去哪儿，回程再找她', 'w'))),
    ]),
    _slot(7, '哪里还藏了一点东西', '区分补收集、顺路进展与检验一个发现。', [
        ('戒指在白叶公园作响', '刚进白叶纪念公园一间房，提示秘密的戒指响了。你怎么找？', 'PATCH ITEM ROUTE', (
            ('沿墙边看看，先找能进的缝', 'c'), ('退出再进来，确认听到的是这间', 'f'), ('先开前面的路，记着这个地方回头找', 'stated_objective_progress'))),
        ('公园里有收虫子的兔子', '白叶纪念公园的兔子收象牙虫，你手上已经攒了几只。下一趟你想做什么？', 'ITEM CNPLAY MAP', (
            ('先交手里的，看看攒的能换到什么', 'c'), ('先走回一段没查全的路，多找几只再来', 'w'), ('这趟只走主路，下次路过再交', 'stated_objective_progress'))),
        ('木箱和草里一闪', '圣林路上已经认得一个能折回的出口，附近还有刚露出来的箱子。你先走还是先开箱？', 'MAP CHAPTERS MANUAL', (
            ('把箱子打开，再决定要不要离开', 'c'), ('先去出口看另一头是什么，回程再开', 'w'))),
    ]),
    _slot(8, '最后一条线索要不要先追', '观察主路已经能继续时是否转去试一条能解释故事的支路。', [
        ('画廊拿到封印之风', '王家画廊的封印之风到手，城堡方向也能走。你下一段打算怎么走？', 'ITEM ROUTE PUB', (
            ('先去城堡，看看王座那边发生了什么', 's'), ('回修道院试试这件新道具还有什么用', 'p'), ('找最近的铃，先存下画廊这段', 'g'))),
        ('在城堡的铃边停下', '城堡后段来到还能传送的铃边，女王就在前方。你现在更想做哪件事？', 'ROUTE ITEM PUB', (
            ('继续去见女王，想看现在会怎么收尾', 's'), ('回没走全的地区，把地图缺口补上', 'c'), ('回头找枫叶还能不能升级的线索', 'p'))),
        ('第一次到了城门', '从圣林到了卡斯特城门口。门里可继续，林地也还有几处没逛。你先选哪边？', 'PC PUB CHAPTERS MAP', (
            ('进城看看居民现在怎么样', 's'), ('先回去把林地没看过的地方看一遍', 'c'), ('先存档，等下再决定这趟往哪儿走', 'g'))),
    ]),
    _slot(9, '想起卡斯特街上的人', '回顾人物、线索和角色代入的触发点。', [
        ('地下第一次见艾莉', '第一次在地下遇见艾莉，你更容易记住她说的话，还是当时找到的路？', 'PATCH ERI PUB', (
            ('记得她劝人赶快离开这座城', 's'), ('记得再拐个弯，才发现里面还有人在', 'w'))),
        ('凯丝还在城里', '想起凯丝在卡斯特街上的样子，哪一点最让你下次见她会停下来？', 'MANUAL PUB CHAPTERS', (
            ('想听她怎么看待已经变了的城', 's'), ('以祭司的身份，同样想多关心这里的人', 'r'), ('想看看这次撞见她的地点变了没有', 'w'))),
        ('听起老城的旧事', '在卡斯特遇见念叨过去的阿斯科恩。你更想弄明白哪一部分？', 'MANUAL PUB CN', (
            ('他记得的卡斯特原来是什么样', 's'), ('提到的旧事能不能和路上捡到的物件接起来', 'p'), ('还有没有别人也说起过城的另一面', 'w'))),
    ]),
    _slot(10, '还会想起哪一张图', '回顾地图氛围、移动和线索所留下的不同印象。', [
        ('圣林暗色的开头', '回想开场的圣林，有哪一幕最容易让你想回去慢慢走一遍？', 'PC PUB MANUAL CHAPTERS', (
            ('像素树林和小路上的光映在一起', 'a'), ('下了木平台，第一次发现下面还有路', 'w'), ('拿到铃花，第一次感到这趟路还能接着走', 'g'))),
        ('爬出白叶公园的一节梯子', '拿到猫球之后，公园那段路最让你记住的是哪个瞬间？', 'PUB ITEM CHAPTERS', (
            ('小猫钻进人形过不去的洞，前面又亮了', 'w'), ('想起同一个角色已经有两副样子', 'a'), ('走回梯子边才发现要变回人形', 'p'))),
        ('地下光照的边缘', '走过地下墓地，哪一点最值得你重看那段？', 'PUB ITEM MAP', (
            ('照明物把一小块暗处显出来的样子', 'a'), ('原来黑暗里还有另一条能走的路', 'w'), ('遇到的角色让这片地下不只是一张图', 's'))),
    ]),
    _slot(11, '重来想换哪种走法', '区分少绕路、练手和选择不同体验方式。', [
        ('新开一局时的难度', '再开一局，难度还能重选。你会因为什么换掉上次的设定？', 'PC PUB', (
            ('想轻松走一遍，把当时略过的对话补回来', 's'), ('想给已经熟悉的路加点挑战', 'k'), ('想试一试同一个地方在另一个难度下的节奏', 'f'))),
        ('两次都到同一口铃', '终于熟悉通向白叶公园附近铃铛的路线。下次来，你更想试哪件事？', 'MANUAL ROUTE MAP', (
            ('用熟悉的顺序跑，看看少走一次回头路', 't'), ('反过来走，从另一个入口摸清怎么接起来', 'p'), ('把第一次看到却没拿的东西捡起来', 'c'))),
        ('第二趟进余烬之间', '余烬之间第一次走得匆忙。现在回头，你更愿意怎么打发这一趟？', 'ROUTE MAP ITEM', (
            ('沿旧路找剩下的体力碎片或象牙虫', 'c'), ('停下来试熟刚得到的空中移动', 't'), ('先跟着地图空白走，看看能不能绕个新圈', 'w'))),
    ]),
    _slot(12, '走到这里最想留下什么', '回顾故事收束、路线发现或收集本身最值得回味的部分。', [
        ('终于到了卡斯特城堡', '走进卡斯特城堡时，哪件事更能让你觉得一路走来有意思？', 'PC PUB ROUTE', (
            ('想知道女王和诅咒究竟是什么关系', 's'), ('看到原本几片不相连的路终于接通', 'p'), ('走到这里还能把旧地区漏下的收藏补完', 'c'))),
        ('地图只剩几个拐角', '这趟快收尾了，地图还有几处小空白。回想这一路，什么让你最愿意回去？', 'PATCH MAP ROUTE', (
            ('铃能把我送回去，新旧路线可以接着看', 'w'), ('还想看看提示戒指没响过的那些角落', 'c'), ('想回林地听完还没听到的人物近况', 's'))),
        ('铃花一路够用', '回想这一路的铃花，你更愿意记住它陪你做成了什么？', 'MANUAL ITEM PUB', (
            ('有回复可用，才敢接着往陌生处走', 'w'), ('把几个难走的来回终于练顺了', 't'), ('挨个找齐了路上越来越多的铃花', 'c'))),
    ]),
]


PACKS = [pack('momodorareveriepc260', '莫莫多拉：月下遐想', ['steam-428550'],
              'Steam PC《莫莫多拉：月下遐想》原作，按 1.07 公告核对', QUESTIONS, notes=(
                  '12 道主场景各有两道独立替代题。林地和城里前期有可用的换题场景。',
                  '采用 PLAYISM 已用的中文作品名。角色和道具名称依据剧情及作用识别，不要求玩家熟悉某套汉化。',
                  '以角色与地图的已开放状态出题，未提供真实伤害、武器技术或通关操作。',
              ))]
