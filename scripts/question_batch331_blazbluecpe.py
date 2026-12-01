"""Original Steam questionnaire for BlazBlue: Chronophantasma Extend."""

from question_authoring import SIGNALS


STEAM = 'https://store.steampowered.com/app/388750/BlazBlue_Chronophantasma_Extend/?l=schinese'
FEATURES = 'https://www.blazblue.jp/cp/mode_extend_ps.html'
STORY = 'https://www.blazblue.jp/cp/exmanual-ps4/game_mode/story.html'
MODE_MANUAL = ('https://dlassets-ssl.xboxlive.com/public/content/9687a97b-876c-417b-9de2-852159936ff7/'
               'GameManual/e7e39867-3f32-44ca-b494-e51544337d48/en-IN/gamemode/index.html')


def source(key, title, url, fact, limit, kind='developer'):
    return dict(id=f'BBCPEX_{key}', title=title, url=url, supports=[fact], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('STEAM', 'Arc System Works · Steam Windows 正式版', STEAM,
           '2016-03-02 Windows 正式发售；支持简繁中文字幕与界面，日语和英语配音，同屏玩家对战。',
           '官方 Steam 标题保留英文；可用中文通称《苍翼默示录：刻之幻影 扩展版》检索。', 'official_store'),
    source('CP', 'Steam PC 独有功能 · 旧 CP 平衡', STEAM,
           'PC 版有旧 Chronophantasma 平衡的 CP 开关，只在训练、V.S. 和联网玩家对战可用。CP 不可选 Celica 与 Λ-11-。',
           '不把切换旧 CP 当作另一个作品或套用其它模式；默认扩展模式可选两位。', 'official_store'),
    source('ROUTES', 'Arc System Works 扩展版说明 · 剧情与术语集', FEATURES,
           '主剧情含刻之幻影、六英雄、第七机关三编，另有 CT 和 CS 总集篇、莱琪老师以及随剧情丰富的术语集。',
           '只使用与 Steam 版交叉确认的共享内容；不采用主机独有选项。', 'official_product'),
    source('STORY', 'Arc System Works 扩展版手册 · 剧情操作', STORY,
           '剧情会随选择和对局结果有变化，可用对话回看、自动阅读、存载进度。',
           '只问共享的功能，不使用 PS4 按键、奖杯或剧情开放顺序。'),
    source('EXTEND', 'Arc System Works 官方公告归档 · 追加剧本', 'https://www.blazblue.jp/topics2015.html',
           '扩展版专写巴蕾特（Bullet）、九重（Kokonoe）、神乐（Kagura）三个故事。',
           '专指 Extend 追加故事，不当作 Centralfiction 或独立 DLC。'),
    source('HEART', 'Steam 扩展版本体 · Remix Heart 和新场景', STEAM,
           'Remix Heart 外传里有麻衣、卡纯、诺爱尔、椿及真琴；新增搞笑剧本。赛莉卡伴随新场景 Ishana。',
           '只用选到的本体内容，无外传漫画阅读要求；角色称呼可能随语言版本显示不同。', 'official_store'),
    source('DRILLS', 'Arc System Works 扩展版说明 · 教学与挑战', FEATURES,
           '有角色配音教学、按角色设计的挑战题、示范慢放与暂停，训练可改生命及 Heat 槽。',
           '仅游戏控制与菜单，无现实武术或伤害说明。', 'official_product'),
    source('TRAIN', 'Arc System Works 同版本手册 · 训练录像', MODE_MANUAL,
           '训练模式可以设定两个角色、改变训练状态和录放假人，支持当前录槽或随机已录槽。',
           '实际 PC 玩法由同版本游戏菜单、Steam 模式列表交叉核对，忽略主机按钮说明。'),
    source('PLAY', 'Arc System Works 扩展版说明 · 街机、对战与单人挑战', FEATURES,
           '街机按角色有各自结尾；V.S. 可本地或和 AI 对局，选背景及音乐；分数挑战选路线；深渊可随关卡深入。',
           '不要求某个不一定开放的街机关卡，不依赖网络成绩上传。', 'official_product'),
    source('ABYSS', 'Arc System Works 同版本手册 · 深渊菜单', MODE_MANUAL,
           '深渊可选已经开放的层数；有深度计和道具配置，特性道具最多装备三件。',
           '只用屏幕内物品、进度和普通深度，不调用其它世代的 Grim of Abyss。'),
    source('REPLAY', 'H2 Interactive 同版本手册 · 录像剧场',
           'https://www.h2int.com/games/bbcpex/ps4/en/game_mode/replay.html',
           '录像剧场可播放已录对局、暂停、加速、逐帧、切下一回合和查看输入。',
           '仅本人已存的可播对局，未假定能够上传、下载或保存所有模式。'),
    source('GALLERY', 'Arc System Works 同版本手册 · 画廊', MODE_MANUAL,
           '画廊可看剧情 CG、视频、配音和游戏物品；已开放的素材可浏览、放大。',
           '不要求其他购买内容。简中个别显示名称按本人界面。'),
    source('ROOM', 'Steam PC 规格及 PC 亲测 · 网络玩家房',
           'https://www.pcmrace.com/2016/04/11/blazblue-chronophantasma-extend-review/',
           'Steam PC 首手测试核实玩家房、单挑观战房、自由房与组队对战和装饰；官方 Steam 介绍可用墙物件和家具，能展开 Team Match。',
           '以过去已经入房的前提为准，不承诺现行联网可用或采用大型主机大厅。', 'firsthand'),
]


GROUPS = [
    ('长剧情从哪段看进去', '用已开放的剧情选择与复习入口看长期推进偏好。', [
        ('总集篇或本篇', '刚开剧情菜单，前两作的总集篇和刻之幻影本篇都在。你先看哪个？',
         [('看总集篇，想把前面的人和事捋清楚', 'navigation_information_review'), ('进本篇，想从这次的故事开始认识角色', 'i')], 'STEAM ROUTES'),
        ('六英雄还是第七机关', '六英雄篇和第七机关篇都已经能读。今天只读一段，你先选哪边？',
         [('读六英雄，想知道这段历史原来是怎么讲的', 'a'), ('读第七机关，想从现在这批人的视角看过去', 'i')], 'ROUTES'),
        ('读一段莱琪老师或接主线', '主线提到一个没听过的设定。你先补一段莱琪老师，还是继续读？',
         [('去听莱琪老师解释，看之前漏了什么', 'navigation_information_review'), ('往主线接着读，先看它在故事里怎么出现', 'i')], 'ROUTES STORY'),
    ]),
    ('挑扩展版新增的角色故事', '使用真实追加章节和阅读操作表达关注点。', [
        ('九重与巴蕾特', '追加故事里九重和巴蕾特都有单独一篇。现在你想先读谁？',
         [('九重，想知道她在第七机关那边在做什么', 'a'), ('巴蕾特，想知道主线以外她还有什么事', 'i')], 'EXTEND ROUTES'),
        ('神乐或 Remix Heart', '还有时间看一段。你选神乐的追加篇，还是麻衣和卡纯的《Remix Heart》？',
         [('神乐，想把主线里没交代的部分接起来', 'f'), ('Remix Heart，想看看这群人平时怎么相处', 's')], 'EXTEND HEART'),
        ('回看两句还是让剧情往前', '神乐追加篇里有两句对白没听清。你先打开回看，还是让这一幕接着走？',
         [('打开回看，想把刚才漏过去的两句补上', 'navigation_information_review'), ('先顺着往下看，想等这一幕结束再想', 'pace_flexible')], 'EXTEND STORY'),
    ]),
    ('PC 版旧 CP 与 Extend 怎么选', '结合 PC 实有的平衡开关和角色可用性。', [
        ('要用赛莉卡或回旧版手感', '在训练菜单里想试旧 CP，但今晚本来想练赛莉卡。你怎么选？',
         [('留在 Extend，今天就想把赛莉卡多练一会儿', 't'), ('去旧 CP，换个旧 CP 里能选的角色试试', 'i')], 'CP HEART'),
        ('本地对战 Λ-11-', '本地 V.S. 刚坐下来，选角色前你想用 Λ-11-，朋友想试旧 CP。你先提哪个？',
         [('提 Extend，先把 Λ-11- 那场打了', 'p'), ('提旧 CP，今天也想回头试试熟人的旧手感', 'i')], 'CP PLAY'),
        ('换旧平衡或固定条件', '拉格纳在训练里用得顺。下一轮，你是换旧 CP 作个对照，还是留在 Extend？',
         [('换旧 CP，看看同一个角色的节奏有何不同', 'creative_edit_trial'), ('留 Extend，想把刚才偶尔会断的接法练顺', 't')], 'CP ROUTES'),
    ]),
    ('把教学、挑战和训练排出先后', '以实际可用的教程、示范和设置为选择。', [
        ('角色课或自己的训练', '诺爱尔的角色教学能看，训练模式也能进。你想怎么开始学她？',
         [('开角色教学，先听她自己讲游戏里怎么用', 'navigation_information_review'), ('进训练，先试几个自己认得的动作找手感', 'i')], 'DRILLS HEART'),
        ('挑战示范慢放', '挑战模式里一题总接不上。你先放慢示范，还是先再来一轮？',
         [('慢放示范，看游戏提示是在第几拍出现的', 'navigation_information_review'), ('再试一轮，用自己刚刚记住的节奏去接', 't')], 'DRILLS'),
        ('Heat 槽固定或维持默认', '训练里想多试几次同样的 Heat 槽状态，你准备怎么设置？',
         [('改槽量，先把同一场景多做几次', 't'), ('留着默认设置，练练自己攒槽是什么节奏', 'p')], 'DRILLS TRAIN'),
    ]),
    ('怎样用训练录槽复现情况', '聚焦游戏的录制、观看与难度切换。', [
        ('固定一个录像或随机换', '训练假人的录槽里已经录了几段。接下来开固定一段，还是随机播放？',
         [('固定一段，想把刚才最不熟的地方多练几回', 't'), ('随机放，想练看到不同动作临时反应', 'i')], 'TRAIN'),
        ('两个角色和对练位置', '再开一轮训练，你是换自己练的角色，还是换对练角色？',
         [('换自己，想拿另一个角色做同样的练习', 'i'), ('换对面，想看看现用角色遇到谁会不顺手', 't')], 'TRAIN'),
        ('在录像剧场看输入', '一局已经保存，你想知道刚才哪一段没接上。去录像剧场怎么回看？',
         [('开按键显示暂停看，想把那一段看明白', 'game_recording'), ('让这回合完整播完，想先判断整体节奏', 'navigation_information_review')], 'REPLAY'),
    ]),
    ('在单人对局里挑今晚的目标', '使用街机、深渊和分数挑战的真实选择。', [
        ('街机角色结局或分数', '街机还有一位角色的结尾没看，分数挑战也想再跑一次。今晚你先开哪个？',
         [('街机，想跟那个角色把他的线看完', 'a'), ('分数挑战，想看同一路线能不能更稳一点', 't')], 'PLAY'),
        ('深渊已开放的下一档', '深渊新一层刚开放。你会先进去看看，还是把旧层再跑一趟？',
         [('进新层，想知道这里的要求会变多少', 'i'), ('留旧层，想用熟悉的几件道具打得顺一点', 'p')], 'ABYSS PLAY'),
        ('深渊第四件特性道具', '深渊三个特性道具栏都满了，又拿到一件。你怎么选？',
         [('换一件下来，想看这个新搭配有什么变化', 'creative_edit_trial'), ('保留这三件，它们已经用得挺顺', 'p')], 'ABYSS'),
    ]),
    ('与朋友选择对局与房间样式', '用本地可用功能与已经体验过的网络玩家房。', [
        ('Ishana 场景和对战音乐', '和朋友本地对战，选到 Ishana 了。你接下来想定什么？',
         [('挑首曲搭这个场景，想让这场有点自己的味道', 'creative_edit_trial'), ('沿用已有音乐，想先把这局打起来', 'pace_flexible')], 'PLAY HEART'),
        ('我的房间开打前', '以前在 Steam 的玩家房等朋友时，墙上和家具都能改。你当时更想做什么？',
         [('动动墙上的装饰，看搭起来顺不顺眼', 'creative_edit_trial'), ('先把朋友叫齐，等人都来了再一起看', 's')], 'STEAM ROOM'),
        ('人没到齐时安排本地轮流', '同屏 V.S. 已经坐好两个人，还有一位在等。第一局你打算怎么安排？',
         [('先常用角色打一局，再把位置让给下一位', 's'), ('这局让两位朋友先开，我在旁边看他们选的角色', 'c')], 'PLAY STEAM'),
    ]),
    ('在读过的内容里发现下一样要看什么', '让画廊、术语集和游戏内音画产生可比较的行动。', [
        ('画廊剧情图还是配音', '画廊里已经开了几张剧情图和一些语音。休息时你先点哪项？',
         [('翻剧情图，想把刚才读过的一幕看仔细', 'a'), ('听语音，想单听角色说话时的感觉', 'i')], 'GALLERY'),
        ('术语集里查地点或组织', '刚读到斑鸠，术语集里又多了些资料。你这次先查什么？',
         [('查斑鸠这座城，想弄清人物都往哪儿去', 'navigation_information_review'), ('翻组织那一栏，想知道这段是谁在牵头', 'a')], 'ROUTES ABYSS'),
        ('切换剧情配音', '简中文字幕已经选好，刚要重看一段。你是沿用日语，还是试试英语配音？',
         [('沿用日语，那几个角色的声音我听惯了', 'p'), ('换英语，想对比同一段说出来的语气', 'i')], 'STEAM STORY'),
    ]),
    ('回顾不同路线留下的画面', '根据真实章节经历回顾作品里的重点。', [
        ('总集篇与扩展篇', '已经补过前作总集篇，也看过九重的追加篇。哪段更想再看？',
         [('总集篇，想回去看看故事从哪里变了方向', 'navigation_information_review'), ('九重篇，想再看她面对别的角色时的选择', 'a')], 'EXTEND ROUTES'),
        ('校园外传与搞笑剧本', '《Remix Heart》和游戏里的搞笑剧本都看过，后来你更常想起哪边？',
         [('外传，想起麻衣和卡纯说话时的相处方式', 's'), ('搞笑剧本，喜欢正篇之外那种没想到的转折', 'i')], 'HEART'),
        ('信息从解释或剧情记住', '斑鸠以前发生的事，你是从莱琪老师的讲解记住，还是从剧情画面记住？',
         [('从讲解记住，几个世界设定一下就有联系了', 'navigation_information_review'), ('从画面记住，角色在那个场景里的样子更清楚', 'a')], 'ROUTES STORY'),
    ]),
    ('回想哪种单人练习让你愿意重开', '以可复现练习及正式挑战回顾成长感。', [
        ('挑战的一题与模拟一局', '挑战题终于做完，和训练假人随机出招时接得顺，哪件事你更难忘？',
         [('挑战题，反复练那一下最后终于做出来', 't'), ('随机训练，感觉原来能在没准备时也接上', 'i')], 'DRILLS TRAIN'),
        ('深渊配置和一条分数路线', '你配过一套深渊道具，也完整跑过分数挑战。哪件更像自己爱做的事？',
         [('配道具，总想看几个效果搭一块会怎样', 'creative_edit_trial'), ('跑分数，喜欢重复一条路线看记录变化', 't')], 'ABYSS PLAY'),
        ('街机与对战局的心情', '打出赛莉卡街机结尾和选她在本地 V.S. 打完一局，你更记得哪件？',
         [('街机，看到她的故事走到了一个落点', 'a'), ('本地，记得和朋友边打边喊再来一局', 's')], 'HEART PLAY STEAM'),
    ]),
    ('回想这次扩展版的新内容', '通过实装角色、舞台和分支留下个人记忆。', [
        ('赛莉卡和伊夏娜', '想起赛莉卡，你更先想到她本人，还是第一次进 Ishana 场景的画面？',
         [('想到角色，记得自己的第一印象慢慢变了', 'a'), ('想到场景，先记得那个舞台的样子和音乐', 'game_recording')], 'HEART PLAY'),
        ('Λ-11- 和旧 CP', '试过 Λ-11- 也回去玩过旧 CP。现在哪件事更像当年你愿意反复玩的？',
         [('试 Λ-11-，喜欢摸索自己以前没用过的手感', 'i'), ('回旧 CP，只想找回之前玩熟的那个版本', 'p')], 'CP STEAM'),
        ('画廊和追加篇里的一幕', '你回看过画廊的剧情图，也完整重读过一段追加篇。哪个更合你习惯？',
         [('看图，喜欢一眼回到那场戏最有印象的瞬间', 'a'), ('重读，想顺着对话把当时没留意的地方补上', 'f')], 'GALLERY EXTEND STORY'),
    ]),
    ('回忆一起玩时留下的是哪段', '使用曾经体验的同屏、已保存录像与网络组队。', [
        ('留下录像还是约下一局', '同屏有一场你们当时存了录像。过了一阵，最想做的是重看还是再约一场？',
         [('重看，想知道那一局为什么打得特别有意思', 'game_recording'), ('再约，记得最好玩的是我们当时一直聊', 's')], 'REPLAY PLAY STEAM'),
        ('玩家房装扮或组队经验', '以前在 Steam 玩家房里布置过装饰，也组过队。现在更容易想起哪一段？',
         [('房间，我记得和朋友一起换东西时的样子', 'creative_edit_trial'), ('组队，记得我们谁先上场是一起商量的', 's')], 'ROOM STEAM'),
        ('分享剧情或展示练习', '朋友问你为什么记得这版。你会讲麻衣她们的外传，还是放一场自己留好的录像？',
         [('讲外传，那个学校里的小故事最能说清我的兴趣', 'a'), ('放录像，我更想让他看看自己那时怎么在玩', 'game_recording')], 'HEART REPLAY'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'BBCPEXPC{number:02d}'
    variants = []
    for index, (key, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (number + index) % 2 == 0:
            options = options[::-1]
        variants.append(dict(id=f'{slot_id}.{key}', scene=label, text=prompt,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'BBCPEX_{ref}' for ref in references.split()], modes=[],
                             options=[dict(id=chr(65 + i), label=text, signal=SIGNALS.get(signal, signal))
                                      for i, (text, signal) in enumerate(options)], design_purpose=purpose,
                             interpretation_boundary='按本人玩过的 Steam Windows 扩展版及当时实际可用的房间、菜单、剧情回答。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(id='blazbluechronophantasmaextendpc', title='苍翼默示录：刻之幻影 扩展版', game_ids=['steam-388750'],
              scope='Arc System Works 2016 Steam Windows 正式扩展版，含本体同屏 V.S.、练习、剧情和已有记录，联机以亲历为前提。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
              player_trial='not_performed', status='released_exploratory',
              editorial_notes=['Steam 英文正名 BlazBlue: Chronophantasma Extend；《苍翼默示录：刻之幻影 扩展版》为同一条目的中文通用称呼。',
                               '旧 CP 平衡是 Steam 版独有菜单选项，只在训练、V.S. 和在线玩家对战可用。',
                               '六英雄、第七机关、三位角色的追加篇及 Remix Heart 都以本作在 PC 端的记录为准；不混用 Centralfiction。',
                               '12 道专属加 4 道跨游戏题，最多补问 2 道，每道专属题可换两次。'],
              modes=[dict(id='default', label='苍翼默示录：刻之幻影 扩展版 · Steam PC', initial_variants={})],
              slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)])]
