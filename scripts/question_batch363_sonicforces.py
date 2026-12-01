from question_authoring import SIGNALS, pack


PREFIX = 'SOFO'
MANUAL = 'https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/637100/manuals/SF_STEAM_MANUAL_EN_LRv5.pdf'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('PC', 'SEGA 的 Steam 简中商品页', 'https://store.steampowered.com/app/637100/?l=schinese', 'official_store', '《索尼克 力量》2017-11-07 Windows、三种主角与自定义角色。', '限 Steam 637100 独立游戏。'),
    reference('BUILD', 'Steam Windows 公共构建', 'https://steamdb.info/app/637100/depots/', 'platform_metadata', '正式公开分支 2344591。', '用来限定 Windows 正式版。'),
    reference('STORY', 'SEGA 三位角色与抵抗军本篇', 'https://sonic.sega.jp/SonicChannel/gametitle/SonicForces.html', 'developer', '经典索尼克、现代索尼克、新人化身、双人搭档关及 Infinite 的剧情。', '仅游戏内卡通剧情。'),
    reference('VID', 'SEGA 太空港、赌场森林、各风格实机', 'https://sonic.sega.jp/SonicForces/movie/sp.html', 'developer', '已发布的关卡演示及《Fist Bump》《Park Avenue》《Aqua Road》《Sunset Heights》原声。', '和 Windows 正式关卡互证。'),
    reference('SET', 'SEGA PC 手册：标题菜单、剧场和设置', MANUAL + '#page=13', 'developer', 'Normal/Hard、无线电提示开关、字幕、剧场。', '仅有已解锁动画时回看。'),
    reference('PLAY', 'SEGA PC 手册：操作提示与检查点', MANUAL + '#page=15', 'developer', '金环、计时、重新开始本关或返回世界地图。', '仅游戏平台关卡。'),
    reference('ITEM', 'SEGA PC 手册：赛道物品', MANUAL + '#page=16', 'developer', '弹簧、路牌、金环及红星环。', '虚拟道路和游戏收集物。'),
    reference('RESULT', 'SEGA PC 手册：终点和结算', MANUAL + '#page=19', 'developer', '通关级别、时间、金环、重试奖励和徽章。', '只问自己的本地结算。'),
    reference('MAP', 'SEGA PC 手册：世界地图及关卡列表', MANUAL + '#page=20', 'developer', '四类地图标签、关卡类型、阶段名单、个人最佳和红星环数量。', '使用本体个人记录。'),
    reference('AVATAR', 'SEGA PC 手册：自定义角色及衣橱', MANUAL + '#page=23', 'developer', '七类角色、身体颜色、试衣间、防具外观物品。', '衣装题按已经解锁且可见服装。'),
    reference('AVDEV', 'Sonic Team 角色设计师的正式版说明', 'https://sonic.sega.jp/SonicChannel/special/gamecontents/sonicforces/20171124_001498/', 'developer', '捏人特色及鸟、狗、猫、狼、熊、兔、刺猬。', '讨论游戏能力和外观。'),
    reference('MIS', 'SEGA PC 手册：任务页', MANUAL + '#page=27', 'developer', '挑战任务和完成后发放外观物品等游戏奖励。', '不把需服务的 SOS 或限时活动作为题目。'),
    reference('SOUND', 'SEGA 音效团队关于太空港和公园大道', 'https://sonic.sega.jp/SonicChannel/special/staffcolumn/soundcolumn/ohtani/20170623_001369/', 'developer', '公园大道配乐与自定义角色、官方实机概况。', '曲名按本体演示。'),
    reference('EVERY', 'Windows 本体全流程实机', 'https://www.youtube.com/watch?v=7yae_Lo4stQ', 'firsthand_gameplay', '迷失山谷、太空港、公园大道、红门大桥、虚无空间和其他正式关卡。', '取主线片段；DLC 时间段单独。'),
    reference('CN', '3DM 中文实机：地图、收集与关卡名', 'https://www.3dmgame.com/gl/3714446.html', 'firsthand_gameplay', '迷失山谷、太空港、监狱大厅等简中叫法及红星环路线。', '中文与官方版名、PC 实机时间轴交叉。'),
    reference('GAMES', '一手逐关与关卡任务实录', 'https://www.neoseeker.com/project-sonic-2017/faqs/2930431-sonic-forces-a.html', 'firsthand_gameplay', '秘密关、额外关、个人挑战、数字环和银月环。', '采用正式本体相关条目，跳过其他平台专属项。'),
    reference('DLC', 'SEGA Steam 本体和附加内容清单', 'https://store.steampowered.com/dlc/637100/SONIC_FORCES/', 'official_store', '免费《夏特篇》、装扮包等属于原作额外内容。', '题目无任何 DLC 安装前提。'),
]


SLOTS = [
    ('这次在地图上点哪里', '四种地图段落和个人记录各自给出明确目标。', [
        ('迷失山谷刚打过，太空港已经开了。你会重跑山谷试新路线，还是先玩自己的角色？', 'MAP EVERY CN',
         [('回山谷，刚才有条岔路没走过', 'w'), ('进太空港，想看捏出来的角色怎么动', 'r')]),
        ('世界地图上，未打的主线和已解锁的秘密关都亮了。你今天先点哪一个？', 'MAP GAMES',
         [('先推主线，想接着看队伍后来怎么会合', 's'), ('先试秘密关，想知道里面多了什么花样', 'i')]),
        ('世界地图的关卡列表已经有各关最佳时间。你会挑落差最大的重跑，还是回最喜欢的关再玩？', 'MAP RESULT',
         [('重跑落差大的，想把那一关打熟一点', 't'), ('回最喜欢的关，打开就能享受那种节奏', 'h')]),
    ]),
    ('给自己的角色定个样', '种族、试衣间和收集奖励支持不同参与方式。', [
        ('新人要选种族。你想用能二段跳的鸟，还是会吸引附近金环的狼？', 'AVATAR AVDEV GAMES',
         [('选鸟，想试试平台上多一段跳能走到哪', 'i'), ('选狼，比较喜欢一路顺手收金环', 'c')]),
        ('试衣间有两件刚解锁的新饰品。你会先把新东西一起试上，还是凑回原来角色的配色？', 'AVATAR MIS AVDEV',
         [('先一起试上，说不定搭出原来没想到的样子', 'i'), ('沿原来配色选，想让角色看着还是熟悉的自己', 'a')]),
        ('挑战菜单里有想要的外观奖励，太空港也还差一个红星环。你现在先做哪件？', 'MIS MAP CN',
         [('去做外观任务，我想把角色的新搭配凑起来', 'a'), ('回太空港找缺的环，想先把那关收齐', 'c')]),
    ]),
    ('平台上留着另一条路', '不同地貌和技能中，玩家能在当前关选择速度、节奏或探索。', [
        ('迷失山谷看见一条能上去的岔路。你想停一拍去看，还是沿顺手的路线一路跑完？', 'CN EVERY ITEM',
         [('走岔路，搞清楚那边会连到哪儿', 'w'), ('沿熟路线跑，想让这次节奏完整一点', 't')]),
        ('经典索尼克进了赌场森林。平台和弹跳路线有得选，你会多弹几次找上方，还是先把稳路跑通？', 'VID EVERY GAMES',
         [('多试弹跳路线，看看能不能碰到没去过的平台', 'i'), ('先跑稳一点，等熟了再分心找新路', 'q')]),
        ('监狱大厅有竖起来的平台。你会先试鸟角色的二段跳，还是沿这一回找到的路直奔终点？', 'EVERY AVDEV GAMES',
         [('去试高一点的台，想看能不能另走一条', 'i'), ('照现在的路跑，先把这关跑完再折回', 'q')]),
    ]),
    ('结算页出来以后', '区分个人目标、首次完成和少重试等练习方式。', [
        ('公园大道过关了，结算时间比上次短，等级却没变。你会再跑一次试分数，还是先推下一关？', 'RESULT MAP VID',
         [('再跑公园大道，想看看这回能不能把等级也拉上去', 'k'), ('继续下一关，更多想把新关打完一遍', 'q')]),
        ('迷失山谷重试几次才过。你会回去把整段跑顺，还是只记住出错处留待下次？', 'PLAY RESULT CN',
         [('立刻重跑，趁刚学到的动作还记得', 't'), ('记住失误就往后走，保留整段故事的进度', 's')]),
        ('第一次跑完红门大桥，结算把时间和金环分开算。重来时你更想先练哪项？', 'RESULT MAP EVERY',
         [('先练跑图速度，想扔掉几段多余绕路', 'k'), ('先把金环分抓稳，想看到哪里还能多拿', 'f')]),
    ]),
    ('地图上还差一个东西', '用红星环、数字环、附加关区分不同完成感。', [
        ('太空港只差一个红星环。再进关时你会放慢速度四处看，还是先跑一遍确认漏在哪？', 'MAP EVERY CN',
         [('分段找，看到能上去的地方就一点点查', 'p'), ('先跑完整遍，看哪段平时还没走到', 'f')]),
        ('红星环已经齐了，太空港后来出现了数字环。下趟想按顺序收，还是回别关补第一套红星环？', 'GAMES MAP CN',
         [('试数字环，想把这关的新规则走明白', 'p'), ('回别关补红星环，想让地图上齐的关再多一处', 'c')]),
        ('额外关已经在世界地图出现，另一个主线关的个人最佳还有空间。你会先玩哪一个？', 'MAP GAMES RESULT',
         [('先去额外关，想见见平时主线里没有的机关', 'w'), ('继续打个人最佳，想看自己还能快多少', 'k')]),
    ]),
    ('设置随下一趟改一项', '对具体设置做出阅读、节奏或练习取舍。', [
        ('重跑现代索尼克关前，无线电通话可以留着或关掉。你今天怎么选？', 'SET STORY VID',
         [('留着，队友边跑边说话比较像在故事里', 's'), ('关掉，想专心听音乐和自己的按键节奏', 't')]),
        ('普通难度已经过掉几关。你会切 Hard 挑一个熟关，还是留在 Normal 先看没去的关？', 'SET PLAY MAP',
         [('换 Hard 重跑熟关，想试试自己能撑到哪', 'k'), ('留 Normal 推图，今天主要想多见几个场景', 'w')]),
        ('第一次跑新关时，提示可以打开。你会让它告诉你到什么地方该做什么，还是先自己走一遍？', 'SET ITEM PLAY',
         [('打开，先弄清机关的规律再靠自己跑', 'p'), ('关掉，想先靠画面试着读一遍路线', 'i')]),
    ]),
    ('日常跑图换个角色段落', '区分本体的现代、经典、自定义与搭档风格。', [
        ('周回时，壮观的现代索尼克段和经典的横版段都开着。你想先回哪个？', 'STORY MAP VID',
         [('选现代段，想再跑出一段不断的速度', 't'), ('选横版段，想慢一点把平台的走法读熟', 'p')]),
        ('红门大桥是索尼克和自定义角色搭档。刚过一次，你想重看两人的配合，还是回太空港玩自己的角色？', 'MAP STORY EVERY',
         [('再跑搭档关，喜欢看两个人同屏加速', 'o'), ('回太空港，这次想完全用自己捏的角色玩', 'r')]),
        ('经典索尼克的城市关还没跑熟，公园大道却能换一身衣服去重跑。你先挑哪一关？', 'MAP AVATAR EVERY',
         [('去练城市关，想把平台衔接跑顺', 't'), ('换装回公园大道，想看看新配色跑动时的样子', 'a')]),
    ]),
    ('看过的故事还想回放', '用实际剧场、音乐和抗争剧情而非讲道理设问。', [
        ('剧场已能回看旧过场，世界地图又开了新关。你会先补清故事，还是趁手热继续？', 'SET STORY MAP',
         [('先回剧场，想把之前没留意的几段接起来', 's'), ('继续新关，刚熟悉速度，想直接再跑一段', 't')]),
        ('公园大道的歌听熟了。再回这一关，你会先戴上耳机专心听，还是看看以前没走的旁路？', 'VID SOUND EVERY',
         [('听歌重跑一遍，有一段就是为了音乐想回来', 'a'), ('先换一条路，看熟悉的关还能发现什么', 'w')]),
        ('通过虚无空间后，你有空重跑一关，也能在剧场看剧情。你会从哪里再体验这一段？', 'STORY SET EVERY',
         [('重跑，想再感受自定义角色和索尼克一起向前的速度', 't'), ('回剧场，想再看看故事怎么从绝境接上', 's')]),
    ]),
    ('回想刚开始玩的那会儿', '角色参与、关卡结果和音乐记忆不混用。', [
        ('刚走完太空港时，你更记得第一次带自己的角色过关，还是地图上的新路线亮了？', 'AVATAR MAP EVERY',
         [('自己的角色真的进入故事了，我很记得那次', 'r'), ('地图往外开了一段，想立刻看看下一关', 'w')]),
        ('回看迷失山谷时，你更记得顺着路越跑越快，还是回头补到了第一枚漏掉的红星环？', 'CN ITEM EVERY',
         [('速度一下起来了，整个关像接成一段', 't'), ('终于找到了漏掉的东西，那一处后来都还记得', 'c')]),
        ('公园大道最容易让你想起什么，自己角色一出场的样子，还是一路跟着歌曲越跑越快？', 'VID SOUND AVATAR',
         [('自己的角色出场，那身搭配后来还用过', 'r'), ('歌曲跟速度接上的一段，后来还想单独听', 'a')]),
    ]),
    ('通关后哪种完成感更深', '时间、收集与推开秘密关的三类反馈。', [
        ('好不容易在一个本体关拿到想要的等级。你更在乎看到等级出来，还是发现少重试后成绩真涨了？', 'RESULT PLAY',
         [('等级跳出来，终于拿到了留给自己的目标', 'k'), ('看出成绩为什么涨了，下一关也能试着照做', 'f')]),
        ('找过一批数字环后，最想记的是解对顺序，还是地图上终于收完一列？', 'GAMES MAP',
         [('弄懂顺序，以后再看到也知道怎么来', 'p'), ('收集栏终于补齐了一列，还想让别关也齐', 'c')]),
        ('回想第一次玩到秘密关，你更喜欢它和主线不同的机关，还是一开始怎么从地图发现它？', 'MAP GAMES',
         [('机关，短短一段就有别的跑法', 'i'), ('地图突然多出入口，那一眼就像发现了个小秘密', 'w')]),
    ]),
    ('离开抵抗军还记得谁', '通过本篇不同角色的表现比较叙事代入、熟悉手感与搭档。', [
        ('回看索尼克从监狱回来后，最想聊的是他怎么和队伍会合，还是自己角色也帮上了忙？', 'STORY EVERY AVDEV',
         [('会合的经过，队伍几段故事终于接上了', 's'), ('自己捏的人真的参与了，这点特别有代入感', 'r')]),
        ('两种索尼克都跑过后，你更舍不得经典段的横版弹跳，还是现代段的音乐和镜头变化？', 'STORY VID MAP',
         [('横版弹跳，节拍熟了以后每一下都落得很顺', 't'), ('现代段音乐追着画面跑，最能想起那几关', 'a')]),
        ('搭档关跑完后，《Fist Bump》一响，你先想起两位一起冲的画面，还是关里的速度终于跑出来？', 'VID STORY EVERY',
         [('两人一块向前的画面，像刚完成一场合作', 'o'), ('全段速度上来的那次，后来还想再跑一次', 't')]),
    ]),
    ('下一轮会回到哪张图', '用主线、造型与记录中不同理由结束。', [
        ('做完新人角色的一身装备后，想重开的理由更像是再搭一个新角色，还是带熟角色补漏掉的关？', 'AVATAR MIS MAP',
         [('再搭一个，想看看角色换个种族和样子会怎样', 'i'), ('用熟角色补关，觉得这一身陪我只走了一半', 'r')]),
        ('回想主线推进到太空港之外后，你更想重走没看过的岔路，还是重看自己过的段落怎么排进故事？', 'STORY MAP SET',
         [('岔路，过关时没注意的还能回来慢慢看', 'w'), ('故事，在剧场把之前只瞄了几眼的部分补回来', 's')]),
        ('世界地图保留着各关的最好时间和收集记录。回去再打时，你更想改掉一个慢时间，还是补齐一个没集满的关？', 'MAP RESULT GAMES',
         [('改时间，想给过去的自己留一条更快的记录', 'k'), ('补收集，想把一块地图对齐再往别处走', 'c')]),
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
            'interpretation_boundary': '按 SEGA Steam Windows《索尼克 力量》正式本体关卡、角色和世界地图经历作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.sonic-forces', '索尼克 力量', ['steam-637100'],
    'SEGA Steam Windows 2017 正式本体（public 2344591）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('主线、角色创建、地图记录和可离线选择的关卡可作答。',
           '不以《夏特篇》、Super Sonic 等单独 DLC 或 SOS 和在线排行榜为前提。',
           '本作另有非同一作品的移动端 Sonic Forces: Speed Battle。'),
)]
