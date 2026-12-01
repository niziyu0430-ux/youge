"""Original Steam PC questionnaire for Touhou Danmaku Kagura Phantasia Lost."""

from question_authoring import SIGNALS


STEAM = 'https://store.steampowered.com/app/2190220/Touhou_Danmaku_Kagura_Phantasia_Lost/?l=schinese'
ANNIVERSARY = 'https://www.danmaku.jp/7C4G9bMLsAvpbzvhiz5QM3/'


def source(key, title, url, fact, limit, kind='developer'):
    return dict(id=f'DANKAGU_{key}', title=title, url=url, supports=[fact], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('STEAM', 'Steam 简中本体 · 失落幻想', STEAM,
           'Alliance Arts、UnknownX 的 Windows 单机本体有剧情模式、自由模式、神乐场景、弹幕场景和收集御魂卡。',
           '只用本体和已发布免费功能；同名手机旧作、主机触屏和独立付费曲包在题面范围外。', 'official_store'),
    source('CN', 'Unknown X 中文官网 · 玩法、平台与世界观', 'https://www.danmaku.jp/cn/',
           '官方简中名东方弹幕神乐 失落幻想。灵梦为了复兴满目疮痍的幻想乡出发，神乐节奏连击，弹幕关按条件通关。',
           '以 Steam 产品信息为准，不使用官网里其它平台的控制方案。', 'official_product'),
    source('MUSIC', 'Unknown X 11 月官方简中本体曲目表', 'https://www.danmaku.jp/6wxwKaqzFZzxkfBiOfbGXm/',
           '列明本体 68 首，包括待宵夜虫、机关人偶、Bad Apple!! feat. nomico、LOSTPHANTASIA、原曲与改编对。',
           '本体曲仍按玩家已经解锁为前提；官网另列追加曲，题面未使用。', 'official_product'),
    source('KEYS', 'Unknown X v1.9.1 · Steam 神乐的 4 键与 6 键',
           'https://www.danmaku.jp/2hYo2FBJI6izmH7zChvySp/',
           '神乐场景原本按难度分配键数，2025-06-26 正式更新后任意歌曲难度可选 4 KEY 或 6 KEY。',
           '自由选键数只问更新后，不推给弹幕场景。'),
    source('SETTINGS', 'Steam 游戏介绍 · 神乐显示设置', STEAM,
           '可以改音符速度、连击数字位置和音符样式。',
           '是画面和个人阅读选项，未把它描述为原曲变速。', 'official_store'),
    source('SEARCH', 'Unknown X Steam v1.0.2 · 搜索和选曲预览',
           'https://steamcommunity.com/games/2190220/announcements/detail/7083669017338122371',
           '自由模式可按艺人名找歌；队伍界面可按技能找御魂卡；选曲支持歌段预听。',
           '只问已开放菜单；不依赖外部曲库或分享链接。'),
    source('SPEED', 'Unknown X Steam v1.0.3 · 自动音符速度',
           'https://store.steampowered.com/news/posts/?enddate=1709276735&feed=steam_community_announcements',
           'Steam v1.0.3 正式实装自动调整音符速度的 Auto 档。',
           '音符移动速度有视觉作用，没改变歌曲的实时时长。'),
    source('FAVORITE', 'Unknown X 二周年免费更新 · 收藏与曲目文件夹', ANNIVERSARY,
           '自由模式选曲页可看和更换最喜欢的角色与御魂卡；有本体曲目文件夹及原曲等标记。',
           '需 2026-02-08 后正式游戏菜单；与同公告的收费曲包分开。'),
    source('RECORDS', 'Unknown X 二周年免费更新 · 游玩记录', ANNIVERSARY,
           '画廊的游玩记录可切换 4 键和 6 键成绩，可换魔理沙、蕾米莉亚主题的背景皮肤。',
           '记录以玩家已经见过的键数和皮肤为前提。'),
    source('SYNC', 'Unknown X 二周年免费更新 · 同步开关', ANNIVERSARY,
           '游戏设置新增 Music Sync 开关，应对特定环境下曲子和音符逐渐不同步。',
           '只讨论已有游戏设置，不承诺开关能改善所有设备。'),
    source('EARLY', 'Steam 版首章游玩实录 · 神社与魔法森林',
           'https://www.youtube.com/watch?v=4o1feNGnMmE',
           '6:32 LOSTPHANTASIA 教学，20:44 神社 Bad Apple!!，28:31 神社同曲弹幕，54:32 魔法森林机关人偶，1:01:50 待宵夜虫。',
           '时间是录像定位点；可选关和模式按已开放或亲历为前提。', 'firsthand'),
    source('LAKE', 'Steam 版游玩实录 · 雾之湖和红魔馆',
           'https://www.youtube.com/watch?v=y6951gFREfA',
           '实录展示雾之湖、红魔馆及章节回看；不同地点有神乐、弹幕和复兴剧情。',
           '只用已经出现的章节与回看，不指定地图解锁顺序。', 'firsthand'),
    source('CARDS', 'Steam 成就界面与玩家手记 · 御魂卡和复兴',
           'https://steamcommunity.com/sharedfiles/filedetails/?id=3528266165',
           '原生 Steam 的玩家截图核对卡片收藏、各地点祈祷复兴、以 Re:Unknown X 相关成绩达成的本体成就。',
           '按该页面的本体成就截图与游戏界面核对，不复用攻略原文，不采用加购跳过解锁。', 'firsthand'),
    source('MOBILE', 'Unknown X 续作说明 · 原手机版本与新作', 'https://danmaku.jp/7uG6O9dYTK9NaNuSAa1Yi1/',
           '开发者把手机停服后新制的 Phantasia Lost 说明为后继作品。',
           '保留完整副标题，手机时期活动和进度在本题包范围外。'),
]


GROUPS = [
    ('在幻想乡地图选下一站', '观察选场景时偏好接续熟悉目标还是探索。', [
        ('博丽神社和待恢复地点', '博丽神社已经复兴，地图上也有新去处。你先做什么？',
         [('留在神社，把刚才没打好的谱再打一遍', 'f'), ('去新地点，看看那里的故事和曲子', 'i')], 'EARLY CN'),
        ('雾之湖或红魔馆', '雾之湖和红魔馆都已经能进。今晚只打一个地点，你去哪？',
         [('雾之湖，先接回自己熟悉的那条线', 'p'), ('红魔馆，想先看看另一个地方发生了什么', 'i')], 'LAKE CN'),
        ('魔法森林的复兴', '在魔法森林打完《待宵夜虫》，你还有时间看一段剧情或再打一关。先做什么？',
         [('先看刚开放的剧情，想知道森林还缺什么', 'a'), ('先打《机关人偶》，换一首曲子继续玩', 'i')], 'EARLY MUSIC'),
    ]),
    ('熟悉曲子的神乐键数和难度', '在同一首曲子上记录玩家愿意换多少条件。', [
        ('Bad Apple 的键数', '《Bad Apple!!》的 4 键已经熟了。再来一遍，你怎么选？',
         [('还打 4 键，把最容易断的地方打顺', 't'), ('换 6 键，看看熟歌换一套手感是什么样', 'i')], 'KEYS MUSIC'),
        ('同一难度换键位', '《待宵夜虫》已经能用 6 键打过。下次玩，你准备怎么选谱？',
         [('难度不动，试试同难度的 4 键谱', 'creative_edit_trial'), ('保留 6 键，把难度提一档', 't')], 'KEYS MUSIC'),
        ('主题曲的新谱', '《LOSTPHANTASIA》教学已经过去了。回自由模式打它，你想怎么开第一把？',
         [('用认得的键数，把以前记住的节奏打回来', 'p'), ('挑没打过的难度，从头看看谱怎么编', 'i')], 'EARLY MUSIC KEYS'),
    ]),
    ('弹幕关里的注意力分配', '理解任务目标、节奏与中央角色画面的取舍。', [
        ('神社 Resonance 弹幕关', '神社的《Resonance》弹幕关还差一个条件。你是先回去看条件，还是再试一次？',
         [('确认自己差的是哪一项，再开一把', 'navigation_information_review'), ('再玩一次，试着适应中间画面和两侧音符', 'i')], 'EARLY CN'),
        ('机关人偶的两种关', '《机关人偶》的神乐和弹幕关都看见了，你打算先玩哪种？',
         [('神乐，先把人偶曲的连击打顺', 't'), ('弹幕，想试同一首曲子的另一种玩法', 'i')], 'EARLY MUSIC'),
        ('红魔馆切换模式', '红魔馆的弹幕关打得有点乱。你准备怎么接着玩？',
         [('再打一遍，只留意自己最容易慌的地方', 't'), ('先打一局已解锁的神乐，找回节奏再回来', 'pace_flexible')], 'LAKE CN STEAM'),
    ]),
    ('调整谱面阅读的游戏设置', '只询问玩家想优先处理的屏幕信息。', [
        ('连击数字挡注意力', '打神乐时老被连击数字分心。下一首开打前，你先改哪儿？',
         [('换连击数字的位置，让眼睛回到轨道', 'management_status_review'), ('换音符样式，让需要按的音符更容易认', 'creative_edit_trial')], 'SETTINGS'),
        ('自动和手动下落', '连换几首歌后，音符下落还是看不顺。你打算怎么试设置？',
         [('开音符自动速度，连着打两首看看', 'pace_flexible'), ('挑一首熟歌，把手动速度一点点调成习惯的', 't')], 'SPEED SETTINGS'),
        ('声音和谱过一会儿就错开', '同一首歌打到后半段，声音和音符开始错开。你下一步做什么？',
         [('去设置里换上 Music Sync，再打一遍同一首', 'creative_edit_trial'), ('先换一首已经熟的曲，看看是否每首都会这样', 'navigation_information_review')], 'SYNC MUSIC'),
    ]),
    ('为剧情关选熟牌或有用的牌', '围绕实际卡片技能说明、收藏和队伍用途。', [
        ('任务适合查卡', '剧情关提示还差条件。打开御魂卡队伍页，你先看什么？',
         [('按技能查牌，看看哪一张和这关有关', 'management_status_review'), ('看看原来的牌，想把那套先用熟', 'p')], 'SEARCH CN CARDS'),
        ('剧情拿到一张新卡', '剧情刚给了一张御魂卡。你接下来先看卡的哪一面？',
         [('看插画和角色，想弄清这张牌在画谁', 'a'), ('找技能说明，看看要不要把它换进队伍', 'navigation_information_review')], 'STEAM SEARCH CARDS'),
        ('未收齐御魂卡', '御魂卡还缺一些，剧情也还有新关。你今晚准备先做哪件事？',
         [('回去看收藏漏了什么，想补上已经能拿的卡', 'f'), ('先玩新关，遇到新卡就自然收下来', 'i')], 'CARDS STEAM'),
    ]),
    ('从自由模式曲库里挑歌', '在选曲屏上区分熟歌、听样和定向寻找。', [
        ('本体文件夹', '自由模式只想玩本体曲。进了曲库，你怎么挑第一首？',
         [('打开本体曲目文件夹，翻一翻没怎么玩的歌', 'i'), ('认准《Night of Knights》，直接打一遍熟歌', 'p')], 'FAVORITE MUSIC'),
        ('歌段预听', '选曲时听到《丛云蔽月风拂花》的试听。旁边还有几首没打过，你接下来怎么选？',
         [('点这首，先打一遍刚听到的旋律', 'a'), ('再试听两首，想挑一首今天听着最顺耳的', 'navigation_information_review')], 'SEARCH MUSIC'),
        ('按作曲团队搜索', '《机关人偶》打得很过瘾。下首曲想找同一团队，还是按原曲标记挑？',
         [('搜 SOUND HOLIC，想找同一团队的风格', 'p'), ('从原曲标记挑，想听听还有哪些没听过', 'i')], 'SEARCH FAVORITE MUSIC'),
    ]),
    ('定制界面里要留下哪种游玩痕迹', '以实装 UI 的角色、卡面和记录皮肤呈现取舍。', [
        ('给自由模式换角色或卡面', '自由模式选曲页可以直接换最喜欢的角色和御魂卡。你想先动哪一个？',
         [('换角色，好久没看到自己喜欢的立绘了', 'a'), ('换御魂卡，想在选曲时看到刚收藏的那张', 'creative_edit_trial')], 'FAVORITE STEAM'),
        ('给游玩记录换背景', '游玩记录里有魔理沙和蕾米莉亚主题皮肤。你先试一个，还是先看自己打过的曲？',
         [('先换皮肤，看看记录页配哪一种好看', 'creative_edit_trial'), ('先看记录，想找出最近最常玩的谱', 'game_recording')], 'RECORDS'),
        ('双键数留记录', '画廊的游玩记录能换成 4 键或 6 键。打开它，你先去哪一栏？',
         [('看常打的键数，想知道练了一阵有没有进步', 't'), ('看少打的键数，找一首下次想去补的曲子', 'i')], 'KEYS RECORDS'),
    ]),
    ('一把结束后是再练还是继续展开', '用可实玩的下一步承载玩家的短期目标。', [
        ('差点连到底的鬼畜妹', '《最终鬼畜妹芙兰朵露・Ｓ》就差最后一段不断连。今晚还够打一首，你怎么选？',
         [('同一首同一谱，想把刚才断掉的收好', 't'), ('改打《U.N.OWEN就是她吗？》，听听它的原曲', 'i')], 'MUSIC STEAM'),
        ('原曲和演唱版', '刚打完《幽灵乐团》原曲。你想再刷这张谱，还是打源自同一旋律的《Live or Alive!》？',
         [('再刷原曲，刚才还有几处听懂了却没按准', 't'), ('试演唱版，想听三姐妹怎么把那段唱进去', 'i')], 'MUSIC STEAM'),
        ('神社修完后的空档', '神社的复兴剧情刚结束。现在你先开一首喜欢的曲，还是继续去幻想乡下一站？',
         [('进自由模式打熟曲，想把这段先收个尾', 'f'), ('往地图接着走，想看看别处变成了什么样', 'i')], 'EARLY CN STEAM'),
    ]),
    ('回忆幻想乡复兴过程中留下的一幕', '用已有剧情和具体关卡回顾个人重视的体验。', [
        ('灵梦开场和复兴完成', '灵梦面对荒掉的幻想乡，和博丽神社复兴那一幕，哪段你更常想起？',
         [('开场，更想知道她为什么被这样看待', 'a'), ('神社复兴，打过几关之后看到它回来很踏实', 'f')], 'EARLY CN STEAM'),
        ('魔法森林角色或风格', '回想魔法森林，你先想起结尾的角色对话，还是《待宵夜虫》那关？',
         [('角色对话，那地方像真的有人在过日子', 'a'), ('待宵夜虫，脑子里先出来的是手上那段节奏', 'game_recording')], 'EARLY MUSIC'),
        ('雾之湖还是红魔馆', '雾之湖和红魔馆你都复兴过。后来想回去的地方是哪一个？',
         [('雾之湖，比较想再看看那一区的角色和场景', 'a'), ('红魔馆，还惦记那段谱有没有打得更顺的空间', 't')], 'LAKE CARDS'),
    ]),
    ('回想第一次玩明白的节奏体验', '看玩家实际体会到的熟练、变化或感受。', [
        ('教学主题曲或第一首熟歌', '第一次把《LOSTPHANTASIA》教学打完，和之后打顺《Bad Apple!!》，哪个更难忘？',
         [('教学，记得我终于跟上它的节奏', 't'), ('Bad Apple!!，听过那么多次，自己敲出来的感觉不一样', 'a')], 'EARLY MUSIC'),
        ('机关人偶的神乐和弹幕', '《机关人偶》的两种关你都玩过。后来回想它时，先冒出来的是哪一种？',
         [('神乐，记得有一段总算没断连', 't'), ('弹幕，记得同一首歌里还得看中间画面', 'i')], 'EARLY MUSIC'),
        ('看过原曲或重新认识改编', '打过《最终鬼畜妹》也打过《U.N.OWEN就是她吗？》。哪一张谱更让你想再玩？',
         [('改编，想再摸清它把熟旋律变成了什么节奏', 'i'), ('原曲，喜欢这段旋律原本的样子', 'a')], 'MUSIC STEAM'),
    ]),
    ('回想卡片和游玩记录里留过什么', '了解个人选择的纪念方式和可见目标。', [
        ('收藏里的卡和记录', '收藏页里添了一张很喜欢的御魂卡，游玩记录里也添了一次高分。哪一件你更想回头看？',
         [('御魂卡，想再看看那张画里的角色', 'a'), ('高分，记得那一遍打得比之前稳', 't')], 'STEAM RECORDS'),
        ('四键和六键的旧时光', '你看过同一首歌在 4 键和 6 键里的分数。哪种成绩最容易勾起当时的记忆？',
         [('4 键，记得我先把这首歌打熟是怎样的', 'p'), ('6 键，记得那次真把陌生的谱接下来了', 't')], 'KEYS RECORDS'),
        ('换喜欢的角色或用出卡技能', '换上喜欢的角色，和给剧情关挑到好用的卡，这两件里哪一件更像你自己会在意的？',
         [('角色，看到选曲时那张立绘我心情就好', 'a'), ('卡技能，读完说明试一把就知道有没有用', 'management_status_review')], 'FAVORITE SEARCH CARDS'),
    ]),
    ('回顾哪些内容让你再次打开游戏', '围绕已有曲库、收集和实际剧情复玩理由。', [
        ('重看灵梦还是练 Re:Unknown X', '下次再打开游戏，你更想回想灵梦的复兴剧情，还是重打一遍《Re:Unknown X》？',
         [('回想故事，想看看前面漏过的角色反应', 'a'), ('重打这首，想再走一遍熟悉但并不好按的谱', 't')], 'CN MUSIC CARDS'),
        ('题材与歌曲跨度', '《琪露诺的完美算数教室》和《哈德曼的妖怪少女》原曲你都打过。回自由模式，你习惯先找哪类曲？',
         [('找有熟悉角色和唱词的改编，再听一次', 'a'), ('找几首带原曲标记的谱，听以前没留意的旋律', 'i')], 'MUSIC FAVORITE'),
        ('故事回看到选歌', '试过从剧情回看到红魔馆，也打过自由模式的本体曲。过段时间你通常会从哪边回来？',
         [('从那段剧情回来看，想重新想起故事走到哪', 'a'), ('直接打开本体曲目文件夹，先打一首想念的歌', 'pace_flexible')], 'LAKE FAVORITE STEAM'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'DANKAGUPC{number:02d}'
    variants = []
    for index, (key, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (number + index) % 2 == 0:
            options = options[::-1]
        variants.append(dict(id=f'{slot_id}.{key}', scene=label, text=prompt,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'DANKAGU_{ref}' for ref in references.split()], modes=[],
                             options=[dict(id=chr(65 + i), label=text, signal=SIGNALS.get(signal, signal))
                                      for i, (text, signal) in enumerate(options)], design_purpose=purpose,
                             interpretation_boundary='按本人在 Steam PC 本体解锁并体验过的关卡、曲目或界面回答。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(id='danmakukaguraphantasialostpc', title='东方弹幕神乐 失落幻想', game_ids=['steam-2190220'],
              scope='Steam 原生 Windows 单人正式本体，含已实装免费系统更新，限定游戏可见的音乐、剧情和收藏界面。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
              player_trial='not_performed', status='released_exploratory',
              editorial_notes=['官方简中名《东方弹幕神乐 失落幻想》，PC 后继作于 2024 年 2 月正式发售。',
                               '四键六键自由切换来自 2025 年 1.9.1；选曲收藏、游玩记录皮肤及音乐同步来自 2026 年二周年免费更新。',
                               '题面以本体曲目和已开启功能为前提，未采用手游、付费解锁、联网对战、曲谱编辑或主机触屏。',
                               '12 道专属加 4 道跨游戏题，最多补问 2 道，每道专属题可换两次。'],
              modes=[dict(id='default', label='东方弹幕神乐 失落幻想 · Steam 本体', initial_variants={})],
              slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)])]
