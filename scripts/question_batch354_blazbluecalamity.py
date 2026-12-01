"""BlazBlue: Calamity Trigger on Steam, app 263300."""

from question_authoring import SIGNALS


STORE = 'https://store.steampowered.com/app/263300/BlazBlue_Calamity_Trigger/?l=schinese'
MANUAL = 'https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/263300/manuals/BBCT_manual_Steam.pdf?t=1667186402'
ROUTES = 'https://steamcommunity.com/sharedfiles/filedetails/?id=230281481'
STEAM_PC = 'https://www.youtube.com/watch?v=oPnpD8dRKPw'


def source(key, title, url, support, limits, kind='official_product'):
    return dict(id=f'BBCT_{key}', title=title, url=url, supports=[support], limits=limits,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('STORE', 'Steam · Calamity Trigger 初作', STORE,
           '2014 年 Windows 版，标明 Arcade、Versus、Score Attack、Training、Gallery 和独立人物 Story；含繁中界面/字幕与英日配音。',
           '简中商店有 318 条简中评测，原生游戏无简中；同系列后续 Steam App 各自独立。', 'official_store'),
    source('PC', 'RQ87 亲玩 · Steam 版街机模式的拉格纳',
           STEAM_PC, '2014 Steam 实录展示拉格纳街机流程和本作动画；作者注明由 GFWL 改为 Steam 时移除了原生联网游戏选项。',
           '只问单人/本地，Steam 远程同乐可与游戏自身联网功能区分。', 'firsthand'),
    source('TAO', 'Chests 亲玩 · Steam 版桃卡卡街机模式',
           'https://www.youtube.com/watch?v=PGP-6mlnhV0', 'Steam 原生街机路线可选桃卡卡，游戏有角色专属对话、结幕和胜利发言。',
           '玩家录制特意绕开额外首领；题面不写触发或结局解锁条件。', 'firsthand'),
    source('GAME', 'Steam 官方手册 · 街机、故事、对战、计分与练习', f'{MANUAL}#page=8',
           'Arcade 有固定的 CPU 场次和自己的故事片段；Story 看支线；Versus 可选场地和音乐；Score Attack 单人累计分数；Training 可选双方及设置。',
           '只用本体离线模式，避开后续的挑战、深渊、线上和重播菜单。'),
    source('CONTROLS', 'Steam 官方手册 · 选色、自动阅读、快进、重置', f'{MANUAL}#page=4',
           'PC 手册确认本机键盘与手柄、选色、练习重置初始位置，Story 可自动读、手动读、略过已读或揭隐文字。',
           '不指定设备型号、两人共键盘或按键步骤。'),
    source('GALLERY', 'Steam 官方手册 · 画廊及语言选项', f'{MANUAL}#page=9',
           'Gallery 能查看看过的影像和事件插画，并试听人物声音、音效与音乐；Options 可调显示及声音语言。',
           '画廊题以本人已看见的项目为准，不讲游戏音乐异常修正或付费插图。'),
    source('HUD', 'Steam 官方手册 · 角色量表和回合信息', f'{MANUAL}#page=9',
           '界面显示人物头像、时间、回合标记、分数、角色特有量表、屏障和 Heat 等。',
           '只问读屏与虚构特效偏好，不教现实格斗、招式顺序或压制方式。'),
    source('CAST', 'Steam 官方手册 · 初作角色背景与人偶', f'{MANUAL}#page=12',
           '在第十三阶层都市迦具土相遇的人物包括拉格纳、诺爱儿、雷琪儿、莱琪、桃卡卡；卡尔的人偶叫 Nirvana；白面与 ν-13 亦在初作。',
           '剧中普通形态为准，不把续作可选角色或强化版本当成同一条目。'),
    source('OST', 'Steam 官方手册 · 原声对照表', f'{MANUAL}#page=15',
           '原声列 Rebellion（拉格纳）、Bullet Dance（诺爱儿）、Queen of rose（雷琪儿）、Oriental Flower（莱琪）、Weak Executioner（莱琪与阿拉酷泥）。',
           '只用已出现的本体主题曲；不依赖补丁修复剧情模式的背景音乐。'),
    source('ROUTES', 'James Nguyen 亲玩 · Calamity Trigger 人物分支', ROUTES,
           '记录莱琪在卡尔和拉格纳之间、阿拉酷泥靠近苍时的分支、卡尔找琴恩或诺爱儿，以及狮子神万骸向莱琪告白的不同选法。',
           '题面中文是行动意图的概述；不引用完整台词、不询问怎么达成正确路线，也不借此补写续作情节。', 'firsthand'),
    source('PCTREE', 'Steam 初作玩家 · 诺爱儿、莱琪及卡尔支线',
           'https://steamcommunity.com/sharedfiles/filedetails/?id=366193927',
           'PC 玩家记录有些角色分支受其他角色结局及本局结果影响；卡尔和莱琪的故事与阿拉酷泥路线有交会。',
           '仅核对人物出现和路线取舍，不把有条件的分支写成所有玩家可立即访问。', 'firsthand'),
    source('END', 'Steam 初作玩家 · 真结局和进度点',
           'https://steamcommunity.com/app/263300/discussions/0/485623406937612206/',
           'Windows Steam 版有独立真结局；普通人物路线有多种分支，部分告终的局也可能提高完成比例。',
           '不要求刚好读到某固定百分比，不给解锁顺序。', 'firsthand'),
    source('CN', 'Steam 简中玩家 · 厄运扳机称呼',
           'https://steamcommunity.com/app/263300/reviews/?browsefilter=toprated&filterLanguage=schinese&l=tchinese',
           '初作 Steam 社区使用苍翼默示录厄运扳机，也可按 318 条简体中文评测核实对应玩家群。',
           '中文为通称；版本区分于《连续变换 扩展版》《刻之幻影 扩展版》和《神观之梦》。', 'firsthand'),
    source('SCENE', 'Calamity Trigger 亲玩 · 初作场地',
           'https://www.youtube.com/watch?v=d81PDCqHvMg',
           '初作实录的 01:39:31 标示 Orient Town、01:57:51 标示 Cathedral。Steam 手册确有场地选项。',
           '录像是主机原版。题面只采用已在 Steam 亲玩选到的本体场地，不据此借用主机菜单。', 'firsthand'),
]


GROUPS = [
    ('人物在故事里怎么选', '实际对话选择体现玩家愿意顺着哪种动机读下去。', [
        ('莱琪看到男孩和人偶', '莱琪看到卡尔和他的人偶。你先过去看看，还是接着找拉格纳？',
         [('过去看看，想先知道两个人怎么到这里的', 'r'), ('接着找拉格纳，眼下这条线索已经有眉目了', 'q')], 'ROUTES GAME CAST'),
        ('卡尔要找谁', '卡尔离开雷琪儿后，可以去找琴恩，也可以去找诺爱儿。你选谁？',
         [('去找琴恩，想知道他跟这件事有什么关系', 'i'), ('找诺爱儿，想先听她这边怎么说', 'r')], 'ROUTES PCTREE'),
        ('万骸告白时怎么说', '狮子神万骸想跟莱琪表白。你让他现在说出口，还是平静一点再说？',
         [('现在说，想看看这个人一激动会说出些什么', 'i'), ('等一下再说，想让莱琪把他的话听进去', 'r')], 'ROUTES CAST'),
    ]),
    ('读到另一个结局才回头吗', '对照故事界面已经开放的分支、存档及结尾。', [
        ('诺爱儿一条读完了', '诺爱儿篇出过一个结局。你读旧档试另一条，还是去看琴恩在同一城里做了什么？',
         [('试另一条，想知道自己先前那条少看了什么', 'i'), ('看琴恩，想把两个人各自看到的事接起来', 'r')], 'GAME ROUTES PCTREE'),
        ('回莱琪还是先读阿拉酷泥', '莱琪那条线记得差不多了，阿拉酷泥还没开读。你先补莱琪另一段，还是从他的角度看一遍？',
         [('先补莱琪，想把她的故事走完再换人', 'f'), ('先读阿拉酷泥，想知道莱琪为什么一直找他', 'r')], 'ROUTES PCTREE'),
        ('真结局亮起了', '人物菜单里真结局亮了，还有单人路线没补齐。你先看真结局，还是把正在看的角色读完？',
         [('先看真结局，想看前面绕着说的事怎么接上', 'q'), ('先读完旧路线，想把这个人的故事留下来', 'r')], 'END PCTREE'),
    ]),
    ('再读一段，用什么速度', '采用初作视觉小说的回看和阅读界面。', [
        ('雷琪儿的已读段落', '回到雷琪儿熟悉的对话，你跳过已读找下一次选择，还是留下来再听她说一遍？',
         [('跳到选择，想先看看上回没点的地方通向哪', 'i'), ('再听一遍，她说这几句时的语气我还想回味', 'r')], 'CONTROLS ROUTES'),
        ('到迦具土之后的阅读节奏', '第一次看拉格纳在迦具土的对话，你让台词自动走，还是在每句后自己点？',
         [('自动走，喜欢让一场对话连着说完', 'a'), ('自己点，有些名字没弄明白会先停一下', 'navigation_information_review')], 'CAST CONTROLS'),
        ('人物立绘遮了一块', '故事里你想看清背景。你先收起文字框看画面，还是等这段读完去画廊看插图？',
         [('先看背景，想看这一幕是怎么布置的', 'a'), ('读完再去画廊，我想慢一点把已看到的画面找齐', 'c')], 'GALLERY CONTROLS'),
    ]),
    ('短一点的街机，还是故事里展开', '区分初作独立的街机演出、分支故事和计分。', [
        ('桃卡卡的街机和故事', '今天只留一会儿给桃卡卡。进街机听她一路说话，还是接上故事存档？',
         [('进街机，想看碰上不同角色时她怎么开口', 'i'), ('接存档，想知道她上一回的选择还有什么后续', 'r')], 'TAO GAME'),
        ('拉格纳继续还是去计分', '拉格纳的街机结尾已经看过。你再走一回那条演出，还是去 Score Attack 留个自己的分数？',
         [('重看街机，想再听一下几个角色的开场', 'a'), ('去计分，想留下以后能拿来比较的成绩', 'game_recording')], 'PC GAME'),
        ('今晚听对白还是看短结算', '这次只够进一个模式。你看莱琪的个人故事接着说什么，还是打一轮计分看结算？',
         [('看莱琪，我想先知道她跟阿拉酷泥的事', 'r'), ('去计分，想做一件当场能看见结果的事', 'f')], 'GAME PCTREE CAST'),
    ]),
    ('练习里想保留哪项设置', '可重置起点、保留配置和选择练习人物。', [
        ('卡尔带着人偶进练习', '第一次选卡尔进练习，你留在这一场看他和人偶怎么同框，还是换回已经熟悉的人？',
         [('继续看卡尔，想先弄清人偶在画面里的感觉', 'i'), ('换熟人，想先用知道节奏的人认真打完一场', 't')], 'CAST GAME'),
        ('回起点或留原位置', '练习人物走到了画面边。你重置到最初的位置，还是留在这里看看镜头？',
         [('重置，想用和上一轮一样的位置做比较', 'game_recording'), ('留原地，想知道靠边时画面会留下多少空间', 'navigation_information_review')], 'CONTROLS GAME'),
        ('练习换自己还是换 CPU', '练了两轮诺爱儿。你换自己用的人，还是保持诺爱儿、换一个电脑对手？',
         [('换自己，想试一个之前一直没选过的角色', 'i'), ('留诺爱儿，想看看对面换人后读屏有什么不同', 't')], 'GAME CAST'),
    ]),
    ('单局想在哪看哪一幕', '对战设置以原版场景、选曲和内置配色为准。', [
        ('东方街或大教堂', '本地单局选场。你想去东方街（Orient Town），还是大教堂（Cathedral）？',
         [('东方街，想看看人站在迦具土的街上是什么样', 'w'), ('大教堂，喜欢那张图的颜色和背景', 'a')], 'SCENE GAME CAST'),
        ('选场地也能挑背景曲', '和朋友打一局前能选背景曲。你还用上把那首，还是挑一首初作里没认真听过的？',
         [('用原来的，想把熟悉的节奏接下去', 't'), ('换一首，想听这张图配另一段音乐是什么味道', 'a')], 'GAME OST STORE'),
        ('同人物的不同配色', '本地两个人都想选雷琪儿。你先商量各用哪种配色，还是自己换另一个人？',
         [('先分配色，想让两边的雷琪儿一眼能认开', 'creative_edit_trial'), ('我换人，想让这一局多一个没上场的角色', 'i')], 'CONTROLS GAME CAST'),
    ]),
    ('离开故事，画廊先翻哪栏', '官方确认的画廊项目及可再次观看的内容。', [
        ('人物插画与语音', '玩完莱琪一段，画廊里能看已收的插画，也能试听声音。你先打开哪边？',
         [('先看插画，想停下来看看剧情里没留意的表情', 'a'), ('先听声音，想再听莱琪怎么叫那些人', 'r')], 'GALLERY CAST'),
        ('回看片段或看静图', '想重温开场。你点画廊里的过场动画，还是先看已经打开的静画？',
         [('点动画，想再看几个人怎么一个接一个亮相', 'a'), ('看静画，我想把没仔细看的那几张认一遍', 'c')], 'GALLERY PC'),
        ('在拉格纳和诺爱儿的曲子里挑一首', '只放一首原版角色曲。你留拉格纳的 Rebellion，还是诺爱儿的 Bullet Dance？',
         [('Rebellion，一响就会想起拉格纳登场', 'r'), ('Bullet Dance，我更想留那段配着游戏画面的旋律', 'a')], 'OST GALLERY'),
    ]),
    ('开始前改一处设置', '在实际可选的 PC 菜单入口和训练结果之间取舍。', [
        ('调故事难度或照常重读', '剧情卡在一个回合。你去选项调整 CPU 难度，还是保持原来的设定再试？',
         [('先调难度，我想把这段故事先接上', 'pace_flexible'), ('保持原样，想在同样条件下多试一次', 't')], 'GAME'),
        ('动画和字幕先适应哪个', '准备读下一条线。你先换成繁中菜单读提示，还是保留英文，把时间用来接着看剧情？',
         [('切繁中，想先把游戏的词和提示看懂', 'navigation_information_review'), ('留英文，想趁记得上一幕把故事先接上', 'r')], 'STORE GALLERY'),
        ('键盘设定或用手柄', '第一次开 Steam 版练习，键盘和手柄都能用。你先调自己习惯的键位，还是用手柄默认设定直接进？',
         [('先调键位，我想按平时玩 PC 的习惯来', 'creative_edit_trial'), ('手柄直接进，想先感受这作的画面和节奏', 'i')], 'CONTROLS GAME'),
    ]),
    ('记住了谁的故事', '回想人物视角，尊重已体验的内容和当时感受。', [
        ('莱琪寻找的人或卡尔的人偶', '回想迦具土的故事，你先想到莱琪寻找阿拉酷泥，还是卡尔跟身边的人偶？',
         [('莱琪，最想知道旧识见面时还能不能认出彼此', 'r'), ('卡尔，最忘不了那个会跟着他的安静人偶', 'a')], 'CAST ROUTES PCTREE'),
        ('开头的死神与后来的真结局', '玩过真结局后，你先想起拉格纳刚到迦具土时的样子，还是最后几条线接到一起的时刻？',
         [('开头，记得那个当时还不怎么了解的人', 'r'), ('最后，喜欢看先前零散的片段拼起来', 'p')], 'CAST ROUTES END'),
        ('街机的笑话或一个走岔的选择', '桃卡卡最留在你脑子里的，是街机和别人的对话，还是故事里一不小心点出的另一段？',
         [('街机对白，一开口就知道只有她会那么讲', 'r'), ('另一个分支，没想到选一下真会跑到那里', 'i')], 'TAO GAME ROUTES'),
    ]),
    ('选一张只属于初作的图', '用已确定的角色与场景回想图像细节。', [
        ('卡尔带人偶或白面登场', '只留一张角色截图，你会留卡尔和人偶一起出现，还是白面第一次出现？',
         [('卡尔和人偶，想记住画面里总是两个人的感觉', 'r'), ('白面，那个一眼能认的轮廓最合我眼缘', 'a')], 'CAST PC'),
        ('东方街细节或大教堂的轮廓', '不看人物，你最先记起东方街的街景，还是大教堂的背景？',
         [('东方街，玩久了会记得里面像能拐进去的小路', 'w'), ('大教堂，更记得它跟人物放一起时的颜色', 'a')], 'SCENE GAME'),
        ('剧情画廊图还是两位不同配色的角色', '翻旧截图时，你多停一会儿的是画廊里的剧情图，还是本地对战时两人挑的配色？',
         [('剧情图，会记得那张图在故事哪一刻出现', 'r'), ('对战配色，记得当时两个人一起怎么搭出来', 'creative_edit_trial')], 'GALLERY CONTROLS'),
    ]),
    ('声画里更难忘的是什么', '原声、对局对白、画廊声音的个人偏好。', [
        ('雷琪儿曲或莱琪曲', '听到雷琪儿或莱琪的原版曲，你会先回想登场画面，还是顺着旋律把歌听完？',
         [('先想起登场，那段声音跟她出现时连在一起', 'r'), ('听完，喜欢抛开操作再听里面的小变化', 'a')], 'OST GAME'),
        ('角色初见的语气或一首对局音乐', '莱琪和阿拉酷泥同场，你记得他们见面说了什么，还是那首 Weak Executioner？',
         [('对白，想得起两个人认出对方时怎样开口', 'r'), ('那首曲，声音一响就能把画面带回来', 'a')], 'OST PCTREE GAME'),
        ('英日声音和繁中提示', '刚开始读剧情时，哪件事更容易让你留下来？几位角色一听就认得，还是繁中字幕让关系好跟了？',
         [('先认得声音，知道是谁开口我就愿意听他讲完', 'a'), ('字幕好跟，我想先看懂他们怎么扯到一起', 'navigation_information_review')], 'STORE GALLERY'),
    ]),
    ('这次进步让你记住什么', '以本人对练习、回合或记录的真实体验回忆。', [
        ('计分刷新或故事多开一线', '玩到后来，你更容易记起计分刷过一次纪录，还是同一角色又多看了一个结局？',
         [('刷纪录，记得上回差一点这次终于超过了', 'game_recording'), ('新结局，记得那个选项点下去后完全变了', 'i')], 'GAME END'),
        ('人物量表或回合标记', '这作的界面第一次看顺，你是先认准自己那格特殊量表，还是终于能把时间和回合格一起看清？',
         [('特殊量表，算是慢慢认熟了自己常用的人', 't'), ('时间和回合，终于知道屏幕每个提示在说什么', 'navigation_information_review')], 'HUD CAST'),
        ('练习人偶或本地换色', '最想留一个当时的瞬间，你挑练习里第一次看明白卡尔和人偶，还是朋友看一眼就认出你选的配色？',
         [('卡尔和人偶，记得本来眼花后来突然看懂了', 't'), ('朋友认配色，喜欢一起玩几次就知道对方爱选什么', 'o')], 'CAST CONTROLS GAME'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'BBCTPC{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (number + index) % 2 == 0:
            options = options[::-1]
        variants.append(dict(id=f'{slot_id}.{suffix}', scene=label, text=prompt,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'BBCT_{ref}' for ref in references.split()], modes=[],
                             options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                                      for i, (option, signal) in enumerate(options)], design_purpose=purpose,
                             interpretation_boundary='以本人玩过的 Windows Steam Calamity Trigger 初作场景为准。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(id='blazbluecalamitypc', title='苍翼默示录：厄运扳机', game_ids=['steam-263300'],
              scope='Windows Steam 初作人物故事、街机、画廊、计分、练习、本地对战及设置。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
              player_trial='not_performed', status='released_exploratory',
              editorial_notes=['原名 BlazBlue: Calamity Trigger，中文玩家也叫灾厄触发、厄运扳机。Steam 支持繁中界面、字幕，简中评测约 318 篇。',
                               '只取 Steam 初作，排除早期 GFWL 网络模式、PSP 商店与续作的剧情回顾、在线、挑战。',
                               '每次 12 道专属和 4 道通用，最多再答两道；每个专属位置两个替换。'],
              modes=[dict(id='default', label='苍翼默示录：厄运扳机 · Steam 原版', initial_variants={})],
              slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)])]
