from question_authoring import SIGNALS, pack


PREFIX = 'HD'
SYSTEM = 'https://www.hololive-dreams.com/en/system'
STORE = 'https://store.steampowered.com/app/4282500/hololive_Dreams/?cc=cn&l=schinese'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('PC', 'QualiArts Steam 简中商店与 Windows 配置', STORE, 'official_store', '本体、PC 免费开玩、简中界面和字幕、自动打歌、自制谱面；核对时 320 篇简中评测。', '按原生 Steam 客户端及游戏内菜单作答。'),
    reference('LAUNCH', 'COVER 正式开服公告', 'https://hololivepro.com/news_en/20260723-01-259/', 'publisher', '2026-07-23 JST Steam 和移动平台发布、无人岛背景、初始曲库和成员。', '以官方开服时间为准。'),
    reference('V13', 'QualiArts Steam 1.3.0 更新', 'https://steamcommunity.com/games/4282500/announcements/detail/674011436528173101', 'developer', '挑战 Live、成员板预设、浮游小游戏、鱼类和鱼饵。', '使用公开正式客户端。'),
    reference('BUILD', 'Steam Windows 公开版本 26904454', 'https://steamdb.info/patchnotes/26904454/', 'platform_metadata', '官方 1.3.0 更新的正式 Steam Windows 构建及时间。', '核对版次，不用商店标签推断玩法。'),
    reference('LIVE', '官方帮助：Live 模式', SYSTEM, 'developer', '歌曲重复游玩、官方 MV、演出录像、原创与翻唱、社区自制谱面。', '按曲库展示和 Live 设置。'),
    reference('SONG', 'QualiArts 正式曲库', 'https://www.hololive-dreams.com/en/music', 'developer', 'BIBBIDIBA、Shiny Smily Story、BLUE CLAPPER、The Brave、Megitsune 及正式曲库收录。', '使用常驻可见曲目。'),
    reference('UNLOCK', '公开正式版选曲和成员解锁记录', 'https://allthings.how/hololive-dreams-song-list-every-launch-track-and-how-to-unlock-it/', 'firsthand_gameplay', '四个难度档、唱片兑换、赤井心、星街彗星、白上吹雪、初始曲目。', '曲名和选谱与官方目录交叉。'),
    reference('PARK', '官方玩法：乐园', 'https://www.hololive-dreams.com/en/park', 'developer', '从无人岛出发，依次开放乐园区域和设施。', '建设指剧情设施，不假定自由选址。'),
    reference('QUEST', '官方帮助：建筑与成员任务', SYSTEM, 'developer', '玩 Live 或小游戏获得材料、建设设施、每日轮换成员、邀请券与玩得到的成员。', '仅在指定成员符合邀请条件或已出现的题面下适用。'),
    reference('CARD', '官方帮助：队长、服装与成员板', SYSTEM, 'developer', '成员任务解锁队长、衣装效果、代与类型的编队加成、连接格卡牌和效果范围。', '无付费、活动卡或随机抽取前提。'),
    reference('MINI', '官方帮助：小游戏清单', SYSTEM, 'developer', 'Hoppin’ Rope 大跳绳、料理消除、Mega Circuit 障碍竞速和多人迷你游戏。', '按该模式已解锁并可玩时回答。'),
    reference('OPTS', '1.2.0 Live 设置和自制谱面更新', 'https://www.hololive-dreams.com/en/news/detail/xxxf43oour0/', 'developer', '判定位置、轨宽和装饰谱面、自动选曲、暂停、私房与成绩详情。', '取 1.3.0 仍有的游戏功能。'),
    reference('LAKE', '官方汽水泡泡湾前往条件', 'https://www.hololive-dreams.com/en/news/detail/ydwwnk5rrr1p/', 'developer', '第三章、乘船扩张探索、各时段及地点的鱼类、鱼图鉴和水花飞球私人房。', '解锁要求明确，没到过可换题。'),
    reference('FIRST', 'Siliconera Windows 正式版实玩', 'https://www.siliconera.com/hololive-dreams-isnt-made-for-pc/', 'firsthand_gameplay', 'PC 键盘演奏、Live 体验、合奏成员演出和原版 Steam。', '按报道实玩的 Windows 输入功能。'),
    reference('TALENT', 'Shiori Novella 亲述与 PC 故事实玩', 'https://www.pcgamer.com/games/rhythm/hololive-vtuber-says-new-rhythm-game-on-steam-is-surprisingly-true-to-their-personas-for-a-reason-we-had-tons-of-involvement-with-the-script-and-dialogue/', 'firsthand_gameplay', '角色登岛、岛上互动与问候、明星独唱曲、角色卡。', '将游戏角色与真人演出素材分清。'),
    reference('GIFT', '官方列出的 Memory 昼夜展示两用', 'https://pre-register.hololive-dreams.com/en/', 'developer', 'Live 日夜照片可以放在乐园指定位置或设为个人页背景。', '明确为已拿到可展示纪念图的玩家。'),
    reference('CHEST', 'AppMedia 正式版开箱记录', 'https://appmedia.jp/hololive-dreams/80241715', 'firsthand_gameplay', 'HOLO Cinemas 和岛上其他设施的可查看宝箱。', '只描述虚构探索，不给固定位置。'),
]


SLOTS = [
    ('开了 Live 先玩什么', '区分熟歌打磨、探索曲风和成员故事。', [
        ('《BIBBIDIBA》的 Hard 还差几个音符就全连。你再打一遍，还是开一首没玩过的歌？', 'PC SONG UNLOCK',
         [('再打一次，我想把老断的那段打顺', 't'), ('试新歌，听听还没见过的演出', 'w')]),
        ('《Shiny Smily Story》刚过 Normal。接下来你会在原档冲一次全连，还是点开 Hard 看谱？', 'SONG UNLOCK FIRST',
         [('留在 Normal，先把整首歌打完整', 'k'), ('开 Hard，想看看熟歌在新难度怎么变', 'w')]),
        ('《The Brave》和《Megitsune》都已解锁。时间只够打一首，你怎样选？', 'PC SONG LIVE',
         [('选熟悉的那首，凭旋律就能跟上手', 'h'), ('选题材更陌生的那首，专门听翻唱怎么改', 'a')]),
    ]),
    ('今天先去找谁', '让成员任务、轮换邀请和角色本人作出不同选择。', [
        ('赤井心在乐园，手头的设施任务也能交。你先做她的成员任务，还是先把设施开起来？', 'QUEST UNLOCK PARK',
         [('先找赤井心，想看她的剧情和那首《感触》', 's'), ('先交材料，看看这座设施会开什么功能', 'y')]),
        ('今天的轮换没刷出你想找的成员，但邀请券可以请她来。你会用券吗？', 'QUEST TALENT',
         [('现在就邀她，这次上岛就是来找她的', 'r'), ('先和今天在岛上的人聊聊，券留着', 'o')]),
        ('白上吹雪已经能操控，星街彗星的成员任务还没做。现在你想从哪边继续？', 'QUEST UNLOCK SONG',
         [('切白上吹雪逛公园，看看熟悉的路换人会怎样', 'r'), ('先做星街彗星的任务，把独唱曲也解开', 'c')]),
    ]),
    ('乐园手里只有一点时间', '建设进度、局部搜寻和成品装饰有各自的机会成本。', [
        ('乐园开新设施还差一点材料。你愿意多打一首 Live，还是来一局料理消除？', 'QUEST MINI LIVE',
         [('打首 Live，顺便练一段喜欢的旋律', 't'), ('换料理消除，想动动脑子再收材料', 'p')]),
        ('经过已开放的 HOLO Cinemas 门口。你会进去找宝箱，还是继续去下一处建设点？', 'CHEST PARK QUEST',
         [('进去兜一圈，看看影院里藏了什么', 'w'), ('先完成建设，影院等任务走顺再回看', 'q')]),
        ('已收下 Live 的日景和夜景纪念图。你会先摆到乐园展示位，还是先给个人页换背景？', 'GIFT LAUNCH PARK',
         [('先装点乐园，想看它摆在景点里配不配', 'h'), ('先换个人页，挑一张更像自己风格的', 'a')]),
    ]),
    ('把演奏界面调到顺手', '区分视觉选项、表演背景和按键手感。', [
        ('打《BIBBIDIBA》时总顾不上看 MV。你会切到 Normal 自己打，还是开自动完整看一遍？', 'PC LIVE OPTS FIRST',
         [('换简单的谱，能分心看画面也能自己跟拍', 't'), ('开自动，这次就专心看看 MV', 'a')]),
        ('打《BLUE CLAPPER》时，判定提示老被你看漏。你会让提示跟着轨道走，还是固定在中间？', 'OPTS SONG FIRST',
         [('跟轨道走，看得出哪边的手掉了拍', 'f'), ('固定在中间，一处看完更省眼睛', 'y')]),
        ('Steam 键盘演奏里，遇到相邻音符总看成一个。你会先改轨道宽度，还是先找音符宽度？', 'OPTS FIRST',
         [('先改轨道，把整张谱横向拉开一点', 'y'), ('先改音符，弄清楚提示挨多近还看得分开', 'p')]),
    ]),
    ('换一张别人没见过的谱', '用发布、试玩和浏览筛选拆开对制谱的兴趣。', [
        ('给喜欢的歌做了一段自制谱面。你会先自己用键盘打一遍，还是继续把整首做完？', 'PC LIVE OPTS FIRST',
         [('先试刚做的这段，手感不对还能早点改', 'f'), ('先写完整，想看押点能不能贯穿整首', 'i')]),
        ('打开玩家谱面列表，既能找简单花样的，也有专做难点的。今天你想怎么挑？', 'PC LIVE OPTS',
         [('找平时少见的节奏梗，看作者怎么改编', 'w'), ('找偏难的谱，专挑自己不擅长的段落练', 't')]),
        ('有一张想发的自制谱面。现在这版好笑但难读，你会先收拾干净，还是把花样留下？', 'PC LIVE OPTS',
         [('整理到第一次玩的朋友也看得懂', 'o'), ('保留意外的部分，让谱面有自己的脾气', 'i')]),
    ]),
    ('选谁上台', '用实际成员板、队长服装、模式选择判断编队偏好。', [
        ('《Shiny Smily Story》要上场了。你先配同一期的成员，还是围绕自己选的队长配技能？', 'CARD SONG LIVE',
         [('先凑同一期，听熟悉的成员一起演', 'o'), ('围绕队长调技能，看看搭配能提多少分', 'b')]),
        ('成员板刚开了一个连接格，两张卡的加成范围不同。你选能覆盖现在技能的，还是留位置等新路线？', 'CARD V13',
         [('先放能覆盖现有格子的，下一场就见效', 'y'), ('留给另一条发展线，想尝试一套不同的队', 'b')]),
        ('挑战 Live 卡在一关。你会回成员板看看预设，还是回普通 Live 看看哪段还没打稳？', 'CARD V13 BUILD LIVE',
         [('从成员板找原因，看看搭队能补上多少', 'b'), ('回普通 Live 练手，让难段先变稳定', 't')]),
    ]),
    ('汽水泡泡湾有了新去处', '三个不同选择来自新岛地图、鱼图鉴和水花飞球。', [
        ('汽水泡泡湾刚开了新海域。船停在码头，你想去看新岛，还是回熟悉的钓点？', 'LAKE PARK',
         [('开船往新岛去，先看看海图上多了什么', 'w'), ('回钓点慢慢玩，很喜欢在那停一会儿', 'h')]),
        ('汽水泡泡湾的鱼图鉴还差一种。你会换鱼饵原地试，还是坐船去另一个点？', 'LAKE V13',
         [('先换饵试，看看同个点的鱼会不会变', 'p'), ('先去另一个钓点，沿路顺便开图', 'w')]),
        ('朋友在开水花飞球的私人房，你正想去钓晚间的鱼。今晚先玩哪一个？', 'LAKE MINI',
         [('进房和朋友玩，难得人正好都在', 'o'), ('先钓鱼，想找出夜里才来的一种', 'c')]),
    ]),
    ('大厅里想怎么玩', '同批素材之外，用三种小游戏本身支撑选择。', [
        ('蹦蹦大跳绳刚全队断了一次。你会叫大家再来一把，还是回大厅换个小游戏？', 'MINI PC',
         [('再跳一轮，想看看这次能不能一起跟上', 'o'), ('换个小游戏，今天想多尝几种玩法', 'w')]),
        ('料理消除和 Mega Circuit 都开了。只够打一局，你今天想玩哪个？', 'MINI OPTS',
         [('料理消除，想把屏幕上的食材顺成一套', 'p'), ('Mega Circuit，想跑一张热闹的障碍赛', 'f')]),
        ('Steam 上刚解锁 Puka Puka Fight，好友正在排 Mega Circuit。你会先去哪里？', 'V13 BUILD MINI',
         [('去玩新的浮游小游戏，先试清玩法', 'i'), ('先跟好友同排竞速，过关有人在旁边更热闹', 'o')]),
    ]),
    ('回忆第一次到乐园', '区分开荒叙事、成员闲聊和地图空间。', [
        ('头回登上无人岛时，你先被乐园要从零建起来吸引，还是好奇成员会怎样相处？', 'LAUNCH PARK TALENT',
         [('想看一块空地是怎么慢慢变成乐园的', 'g'), ('更想听她们在岛上各自说什么', 's')]),
        ('进过 HOLO Cinemas 后，留在你脑海里的更多是影院的造型，还是在里面发现宝箱？', 'PARK CHEST',
         [('影院看着就有自己的风格，路过还会进去看', 'a'), ('多拐一个角就发现宝箱的那一刻', 'c')]),
        ('汽水泡泡湾把海图开大后，你更留恋坐船看小岛，还是遇到按不同时段活动的鱼？', 'LAKE PARK',
         [('坐船远远看到没去过的小岛', 'w'), ('换时段去钓鱼，看图鉴逐项亮起来', 'c')]),
    ]),
    ('哪首歌会留下来', '区分表演的审美、演奏练习和成员叙事联系。', [
        ('打过《Shiny Smily Story》后，你最记得合唱站上舞台的感觉，还是快结束时的连击？', 'SONG LIVE UNLOCK',
         [('合唱开始，画面和声音一起起来那一段', 'a'), ('结尾把连击守住，松了口气的那一刻', 'k')]),
        ('解锁《Stellar Stellar》那次，什么让你后来还想回去看？', 'UNLOCK SONG TALENT',
         [('星街彗星的成员任务，让这首歌有了故事', 's'), ('歌本身的旋律和谱面，想换个难度再打', 't')]),
        ('《The Brave》和 hololive 原创曲打下来，你更常回放翻唱的新诠释，还是成员合唱里的熟悉的声音？', 'SONG PC LIVE',
         [('翻唱，听她们怎么把熟旋律唱出另一种感觉', 'a'), ('原创合唱，最想听那几位的声音凑在一起', 'o')]),
    ]),
    ('回想哪种进步最上头', '保留成员能力成长、自己手感变化和玩家编排。', [
        ('换过成员板连接格以后，你最享受发现卡牌影响范围，还是看到同一首歌的分数上去？', 'CARD V13 LIVE',
         [('摸清哪些格会被带动，搭出一组刚好配得上的', 'b'), ('打同一首歌，结果数字一下跳上去', 'f')]),
        ('把 Live 里的判定提示调顺以后，你更记得按下去终于合拍，还是游戏画面变得干净？', 'OPTS FIRST',
         [('打久了终于能听拍子下手，手感很实在', 't'), ('没那么多东西抢视线，舞台终于看得舒服', 'a')]),
        ('玩过社区自制谱后，你最怀念一张猜不到下一拍的谱，还是某张终于被你打通的硬谱？', 'PC LIVE OPTS',
         [('新鲜的那张，竟然能把这首歌做成这个样子', 'i'), ('终于打通的那张，之前卡住的地方全接上了', 'k')]),
    ]),
    ('想再进游戏的一刻', '用个人装饰、小游戏回忆和角色收集结束。', [
        ('整理过乐园的昼夜纪念图之后，什么更像是给自己的小奖励？', 'GIFT PARK',
         [('把喜欢的夜景放在乐园，经过时就顺便看看', 'h'), ('挑张适合自己的图做背景，让来访的人也能看见', 'a')]),
        ('蹦蹦大跳绳玩了几回，你更记得同伴笑场，还是全队终于过了之前老断的那一拍？', 'MINI PC',
         [('有人带着大家一起笑，失误也挺好玩', 'o'), ('大家忽然都跳准了，那个进步很明显', 'f')]),
        ('做过几位成员的任务后，你更惦记没解锁的人物名单，还是早就有了的本命在岛上的小剧情？', 'QUEST TALENT LAUNCH',
         [('想把名单上的其他人也一个个解锁', 'c'), ('想继续看看本命平时在乐园里说些什么', 's')]),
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
            'interpretation_boundary': '按 hololive Dreams Steam Windows 本体游玩经历作答；部分晚章和多人小游戏可用换题处理。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.hololive-dreams', 'hololive Dreams', ['steam-4282500'],
    'QualiArts Steam Windows 原生本体（2026-07-23 JST 正式运营；核至 1.3.0 public 26904454）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('Steam 商店正式名称为 hololive Dreams，官方简写 holodori，支持简体和繁体中文。',
           '按已经在 PC 正式客户端上线的乐园、成员任务、Live、浮游与钓鱼玩法作答。',
           '题目使用免费本体功能；玩家可用同槽备选处理没遇到的曲目、版本内容或区域。'),
)]
