from question_authoring import SIGNALS, pack


PREFIX = 'ORB1042670'
PC1 = 'https://www.youtube.com/watch?v=T1aLpxLMzrk'
PC3 = 'https://www.youtube.com/watch?v=y551fZMcP9Q'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('STEAM', 'PLAYISM Steam 简体中文本体', 'https://store.steampowered.com/app/1042670/Orangeblood/?l=schinese', 'developer', '官方《橙色的血液》书名号、Windows、简中、新胡差和四人。', 'OST 是单售，主要玩法来自本体。'),
    reference('CN', 'PLAYISM 官方简中游戏页', 'https://playism.com/cn/game/orangeblood/', 'developer', '新胡差人工岛、屋顶沙发、店里休息、回合菜单与小狗。', '只用游戏中的实际场景。'),
    reference('BUILD', 'Steam 本体 Windows public 11393899', 'https://steamdb.info/app/1042670/depots/', 'store_build_history', '2023-06-07 正式基线。', '2020 Windows 上市与其他平台的移植分开。'),
    reference('PATCH', 'PLAYISM Tier 1 已实装修复', 'https://steamdb.info/patchnotes/11393899/', 'developer', '当前构建及进度相关修复。', '只用于区分当前 PC。'),
    reference('PCNEWS', 'PLAYISM PC 发售与开发说明', 'https://playism.com/news/2020/0114/orangeblood_release_pcver/', 'developer', 'Vanilla、街头自贩机、随机鞋属性、手绘像素和游戏内节奏。', '署名日期与新闻发布时间、Steam 商品交叉核实。'),
    reference('PRESS', 'PLAYISM 本体角色和主题公布', 'https://playism.com/en/news/2019/1213/orangeblood_releasedate-2020/', 'developer', '故事身份、随身配乐、复古像素、随机装备。', '只采本体界面。'),
    reference('CAST', 'PLAYISM 东京展后发行稿转载', 'https://cmex.kyoto/2019/12/17/26451/', 'developer', 'Machiko 是化名 DJ.AUTOMATICO、Kenji 妹妹，Vanilla、Yazawa、Jackie 有独立背景。', '角色按同一 PC 发售稿，不写其现实式动作。'),
    reference('NEWS', 'PLAYISM Steam 日出酒店、DJ 效果更新', 'https://store.steampowered.com/oldnews/?appgroupname=Orangeblood&appids=1042670&feed=steam_community_announcements&l=brazilian', 'developer', 'Sunrise Hotel 电梯、Master Key、Machiko 画面。', '不选已修复的旧故障。'),
    reference('PC1', 'PC 正篇登岛与香格里拉实录', PC1, 'firsthand_gameplay', 'Vanilla 与 Machiko 初见、日出酒店屋顶、Fishbed Town、Designator 门禁。', '仅使用本体叙事和活动。'),
    reference('PC3', 'PC 正篇 Tier 2 和矢泽委托实录', PC3, 'firsthand_gameplay', 'Designator B 类许可、Yazawa、快速传送枢纽、面包店停车场、Fishbed Town。', '不采战斗过程。'),
    reference('CITY', 'Famitsu PC 点阵小动作和街道实玩', 'https://www.famitsu.com/news/202001/10190260.html', 'firsthand_gameplay', '食堂餐券、取餐吃饭还盘、屋顶高尔夫、Machiko 的基地、街边与钟声。', '题面不杜撰需要手动点击的菜单。'),
    reference('STUDIO', '同作录音室与食堂一手演示', 'https://www.4gamer.net/games/517/G051716/20201006056/', 'firsthand_gameplay', 'Machiko 写歌词、麦克风、沙发、像素食堂和饮料补给。', '同一作品移植实录，进入条件按 PC 正篇。'),
    reference('ACH', 'PC 原版支线、带狗与通关后实测', 'https://steamcommunity.com/sharedfiles/filedetails/?id=2135951306', 'firsthand_gameplay', 'Fishbed Town 狗、取名和送礼、餐厅、几段剧情、Ironbottom 通关后。', '只采 Steam 进度、伙伴和收集。'),
    reference('DOG', 'Steam 原版狗礼物与副线实玩', 'https://amidanata.hatenablog.com/entry/2021/03/22/014805', 'firsthand_gameplay', '小狗跟回据点、宠物送记忆物品、后期区域。', '只采用游戏内小狗和学习物品。'),
    reference('TIPS', '同作回合音乐、任务笔记、装备截图', 'https://totoneko.net/20201005', 'firsthand_gameplay', 'Chill Out 和 Heat Up、SP、任务物品笔记、程序记忆与中餐支线。', '同作跨平台共同机制，PC 可交叉。'),
    reference('SKILL', '同作支线及仓库、学习物品实玩', 'https://omotaro.com/ps4-orangeblood/', 'firsthand_gameplay', '碎片钥匙箱、装备属性、技能学习、存档限制。', '采用有 PC 证据的共有部分。'),
    reference('STORY', 'PC 角色介绍、混音带和街区试玩', 'https://entrylevelgames.com/orangeblood-review/', 'firsthand_gameplay', 'Machiko 的混音带、四人角色、据点和存档、服装店、结算效果。', '取作者实际 PC 试玩部分。'),
    reference('STEAMREV', 'Steam PC 用户界面与档位观察', 'https://steamcommunity.com/app/1042670/reviews/?browsefilter=toprated', 'firsthand_gameplay', '滤镜、迷你地图、装备、检查点与恢复机。', '不视个人评价为规则，配合实机。'),
]


SLOTS = [
    ('在新胡差落脚先去哪儿', '通过据点、街区和电梯切换观察最先在意什么。', [
        ('Machiko 把香格里拉的落脚处给 Vanilla。能自由走动后，你先去看看俱乐部的屋顶，还是按提示到 Fishbed Town？', 'PC1 CITY STORY',
         [('先上屋顶，一到新住处想看看上面是什么样', 'w'), ('去 Fishbed Town，有人等着就想先见到', 'q')]),
        ('到 Sunrise Hotel 的天台几次以后，电梯已经能通。你下一趟会先回到熟悉的楼层，还是在停机坪附近逛一圈？', 'NEWS PC1 PC3',
         [('先下楼，先到熟悉的地方把手边的事做完', 'q'), ('先逛天台，这块地方经过几次都还没细看', 'w')]),
        ('香格里拉屋顶开着，楼下街景也能自由逛。你宁可在楼顶沙发坐会儿，还是下去看新胡差哪条街最热闹？', 'CN CITY STORY',
         [('坐会儿，在这儿听海浪和配乐挺舒服', 'h'), ('下去逛，光在楼上看不见街角那些小店', 'w')]),
    ]),
    ('店里这一趟怎么过', '从真实道具、日常动作和屋檐下停留写出选择。', [
        ('队里掉了些 HP，旁边有自贩机，再走几步能进食堂。你先在机器上买饮料，还是去坐下来吃？', 'PCNEWS CITY STUDIO',
         [('先买饮料，两三下就能接着去原来的地方', 'q'), ('去食堂，想完整看一回取餐、吃饭和还盘', 'h')]),
        ('到 Seaside Drive-in 的餐厅，剧情那桌刚聊完。你先再看一眼这家店的布置，还是马上回新胡差城区？', 'ACH CITY PC1',
         [('看看店，点好饭大伙坐在那里挺有生活感', 'h'), ('回城区，地图里还惦记着另一条支线', 'q')]),
        ('经过屋顶的高尔夫位置，你手头没急事。会停一下试挥几次，还是走下去看看还没逛过的小店？', 'CITY STUDIO CN',
         [('停下试挥，像素人物连这个动作都有挺好玩', 'i'), ('下楼逛店，每转一层我都容易撞见新东西', 'w')]),
    ]),
    ('同伴有事先跟哪条', '用实际同伴任务、宠物和主线信息写行动取舍。', [
        ('Fishbed Town 里的小狗可以跟你回家。你会停下来把它带回据点，还是先去见 Pongjjag？', 'PC1 ACH DOG',
         [('带小狗回去，我想先给它找个能待下来的地方', 'h'), ('先去见 Pongjjag，这段事办完后可以回来找狗', 'q')]),
        ('Designator 说 B 类许可和 Yazawa 的事有关。你会先接着去找 Yazawa，还是回城区补一遍要用的东西？', 'PC3 STORY NEWS',
         [('先找 Yazawa，想弄清她为什么跟这张许可扯上关系', 's'), ('先回城区，把想买的补给找好再来', 'y')]),
        ('新胡差街上走近居民时偶尔会冒出几句对话。你会停下来听完这一位，还是顺着小地图先去找等着你的人？', 'CITY STORY STEAMREV',
         [('停一下，路旁的人有时会说出我没想到的事', 'o'), ('先去找人，眼前这段委托我更想接着看', 's')]),
    ]),
    ('随机装备从哪儿理起', '用非武器装备属性、钥匙和学习物品区分试验动机。', [
        ('箱里出了两双随机属性的鞋。你先装备面板总数涨得更多的那双，还是先看另一双带的额外效果？', 'PCNEWS PRESS SKILL',
         [('先换数值涨得多的，拿到提升就想早点用上', 'g'), ('先看另一双的效果，想找出标签里有用的搭配', 'b')]),
        ('碎片钥匙只剩一把，眼前箱子能开。你现在开这个箱，还是把钥匙留到更后面的区域？', 'SKILL STEAMREV PRESS',
         [('现在开，开箱当下发现是什么最有意思', 'i'), ('先留着，我想看看后面的箱子还会给什么', 'c')]),
        ('拿到一份能学技能的程序记忆。你会先让经常用的角色学，还是存着留给刚加入的队友？', 'TIPS DOG SKILL',
         [('先给常用角色，想把我熟悉的菜单配得更顺', 'b'), ('给新队友留着，想看看能做出不一样的分工', 'i')]),
    ]),
    ('跑图优先省路还是看路', '地图层级和可用快速通道给出具体的先后。', [
        ('笑容面包店停车场的快捷点已经开了。你先传过去办事，还是走街区楼梯顺便补逛几层？', 'PC3 CITY SKILL',
         [('先传，想赶快到已经决定要去的地方', 'q'), ('走下去，新胡差很容易漏一整条小路', 'w')]),
        ('下一站的名字一时想不起来。你会打开物品里的任务笔记，还是跟着小地图标记直接走？', 'TIPS PC3 SKILL',
         [('看笔记，想先弄清这次出发是去见谁', 's'), ('跟标记，走起来到了那儿就知道了', 'w')]),
        ('找港口街区出口时，新胡差几个楼层叠在一起。你会沿小地图试着走通一条，还是先回你记得的岔路再分辨？', 'CITY STUDIO PC1',
         [('从眼前这条试，一层一层走着认路更有意思', 'w'), ('回熟悉的岔路，先把确定的记号捋清楚', 'p')]),
    ]),
    ('轮到 Machiko 怎么用音乐', '只写回合中的游戏歌曲、状态和分工。', [
        ('Machiko 的曲目可以换。队里现在既缺一点 HP，也想让 SP 快些攒起来，你会选 Chill Out 还是 Heat Up？', 'TIPS STORY NEWS',
         [('Chill Out，先把队友这回合的状态稳住', 'y'), ('Heat Up，想让几个要等 SP 的技能早点有选项', 'b')]),
        ('Machiko 的特殊技能说明会随她播放的曲目而变。你会切到另一首看说明，再决定下回合怎么用，还是沿用现在的配法？', 'TIPS STORY NEWS',
         [('切过去看看，想弄明白同一个技能还会怎么变', 'p'), ('沿用现在这首，眼下这几个人的节奏已经顺了', 'b')]),
        ('换上装备后，你想看小队的回合表现是怎么变的。你会先用以前那首曲目给自己一个对照，还是同时换成另一首试试？', 'TIPS PCNEWS NEWS',
         [('沿用原曲，想单独看得出这次换装备的差别', 'p'), ('连歌也换，直接试一个和平时不同的组合', 'i')]),
    ]),
    ('主线停一站还是继续', '用任务备注、餐点材料和正篇通行进度测主动安排。', [
        ('江湖酒店那边曾请你找做包子的食材。手上拿到了能交的一份，你会回去交差，还是接着走下一片区？', 'TIPS PC3 ACH',
         [('现在送去，拿到后想看看店里会说什么', 'o'), ('先走新区，等下一次回城再把食材带过去', 'w')]),
        ('已经能从电子店找 Designator 打开第一区。你会先问下一步，还是留在城区把其他没接触的店逛一遍？', 'PC1 STORY CITY',
         [('先问，想知道进了 Tier 1 事情会怎么变', 's'), ('留一会儿，新胡差在主线外还有好多细节', 'w')]),
        ('回到城里，队伍能另开存档，也能接着去见任务人物。你是否先留站在这里的一个独立档？', 'STORY STEAMREV PC3',
         [('另存一份，这个进度想留作随时能回的地方', 'q'), ('接着走，这会儿想直接见到委托那边的人', 's')]),
    ]),
    ('录音、滤镜和通关后入口', '给本体中段或通关后玩家互相独立的选择。', [
        ('俱乐部里能进 Machiko 的录音室。你手上还有事要出门，会先听一段她斟酌歌词，还是等回店再来？', 'STUDIO CITY CAST',
         [('现在去听，平常可不容易撞见她在写歌词', 'o'), ('回店再听，手里这件事情已经做到一半', 'q')]),
        ('菜单里有可选的画面滤镜。进新胡差街口以后，你想试一款和霓虹更搭的，还是保留默认画面继续？', 'STEAMREV CN CITY',
         [('先试滤镜，想用另一种色调看同一片街', 'a'), ('保留默认，已经习惯这座城的样子', 'r')]),
        ('主线结束后，Ironbottom Heights 有需要付游戏钱的可选区域。你现在为这个入口花钱，还是先把城区支线收尾？', 'ACH DOG SKILL',
         [('去新区域，故事都走完了还想看看另一个角落', 'w'), ('先看支线，主线赶路时有些事一直没管', 'q')]),
    ]),
    ('哪段音乐更容易想起来', '回顾实际的混音带、屋内创作和两种场景配乐。', [
        ('Vanilla 刚上车就收到 Machiko 推来的混音带。你更记得两人一见面就聊音乐，还是新胡差在车窗外展开？', 'STORY PC1 PRESS',
         [('聊音乐那段，人刚见面就听得出她是什么性格', 'o'), ('车窗外的街，新胡差最初那一眼确实好看', 'w')]),
        ('去过录音室后，你更记得 Machiko 琢磨歌词时的样子，还是像素麦克风和屋里那些小物件？', 'STUDIO CITY CAST',
         [('记得她写词，这时能看到行动之外的 Machiko', 's'), ('记得制作室的物件，画出来小却有完整的阵仗', 'a')]),
        ('说起新胡差的声音，你更惦记店里坐着时的老派节奏，还是出门后海声和街头杂音混在一起？', 'CN PRESS CITY',
         [('店里那段节奏，坐下时最容易一直听下去', 'a'), ('街上的声音，有时候先听到才想过去看看', 'w')]),
    ]),
    ('四个人相处让你想起什么', '回顾角色性格与剧情中真实的同伴关系。', [
        ('Machiko 是 Kenji 的妹妹，又用 DJ 的名字演出。你更记得她和旧伙伴之间的关系，还是她一开口就恨不得推自己的音乐？', 'CAST PC1 STORY',
         [('旧伙伴的关系，弄清来历后更懂她为什么留下', 's'), ('她聊自己的音乐，很容易一下就把她认出来', 'r')]),
        ('Yazawa 和 Jackie 先后加入后，你更记得刚碰到两个人时的说话风格，还是四个人凑齐以后终于能用不同分工？', 'CAST STORY ACH',
         [('说话风格，没多久就知道是谁在开口', 'o'), ('四人分工，喜欢看一个组合渐渐有自己的用法', 'b')]),
        ('回想 Vanilla 受委托登岛的开头，你更记得她和玻璃后的人先谈条件，还是之后一路都有人陪她接这件事？', 'PCNEWS PRESS STORY',
         [('先谈条件，第一次以她的视角看见这件事的来由', 's'), ('有人陪她，结识这几个人才让岛上的故事活起来', 'o')]),
    ]),
    ('城里的小事为什么值得记', '取三种已实现的非战斗生活细节。', [
        ('你在食堂点过餐吗？更记得拿到食券到还餐盘那套动作，还是坐下后听到和外面不一样的音乐？', 'CITY STUDIO',
         [('记得动作，连还盘子都有单独的像素演出', 'a'), ('记得音乐，像从外面的嘈杂里突然坐下来', 'h')]),
        ('把 Fishbed Town 的小狗接回家后，你更记得它终于跟着回来，还是某次在据点又收到它送的东西？', 'DOG ACH CN',
         [('跟回来那段，给它找到歇脚的地方有点开心', 'h'), ('送东西那下，之前根本没想过它还会送礼物', 'f')]),
        ('第一次在天台休息的时候，你更想看成片的楼层和飞车，还是听着配乐多待一小会儿？', 'CN CITY STORY',
         [('看楼层，站高一点整个新胡差才有立体感', 'w'), ('多听一会儿，能坐着不赶任务的时间很难得', 'h')]),
    ]),
    ('回来重玩时会惦记什么', '从打包装备、商店和通关进度回顾。', [
        ('到了后期，你更记得第一次开出带少见效果的鞋，还是后来终于把它放进了一套顺手的配装？', 'PRESS PCNEWS SKILL',
         [('开出的那下，箱子之前看不出会给什么', 'c'), ('配好那套，终于知道几个效果可以一起用', 'b')]),
        ('如果重走第二个区，你更想再逛笑容面包店的入口，还是回到日出酒店把楼层和快捷点重新走一遍？', 'PC3 NEWS ACH',
         [('看面包店，这个招牌和里面的故事反差够大', 's'), ('逛酒店，记得当时刚熟悉几个楼层就想多跑两次', 'w')]),
        ('通关后还可以留在新胡差。你更想回香格里拉听一会配乐，还是去 Ironbottom Heights 看没走完的地图？', 'ACH CN SKILL',
         [('回香格里拉，整个故事收下去后还是想回到最熟的那站', 'h'), ('去新区域，重开存档最在意的是还能玩到什么', 'w')]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (prompt, source_keys, choices) in enumerate(rows):
        key = 'primary' if index == 0 else f'alt-{index}'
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
            'interpretation_boundary': '按 2020 Steam Windows Orangeblood《橙色的血液》的经历作答。题中的曲目变化和状态变化都在游戏内。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.orangeblood', 'Orangeblood《橙色的血液》', ['steam-1042670'],
    'Grayfax Software / PLAYISM 2020 Steam Windows 本体（public 11393899）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('PLAYISM 简中和 Steam 同一商品都使用完整名称 Orangeblood《橙色的血液》。',
           '按新胡差原版主线、四人、据点、宠物、小游戏、随机鞋属性和回合曲目出题。',
           '附售原声独立，题内只问游戏里能够听见和操作的内容。'),
)]
