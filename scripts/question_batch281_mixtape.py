"""Mixtape, Steam Windows base edition and free updates (2582320)."""

from question_authoring import SIGNALS, pack, source


def _source(key, title, url, kind, supports, limits):
    return {
        **source('MX281_' + key, title, url, kind, supports, limits),
        'checked_at': '2026-12-01',
    }


SOURCES = [
    _source('PC', 'Steam：Mixtape Windows 正式版', 'https://store.steampowered.com/app/2582320/',
            'official_product', '2026 年 5 月 7 日正式发行|滑板、梦中飞行、恐龙公园、球类等记忆章节',
            'Steam App 2582320，题目按作品内的线性叙事和可操作范围。'),
    _source('PUB', 'Annapurna 发行方：Mixtape', 'https://new.annapurnainteractive.com/en/games/mixtape',
            'official_product', '三人最后一晚|音乐选集和回忆段落|青春叙事',
            '不把不同小游戏的表现写成改变结局。'),
    _source('TRAILER', 'Annapurna 发售实机预告', 'https://www.youtube.com/watch?v=aQoEd5rnxiQ',
            'developer_gameplay', '滑板、拍照和滞空等画面|盒带与三人合流|PC 正式推出',
            '只用无害的角色互动、构图和游戏内控制。'),
    _source('ACH', 'Steam 正式版成就里的互动', 'https://steamcommunity.com/achievements/2582320',
            'official_achievement_list', '卧室回忆、卡带、小猪气球、轮胎秋千、拍照、冰沙、刷门、搬沙发与扫落叶',
            '用成就确认机制存在；不凭空设时限、分支、奖励。'),
    _source('UP', 'Beethoven & Dinosaur Steam 发行和免费更新',
            'https://steamcommunity.com/app/2582320/allnews/', 'developer_patch_notes',
            '1.1 版章节选择增 Play from Outro|修正收集解锁|通关后主菜单增加 Slater 的 The Dark Castle',
            '题干标注通关或已更新的界面。'),
    _source('FULL', '完整章节实玩记录', 'https://www.youtube.com/watch?v=4smR2OqMguk', 'firsthand_gameplay_video',
            '正式版实机时间轴|各房间、海边段、旧派对、屋顶、恐龙公园与结尾',
            '按顺序章节与原生交互，不把发售前宣传当操作证明。'),
    _source('INTERACT', '实玩逐章记录：房间、物件与小游戏',
            'https://www.powerpyx.com/mixtape-100-walkthrough/', 'firsthand_gameplay_reference',
            '唱片机、黑色笔记本、相片串、照片、窗帘|冰沙口味与旧配方|打水漂选择离开|手持录像和营房准备',
            '只用已出现的互动和行为顺序，不把第三方计时或路线写成强制。'),
    _source('ALTPLAY', '发售实玩：可操作的房间与可选物件', 'https://www.youtube.com/watch?v=WGDaHOWan2o',
            'firsthand_gameplay_video', '路上移动、三人卧室、近摄与道具提示|分章节回看固定流程',
            '只核对原生交互与动作的可选性。'),
    _source('MUSIC', '创意总监专访：选曲和人物记忆',
            'https://www.abc.net.au/news/2026-05-29/mixtape-video-game-johnny-galvatron/106719704',
            'developer_interview', 'Stacey 想去纽约做音乐相关工作|开场 DEVO《That’s Good》|配乐与关卡记忆关系',
            '使用事实、人物和曲名，题面为原创。'),
]


def _slot(number, topic, purpose, cases):
    variants = []
    for index, (scene, text, references, choices) in enumerate(cases):
        offset = (number + index - 1) % len(choices)
        options = choices[offset:] + choices[:offset]
        variants.append({
            'key': ('V1', 'ALT1', 'ALT2')[index],
            'text': text,
            'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': ['MX281_' + key for key in references.split()],
            'modes': [],
            'options': [
                {'id': chr(65 + position), 'label': label, 'signal': SIGNALS.get(signal, signal)}
                for position, (label, signal) in enumerate(options)
            ],
            'design_purpose': purpose,
            'interpretation_boundary': '按当时可摆弄的东西和自己玩过的段落作答。',
        })
    return {'number': number, 'scene': topic, 'variants': variants}


PACKS = [pack(
    'mixtapepc281', 'Mixtape（冒险）', ['steam-2582320'],
    '《Mixtape》Steam Windows 正式版与已发行的免费更新',
    [
        _slot(1, '走进卧室先碰什么', '比较先翻物件、先找朋友和先顺着剧情。', [
            ('Rockford 房间：唱片机、滑板和 Slater', '进 Rockford 房间，唱片机、滑板、躺在床上的 Slater 都能点。你先做什么？', 'PC INTERACT FULL',
             (('先摆弄唱片机，看看屋里听什么', 'a'), ('先看滑板，想知道她以前怎么用这块板', 'w'), ('先找 Slater 聊两句', 'r'))),
            ('Debbie 房间：架子奖杯和梳妆台照片', 'Debbie 的房门打开了，架上有奖杯，绿柜上有照片。你先看哪件？', 'INTERACT ALTPLAY',
             (('先翻奖杯，想找房间主人的线索', 'p'), ('先看照片，想知道谁在那里留下过记忆', 'r'))),
            ('Cassandra 房间：床边磁带和奖杯柜', '到 Cassandra 家，床旁有磁带，柜里有奖杯。你先看哪边？', 'INTERACT FULL',
             (('先看磁带，想知道她在家听什么', 'a'), ('先看柜里的奖杯，接上她的往事', 's'), ('先点 Cassandra，听她自己讲', 'r'))),
        ]),
        _slot(2, '到了小游戏想把注意力放在哪', '区分摸清动作、忙着看目标和顺着已有节奏。', [
            ('开场和朋友下滑板长坡', '开头三个人踩滑板下坡，游戏里可以带着滑板跳起来。你这趟想怎么玩？', 'PC TRAILER MUSIC FULL',
             (('遇到顺手的地方就跳两次，试试手感', 'i'), ('先稳稳跟着两人，把歌听完', 'h'))),
            ('Cassandra 击垒球时看到缩圈', '轮到 Cassandra 打垒球，画面有瞄准圈，也能看到球飞来。你更靠什么来按下？', 'INTERACT ACH',
             (('盯着圈什么时候重合，跟提示来', 'game_reference_first'), ('多看投球的节奏，按自己判断挥棒', 't'))),
            ('回忆段落浮起来遇见小猪气球', '倒着飘起来的那段，几只小猪气球在路上。你怎么过？', 'TRAILER ACH FULL',
             (('转过去碰几只，想看看它们怎么弹开', 'i'), ('让人物沿着原路飘，腾出眼睛看背景', 'a'))),
        ]),
        _slot(3, '提示已经能走了，还留多久', '比较逛够了才走、专门补一处目标或立即推进。', [
            ('打水漂时右边有轮胎秋千', '打水漂时已经能离开，右手边的轮胎秋千还没试。你会做什么？', 'ACH INTERACT ALTPLAY',
             (('再丢几颗，试试能不能穿过轮胎', 'i'), ('点离开，水边这段已经玩够了', 'g'))),
            ('恐龙公园火山后还可拍照', '过了恐龙公园的火山区，相机还能拍。要往前走前你还想做什么？', 'PC TRAILER ACH INTERACT',
             (('换个角度，把刚才没拍清的东西拍进来', 'a'), ('再凑几张，想把这段的拍照成就做完', 'c'), ('先往下走，看看队友到了哪儿', 'g'))),
            ('屋外黄色冰箱与下一项刷门', '秘密据点的油漆罐能开刷门小游戏，黄色小冰箱也能看。你先做哪件？', 'INTERACT FULL',
             (('先看冰箱，这个地方还有不少没翻的', 'w'), ('点油漆罐，看看三人怎么把这里收拾起来', 'g'))),
        ]),
        _slot(4, '随着物件往哪段记忆走', '区分推剧情、了解朋友以及为房间留一点停顿。', [
            ('房间桌上发光的卡带', 'Rockford 的桌上卡带亮了，架上还有没点过的 CD。你先碰哪样？', 'INTERACT ALTPLAY',
             (('拿桌上卡带，想接着听下一段故事', 'g'), ('先看架上 CD，想补一补她的听歌口味', 'w'))),
            ('冰沙回来看到房间抽屉', '做完冰沙回到房间，梳妆台抽屉能拉，朋友也还有话。你先做什么？', 'INTERACT FULL',
             (('先拉开抽屉，在一堆旧东西里找票根', 'p'), ('先听 Cassandra 和 Slater 还要说什么', 'r'))),
            ('拍照亭回来看到贝壳', '拍照亭回忆回来，柜上有贝壳，纸箱上有张照片。你先看什么？', 'INTERACT ALTPLAY',
             (('先拿贝壳看看，想知道它会带出哪段事', 'w'), ('先看照片，想看看能不能认出里面的人', 'p'))),
        ]),
        _slot(5, '同一个小游戏可以换种玩法', '区分照自己的口味、完成已有目标和玩出一个效果。', [
            ('在冰沙机选几种口味', 'Ultimate Slushie 里几种冰沙都能混。你会怎么装这一杯？', 'ACH INTERACT FULL',
             (('试个没喝过的混合口味，看看颜色变成什么', 'i'), ('知道 Slater 的配方了，就照他墙上那张重做', 'game_reference_first'), ('只装我最想选的味道', 'h'))),
            ('恐龙公园第一处有相机可拍', '到恐龙公园，手里相机可以用了。第一张你想怎么取景？', 'PC PUB TRAILER ACH',
             (('先拍大恐龙，让它进满画面', 'a'), ('先转一圈，找刚进来时没注意到的角落', 'w'))),
            ('据点刷门一开始选滚筒从哪下手', '刷门那段，整扇门还没铺色，滚筒在手。你会先刷哪里？', 'ACH INTERACT',
             (('从门边一条条刷，想把没铺色的地方都填上', 'management_status_review'), ('从中间下滚筒，先看一大块变色', 'a'))),
        ]),
        _slot(6, '碰到手忙脚乱的动作怎么调整', '比较先认清操作、保持手感和观察动起来的反应。', [
            ('屋顶 Slater 递来 Minimaster', '屋顶上 Slater 把 Minimaster 递给你换电池。刚拿到时，你会怎么上手？', 'ACH INTERACT FULL',
             (('先转一转找电池盖，看清再弄', 'p'), ('认得电池盖就直接开始，想顺手装好', 'g'))),
            ('搬沙发时两人各控一端', '搬沙发时分别控制两端，已经快到地上的标记了。你会怎么摆？', 'ACH INTERACT FULL',
             (('先摆正一端，另一端再慢慢拉到框里', 'management_status_review'), ('让两端一起移动，试着一次对齐', 't'))),
            ('扫叶圈里大堆和零星落叶', '扫落叶时圈里还剩一堆，边缘也有几片。你先扫哪边？', 'ACH INTERACT',
             (('先扫大堆，剩下的碎叶回头补', 'g'), ('从边上开始一片片清，看哪里还漏着', 'management_status_review'))),
        ]),
        _slot(7, '还想多看谁或什么', '比较从朋友身上读信息和从场景的小东西往回找。', [
            ('耳机回忆结束后便笺板挂了东西', 'Rockford 耳机那段结束，两个朋友和墙上钉着的东西都能点。你先看哪边？', 'INTERACT FULL MUSIC',
             (('先翻墙上的东西，想拼起那段记忆', 'p'), ('先点朋友，想听他们怎么说起这副耳机', 'r'))),
            ('Slater 房间唱片机反侧是鱼缸', 'Slater 房里唱片机和鱼缸都有提示点。你想先看他的哪一面？', 'INTERACT FULL',
             (('先点唱片机，想听他平时在放什么', 'a'), ('先点鱼缸，想听他从这一排小东西说起', 'w'))),
            ('旧派对手持摄录机时边上有人举手', '派对里拿着 Slater 的摄录机，有白框，也有人举手。你先做什么？', 'ACH INTERACT FULL',
             (('先跟白框走，把这段正要拍的人拍下来', 'g'), ('先去和人击掌，逛一会儿再继续拍', 'r'))),
        ]),
        _slot(8, '想把哪段补回来', '比较补过关、回看喜欢的段落和尝试通关后新内容。', [
            ('用章节选择回补遗漏的房间交互', '都通关了，Rockford 房间还有东西没翻。再打开游戏时你会先补吗？', 'ACH UP INTERACT',
             (('回到她房间，找找上次没点的东西', 'c'), ('先选喜欢的章节重玩，房间之后再补', 'h'))),
            ('想跳到已玩章节的末尾', '章节选择里能用 Play from Outro。想重看一段收尾时，你会怎么开？', 'UP',
             (('直接从尾段进，看我现在想找的那一幕', 'g'), ('从章节开头玩一遍，想带着前情看到最后', 's'))),
            ('通关后主菜单出现新收录', '通关后主菜单能进 Slater 的《The Dark Castle》。你还有一会儿，先点哪里？', 'UP',
             (('看看他的电子桌面，听听这段新音乐', 'w'), ('回章节选择，再玩一遍自己最喜欢的回忆', 'h'))),
        ]),
        _slot(9, '音乐和动作合上的那一刻', '区分听配乐、留意朋友动作和记住手感。', [
            ('DEVO 在三人滑板开场响起', '开场三人滑板，DEVO 的《That’s Good》一起来。什么让你最想记住这段？', 'TRAILER MUSIC FULL',
             (('拍手声正好和三个人的动作对上', 'a'), ('不用停下来介绍，三个人一起出门就知道熟得很', 'r'), ('我可以跟着这一趟滑到底，感觉真在场', 'i'))),
            ('从房间电视机切到 Headbanging', '从房间翻出旧录像，画面切到甩头那段。你最喜欢这个转场的什么？', 'FULL INTERACT',
             (('好像真把一段旧录像放活了', 'a'), ('想起他们以前就能为小事玩出一整段', 'r'))),
            ('海岸段回想车子漂起来', '海岸公路那段从地面变成飘在半空。你回想起来最记得哪一点？', 'PC TRAILER FULL',
             (('一眨眼车子跟夜景都飘起来了', 'a'), ('三个人好像终于可以多待一会儿', 'r'), ('想知道最后怎么接回眼前的故事', 's'))),
        ]),
        _slot(10, '哪件旧东西最能帮你想起人', '比较物件收集、留住人际日常和画面细节。', [
            ('Headbanging 结束重新挂照片', '回到 Rockford 房间，把散着的相片挂回那条绳。你更爱这一步的哪点？', 'INTERACT ALTPLAY',
             (('喜欢找齐几张相片再放到一起', 'c'), ('看它们排开以后，能想起三个人以前什么样', 'r'))),
            ('回望 Cassandra 的窗帘和窗', 'Cassandra 房里，窗帘也有个很小的互动点。玩到这里你最留意什么？', 'INTERACT ALTPLAY',
             (('好奇那些很不起眼的东西会不会也能点', 'w'), ('从布置里看她平时在房间里都做什么', 'r'), ('很喜欢窗和墙一小片的颜色', 'a'))),
            ('在 Slater 房间重新翻到床上那盘带', 'Slater 房间里，床上那盒磁带终于可以拿了。你更记得哪种感觉？', 'INTERACT FULL',
             (('从他的唱片、吉他一路翻到这里，东西接起来了', 'p'), ('他把自己的音乐拿出来分享，这件事更打动我', 'r'))),
        ]),
        _slot(11, '最希望哪种回忆多停一下', '分辨安静相处、自己动手和对景物的关注。', [
            ('房间旧照引出两人拍照亭', '拍照亭那一段过后，你最会想起什么？', 'FULL INTERACT',
             (('相片按帧出来，好像真在翻一排旧照片', 'a'), ('两个人可以一块做傻样子那种放松', 'i'))),
            ('第一次沿林间小路走向 Ritz', '三个人从林间小路找到 Ritz。你玩这段最舍不得匆匆过去的是什么？', 'PUB FULL INTERACT',
             (('想跟着他们认一认这条陌生的路', 'w'), ('想留心第一眼看到那地方时，朋友们各是什么样', 'r'))),
            ('Starlight Video 看到一柜旧录像带', 'Starlight Video 里一整排 VHS 摆在面前。你最怀念哪种体验？', 'FULL INTERACT',
             (('在一架旧录像里慢慢挑一盒', 'c'), ('看这些旧包装和店里的布置', 'a'), ('帮 Slater 把几盒录像拿到柜台，做点小事', 'g'))),
        ]),
        _slot(12, '读完最后一晚想带走什么', '比较记着人物选择、收藏片段及重玩玩法。', [
            ('Stacey 解释自己的音乐与去纽约打算', 'Stacey 说想去纽约做音乐相关的工作。你想到她的歌单时，最在意什么？', 'PUB MUSIC FULL',
             (('她用歌怎么记住和朋友待过的日子', 'r'), ('她怎么把不同歌接进不同的场面', 'a'), ('听她说完以后想知道她最后会怎么告别', 's'))),
            ('派对之后再想起准备据点', '看过最后的聚会后，再想到之前刷门、搬沙发、扫叶子。什么留下的印象更深？', 'PUB ACH INTERACT FULL',
             (('三个人竟能把这些平常事记那么久', 'r'), ('自己把小事情一件件动手完成', 'g'), ('一段里换了好几种玩法，玩起来意外合拍', 'i'))),
            ('最终章音乐落下后从标题再决定', '最后一首歌听完了。下次你还想回来看哪一类片段？', 'PC PUB UP FULL',
             (('回到喜欢的歌对应的那章，单独再听一遍', 'a'), ('找还没翻过的卧室物件，把那些事连起来', 'c'), ('挑一个小游戏，再试一次自己的手感', 't'))),
        ]),
    ],
    notes=(
        '范围是 2026 年 5 月 7 日发布的 Steam Windows 版及免费更新。',
        '故事按原生章节顺序，实际取舍发生在可选互动顺序、停留、小游戏操作和章节回看。',
        '所有选项为原创简体表达，保留公开英文人名、章名和音乐名。',
    ),
)]
