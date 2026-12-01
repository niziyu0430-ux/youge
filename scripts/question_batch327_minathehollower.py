"""Original native PC questionnaire for Mina the Hollower."""

from question_authoring import SIGNALS


STEAM = 'https://store.steampowered.com/app/1875580/Mina_the_Hollower/?l=schinese'
PATCH = 'https://www.yachtclubgames.com/blog/mina-the-hollower-update-notes/'
MANUAL = 'https://minathehollower.wiki.gg/wiki/Manual'
END = 'https://www.yachtclubgames.com/blog/mina-the-hollower-ending/'


def source(key, title, url, fact, limit, kind='developer'):
    return dict(id=f'MINA_{key}', title=title, url=url, supports=[fact], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('STEAM', 'Steam 简中本体 · 挖掘者米娜', STEAM,
           'Yacht Club Games 原生 Windows、macOS、Linux 单人完整版，官方简中名挖掘者米娜，简中界面与字幕。',
           'Steam部分时区为 5 月 28 日，开发者正式资料为 2026-05-29；不混试玩或 Shovel Knight。', 'official_store'),
    source('BURROW', 'Yacht Club Games · 挖掘、地图与像素画',
           'https://www.yachtclubgames.com/games/mina-the-hollower/',
           '米娜在诅咒岛屿可跳跃、钻过地面、找秘密、收集并装备护符；关卡互相连接。',
           '只问二维游戏地图与动作抉择，无现实破坏手法。', 'official_product'),
    source('LAB', '随游戏发布的手册 · Underlab',
           MANUAL, 'Underlab 可休整、检查点保存、回满物资、通过装备箱换护符；骨头可收存或用于升级。',
           '以开始使用后已开放的单人面板为准，不推断现实用途。', 'firsthand'),
    source('MAP', '随游戏发布的手册 · 海岛地图与增强图',
           MANUAL, '取得地图后会随探索填充，增强版可看每区收集统计；区域间可用已经解锁的游戏镜面或列车。',
           '不用外部地图，不给固定最短路线或特定存档的可用性承诺。', 'firsthand'),
    source('OSSEX', '正式 PC 实录 · Ossex 的收集物和公会',
           'https://www.youtube.com/watch?v=9gthTfqcPF0',
           '可在 Ossex 找护符、收藏鱼、钥匙、Underlab 设备和装备容量；城内有公会相关角色。',
           '只用画面和游戏搜集类别，不列攻略路径。', 'firsthand'),
    source('ECON', '开发者说明 · Bones、Bonestones 与等级',
           'https://www.youtube.com/watch?v=QQwJtK_ANL8',
           '开发者介绍 Bones 作为升级及商店资源，Bonestones 用来保存骨头。',
           '仅游戏内材料和预算。'),
    source('CAPPY', '开发者剧情说明 · Cappy 与 Ossex 居民', END,
           'Loner’s Landing 可多次跟 Cappy 说话并回应；Ossex 可帮助需要 Bones 的居民；南郊有 Rhene。',
           '不逐条透露全部完美结局条件，不把任何角色看法当作人格判断。'),
    source('REGIONS', '开发者剧情与更新 · 已实装地点', END,
           'Queensbury Crypt、Bone Beach、Sandfalls、Nox’s Bayou、Radiant Manor、Frozen Trainyard 是本体地点。',
           '去向按玩家已开启为前提，避免和时间或进度锁冲突。'),
    source('FISH', '1.0.6 正式说明 · 钓鱼与 Durwin', PATCH,
           '正式补丁可核实鱼类收集、Durwin 可授钓鱼纪念品以及不同区的钓鱼地点。',
           '只问已开放的虚构钓鱼菜单和图鉴，不给真实钓鱼手法。'),
    source('STORY', '开发者剧透说明 · 庄园晚宴和复查', END,
           'Radiant Manor 有 Lionel 的晚宴场景，可回 Underlab 看未被苛责结局进度的指示；游戏确实有这条隐藏结局。',
           '用实际看过的片段为前提，无需背诵结局条件。'),
    source('EXTRA', '1.0.6 正式补丁及本体手册 · 收藏与新周目', PATCH,
           '已实装多周目、修改选项、唱机与收藏；首次通关和新周目专属解锁规则分开。',
           '题面只假定玩家已看到自己能选的内容，不把秋季预告的便利选项当作现有。'),
    source('MUSIC', '官方原声与补丁 · Ossex 和 Spiral Summit',
           'https://www.youtube.com/watch?v=7EVHXQYSIlc',
           '官方专辑可核对 Central Ossex 的曲目与 Spiral Summit 曲 Rolling Steam，正式补丁确认 Phonograph。',
           '只使用本体能听到的音乐，不需要购买独立原声。', 'publisher_press'),
    source('OPTIONS', '本体手册 · 修改选项、筛选收藏与显示',
           MANUAL, '在存档/选项可使用已开放的 Modifiers，有筛选和收藏，部分影响壮举成就。',
           '不宣布所有选项通关前可用；保留个人设置偏好。', 'firsthand'),
]


GROUPS = [
    ('看见地面和地下的两条路', '用实际挖掘动作和虚构地形选择。', [
        ('地面可破土或保持原路线', '米娜走到一片能钻的软土。你想先钻过去看看，还是沿眼前已经认出的地面走？',
         [('钻过去，想知道这一块会通到哪儿', 'i'), ('走地面，先把眼前这段顺一点地走完', 'p')], 'STEAM BURROW'),
        ('冰地试新的跳法或先认路', 'Frozen Trainyard 的冰路你刚见到。下一趟会先试本体的钻地跳，还是从熟悉的地面绕一绕？',
         [('试钻地跳，想知道这次换动作会怎样', 'creative_edit_trial'), ('先绕，想先记清这片冰地的布局', 'navigation_information_review')], 'BURROW REGIONS'),
        ('海滩回旧路或找地面的标记', 'Bone Beach 开了一段没走过的地面。眼前既有熟悉的入口，也有一处能钻的地块。你先去哪？',
         [('进熟入口，想把上次没看全的一段走完', 'f'), ('看地块，想验证下面是不是真的藏了路', 'i')], 'BURROW REGIONS'),
    ]),
    ('离开 Ossex 后先走哪片区域', '在已打开区域和藏品改变之间取舍。', [
        ('Queensbury Crypt 还是去海滩看一眼', '墓穴和 Bone Beach 都已经能去。今天只走一处，是补墓穴的漏项，还是先看看海滩后面还藏了什么？',
         [('回墓穴，终于有时间把那几处补全', 'f'), ('去海滩，今天想多见一个新地方', 'i')], 'BURROW REGIONS MAP'),
        ('Sandfalls 新图或回沼泽', '离开 Ossex，Sandfalls 有一段刚看到，Nox’s Bayou 有处还没看完。你先去哪？',
         [('去 Sandfalls，想看看地形会怎么变', 'i'), ('回 Bayou，把上次断在那儿的路线接上', 'f')], 'REGIONS BURROW'),
        ('岛图先挑空白或回已有地区', '买到海岛地图后，第一次打开看到几处还空着。你会挑一边去填，还是回原来那块认认自己在哪儿？',
         [('去空白处，知道这儿没来过就想看看', 'i'), ('回熟地方，先把图上和走过的地形对起来', 'navigation_information_review')], 'MAP OSSEX'),
    ]),
    ('Underlab 这一站先办什么', '应用已核实的护符箱、收藏和游戏资源。', [
        ('护符箱或走出安全屋', '刚回 Underlab，护符箱里多了一件收藏。你会先在箱前换上看看，还是留着熟悉的一套接着走？',
         [('先换一个，想看看新护符在旧地图有什么变化', 'creative_edit_trial'), ('留原来的一套，想顺着熟悉的节奏继续', 'p')], 'LAB BURROW'),
        ('先休整还是查看保存的骨头', '在 Underlab 只停一小会儿。你会先把消耗品补起来，还是先看刚收存的骨头还剩多少？',
         [('先补用过的东西，想走出去时手上都有', 'f'), ('看骨头，想决定这一趟之后往哪项花', 'y')], 'LAB ECON'),
        ('新护符排序或查看增强地图', '下地前，护符箱和增强地图都能开。你会先选下一段要用的护符，还是先对着收藏统计定个去处？',
         [('选护符，想用这次设置试熟地图', 'creative_edit_trial'), ('看增强图，想知道哪个区域还缺收藏', 'management_status_review')], 'LAB MAP BURROW'),
    ]),
    ('拿着 Bones 在城里怎么留', '游戏材料用于升级、图和居民互动。', [
        ('先升级还是存成 Bonestone', '手里这批 Bones 可以升一级，也可以在 Underlab 收进 Bonestone。现在你选哪件？',
         [('先升一级，想试试眼下能看到的进展', 't'), ('先存着，想把骨头留给后来真正想要的东西', 'y')], 'LAB ECON'),
        ('增强地图和现阶段升级', 'Drillhardt 的增强地图已经能买。剩下的 Bones 只够一项，你会买图看收集，还是先在 Underlab 升级？',
         [('买地图，想把漏过的地点慢慢补回来', 'navigation_information_review'), ('先升级，想继续把眼前的章节走下去', 'f')], 'MAP LAB ECON OSSEX'),
        ('给 Ossex 居民或留着开一项升级', 'Ossex 有住民想要 Bones，你也够给自己补一个游戏升级。这次先怎么办？',
         [('先给住民，想看看这位角色后来怎样', 's'), ('先留给升级，想尽快把这趟的准备做完', 'f')], 'CAPPY ECON'),
    ]),
    ('碰见岛上角色先留一会儿吗', '用已证实的对话与故事节点。', [
        ('Loner’s Landing 继续聊还是先走', '在 Loner’s Landing，Cappy 还有话可以聊。你会再和他聊一次，还是先看看离岸后的第一段？',
         [('再聊，想多听听他在这里为什么等着', 'a'), ('先走，想早点看看岛上出来的第一个新地方', 'i')], 'CAPPY BURROW'),
        ('继续主路还是先看南郊的 Rhene', '你在 Ossex 南郊发现了 Rhene 这条支线。会先去看他，还是照本来计划继续走下一处？',
         [('看支线，想知道他和城里人的一些旧事', 'a'), ('继续原计划，想把这一趟的目标先做到', 'f')], 'CAPPY OSSEX'),
        ('庄园晚宴前看 Underlab 或向庄园走', 'Radiant Manor 的晚宴已经能去。你会先回 Underlab 看隐藏结局的指示，还是先赴晚宴看当场发展？',
         [('回 Underlab，想确定这个档做出的选择有没有留下变化', 'management_status_review'), ('先赴晚宴，想跟着眼前的故事直接看看', 'a')], 'STORY LAB'),
    ]),
    ('收藏要留给哪一趟', '使用已开放鱼类、地图统计和可选物件。', [
        ('返回 Durwin 或多看看钓鱼点', '从游戏水域找到了新鱼。你会先回去找 Durwin，还是再把这一处钓鱼点逛一圈？',
         [('去找 Durwin 聊聊鱼收藏', 'f'), ('再逛一圈，想看看不同位置还有没有变化', 'i')], 'FISH MAP'),
        ('钥匙选已看到的可选门或存一枚', '手里只有一枚游戏钥匙，眼前正好有间可选房。你会开它看看，还是留给后面已经记着的门？',
         [('开这里，想知道这扇门后是什么', 'i'), ('留着，早就想回另一处看一眼', 'y')], 'MAP OSSEX'),
        ('补地图收藏还是先看没到过的地方', '增强地图上 Ossex 还有一个收藏没记上。今天会先回城补它，还是接着去地图另一角？',
         [('先补城里这个，看到差最后一项就想弄完', 'f'), ('去另一角，先看看那边会给什么新东西', 'i')], 'MAP OSSEX BURROW'),
    ]),
    ('想回去时走哪种游戏入口', '按实际列车、唱机和 Underlab 可用地点选择。', [
        ('已开车站或沿旧路回去', 'Ossex 的车站已经开放。你回城时会用游戏列车，还是再走一遍以前认熟的地面？',
         [('坐列车，想直接回城做手边要做的事', 'pace_flexible'), ('走以前的路，想看看旧路有没有漏掉的东西', 'i')], 'MAP OSSEX CAPPY'),
        ('听唱机或再去一眼 Spiral Summit', '唱机已收录 Spiral Summit 的曲子。只有一会儿，你先点唱机，还是回地图去看这段场景？',
         [('听唱机，那首曲子一响就能想起来', 'a'), ('回原场景，想再听一次画面里的那首曲子', 'i')], 'MUSIC EXTRA MAP'),
        ('收藏一项修改还是照原设置重玩', '熟悉的修改选项可以收藏。你会先把试过的那项存到收藏，还是先保持原设置重玩一段？',
         [('先收藏，想下次一点开就找到它', 'y'), ('照原设置重玩，想记清现在的手感再动', 'r')], 'OPTIONS EXTRA'),
    ]),
    ('结尾后要继续旧档还是试另一种', '只在真实当前可用的多周目和游戏修改选择。', [
        ('第一次通关后开新周目或找旧收藏', '通关后，你已经看见新周目入口。今晚先开新周目，还是回旧档补增强地图空着的一格？',
         [('开新周目，想看看以前认熟的地方有什么变化', 'i'), ('补收藏，这张图快收全想先做完', 'f')], 'EXTRA MAP'),
        ('换一项修正或留当前一套', '你现在能选局内的修改选项，卡在同一段平台。你会暂时改一项，还是先换去别的地图看一会儿？',
         [('改一项，想知道少一点干扰能不能看清地形', 'pace_flexible'), ('先换地图，想给这一处留一个回来再看的理由', 'i')], 'OPTIONS BURROW'),
        ('最终关大图或回城和 NPC 聊', '最终关的图景已经见过，Ossex 又有一位你想回去聊的住民。今天会回城，还是再往结尾走一段？',
         [('回城，想看看我离开过之后他还会说什么', 'a'), ('再往结尾，已经走了这么久想把这段收起来', 'f')], 'EXTRA CAPPY OSSEX'),
    ]),
    ('最难忘的第一次挖掘', '回顾实际虚构动作和地图美术。', [
        ('第一次钻过土或第一次冰地跳', '第一次钻过软土、第一次用钻地跳过冰地的缺口，哪一次更容易让你想起米娜？',
         [('软土，没想到这画面底下居然还可以走', 'i'), ('冰地，终于认出了游戏这一段的节奏', 't')], 'BURROW REGIONS'),
        ('海滩第一次见秘密或庄园第一次露脸', '你去过 Bone Beach，也见过 Radiant Manor。哪处第一次出现的样子更想再看看？',
         [('海滩，好奇那片布景还能藏多少东西', 'i'), ('庄园，刚出现就记住了它的气氛', 'a')], 'REGIONS BURROW'),
        ('原海岛图着色或拿到增强图', '用过海岛地图，也开过增强地图。哪一次更记得自己为什么愿意再走一段？',
         [('普通地图，看空白一块块被填上比较有感觉', 'i'), ('增强地图，能知道还有哪些没搜完', 'f')], 'MAP OSSEX'),
    ]),
    ('Underlab 和 Ossex 留给你什么', '回顾已亲自使用的游戏家具、配装与城内故事。', [
        ('护符箱或和 Cappy 聊天', '你用过 Underlab 的护符箱，也回头和 Cappy 聊过。哪段让你后来更愿意再看看这座岛？',
         [('护符箱，新东西能让同一个地方换个感觉', 'creative_edit_trial'), ('Cappy，想知道这岛上的人各有怎样的故事', 'a')], 'LAB CAPPY BURROW'),
        ('存起骨头还是完成一次升级', '存成 Bonestone 和花 Bones 升级都做过。你回想起来，哪次更像自己平时玩米娜？',
         [('存起来，喜欢留着之后按需要决定', 'y'), ('升一级，想早点看见这趟有怎样的新进展', 't')], 'LAB ECON'),
        ('听 Ossex 音乐或看居民回应', '回到 Ossex 的音乐和住民的回应都耳熟。你更容易先想起哪一个？',
         [('音乐，那段一响就知道米娜去哪了', 'a'), ('住民，先想起自己当时决定怎么和他聊', 's')], 'MUSIC CAPPY OSSEX'),
    ]),
    ('重玩想留出给哪一个游戏目标', '用实装的收藏、谱曲和后段设置回顾。', [
        ('耐心找鱼或补区域的藏宝', '你补过鱼收藏，也试过按增强地图找漏项。哪一件让你即便打完主线还想再做？',
         [('收鱼，喜欢图鉴里多出一条自己没见过的', 'i'), ('补地图，差的几处最后拼成了完整的一片', 'f')], 'FISH MAP'),
        ('新周目变化或重回最早的城市', '你玩过新周目，也重新在原存档走过 Ossex。哪段更像想再玩的理由？',
         [('新周目，游戏能把熟悉的路变得陌生', 'i'), ('回 Ossex，喜欢沿自己认熟的样子走走', 'p')], 'EXTRA OSSEX'),
        ('去听收藏的曲目或继续找下个地方', '开过唱机选曲，也在地图上找到过一个新地点。下次进游戏，哪种记忆更想再找回来？',
         [('唱机，想在不用急着赶路时再听一遍', 'a'), ('新地点，比较喜欢第一次发现有什么', 'i')], 'MUSIC EXTRA MAP'),
    ]),
    ('结尾和角色你更记得哪头', '从已亲身经历的晚宴、选项或冒险叙事回顾。', [
        ('晚宴故事或 Underlab 留的结果', '玩到过 Radiant Manor 的晚宴，也先看过 Underlab 的指示。哪件事更容易让你想起这个结局？',
         [('记晚宴，那一刻真的在意米娜会听到什么', 'a'), ('记指示，后来才看出一路上的事有作用', 'management_status_review')], 'STORY LAB'),
        ('再看一处剧情或重开游戏做别的选择', '首轮结束后，你可以回忆南郊 Rhene 的事，也能重开另一条游戏路线。哪一件更有意思？',
         [('想 Rhene，记得那段小事让我重新留意城里人', 'a'), ('重开，想知道不按原来顺序会看到什么', 'i')], 'CAPPY EXTRA'),
        ('像素画面或复古配乐', '隔了一阵再想起《挖掘者米娜》，先想起来的是诅咒岛的像素画，还是在城镇听见的芯片音乐？',
         [('像素画，岛上各区换配色的感觉很鲜明', 'a'), ('音乐，旋律能让我想起一段自己走过的路', 'game_recording')], 'BURROW MUSIC STEAM'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'MINAPC{number:02d}'
    variants = []
    for index, (key, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (number + index) % 2 == 0:
            options = options[::-1]
        variants.append(dict(id=f'{slot_id}.{key}', scene=label, text=prompt,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'MINA_{ref}' for ref in references.split()], modes=[],
                             options=[dict(id=chr(65 + i), label=text, signal=SIGNALS.get(signal, signal))
                                      for i, (text, signal) in enumerate(options)], design_purpose=purpose,
                             interpretation_boundary='只回答本人在 Steam PC 完整版中实际走过的游戏地区、看过的界面或经历过的剧情。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(id='minathehollowerpc', title='挖掘者米娜', game_ids=['steam-1875580'],
              scope='Steam Windows/macOS/Linux 正式本体，限定游戏岛屿、卡通地形、收藏、Underlab 与玩家亲历的故事。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
              player_trial='not_performed', status='released_exploratory',
              editorial_notes=['Yacht Club Games 的 Mina the Hollower 原生 Steam 完整版，简中正式名《挖掘者米娜》。',
                               '确认 Underlab、Bones、岛图、唱机和游戏内季节场景；新周目或结局以本人已开启为前提。',
                               '只采用来源明确的游戏设置；无真实伤害、现实开挖或交通做法。',
                               '12 道专属加 4 道跨游戏题，最多补问 2 道，每道专属题可换两次。'],
              modes=[dict(id='default', label='挖掘者米娜 · Steam PC 原版', initial_variants={})],
              slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)])]
