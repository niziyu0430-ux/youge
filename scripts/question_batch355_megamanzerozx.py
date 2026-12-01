"""Mega Man Zero/ZX Legacy Collection on Steam, app 999020."""

from question_authoring import SIGNALS


STEAM = 'https://store.steampowered.com/app/999020/Mega_Man_ZeroZX_Legacy_Collection/?l=schinese'
NEWS = 'https://news.capcomusa.com/lets/browse'
FAQ = 'https://steamcommunity.com/sharedfiles/filedetails/?id=2721975855'


def source(key, title, url, fact, limit, kind='official_product'):
    return dict(id=f'MMZZX_{key}', title=title, url=url, supports=[fact], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('STORE', 'Steam · Mega Man Zero/ZX Legacy Collection', STEAM,
           '2020 原生 PC 合集含 Mega Man Zero 1–4、ZX 与 ZX Advent，内置辅助、画廊、音乐、Z Chaser、同屏战与统计。',
           '简繁中均支持合集界面，商店未列中文配音和字幕。简中约 308 篇评价；不默认六款原版剧情均翻译。', 'official_store'),
    source('RELEASE', 'Capcom · Steam 合集发售功能说明',
           f'{NEWS}/mission-start-mega-man-zero-zx-legacy-collection-is-out-now',
           '六作都有可分别设置的 Casual Scenario 和 Save-Assist。支持像素、平滑和 CRT 滤镜、ZX 双屏布局、画廊和音乐、国际版本及本地 Z Chaser。',
           '合集统一功能不等于各子作有相同地图或库存，题面不依赖线上榜。'),
    source('EXTRA', 'Capcom · ZZ Cards、Bonus Cards 与 Link Mode',
           f'{NEWS}/bonus-cards-link-mode-and-more-features-coming-to-mega-man-zero-zx-legacy-collection',
           'ZZ 卡记录游戏与计时经历。Zero 3 内置改造卡可添对话、房间、外观。ZX 开始时可选链接 Zero 3 或 Zero 4，分别开放旧作角色。',
           '各作故事不用全通才可答题；改造卡只在 Zero 3，Link Mode 只用于初代 ZX。'),
    source('CHASE', 'Capcom · Z Chaser 自己成绩、内置影子与同屏赛',
           'https://news.capcomusa.com/2019/09/30/capcom-at-nycc-2019/',
           '独立 Z Chaser 可对照自己最快时间或预录的不同档影子，并支持同屏竞速。',
           '只用本地获取的内置影子和本人记录，题面不要求服务或在线榜。'),
    source('STAGES', 'Capcom · Z Chaser 实装赛道和设定',
           f'{NEWS}/mega-man-zero-zx-legacy-collection-the-road-to-s-rank',
           'Z Chaser 的 Zero 1 有废弃处理中心，Zero 2 普通诺图斯之森与困难航天飞机工厂，Zero 3 普通海上公路遗迹，Advent 普通控制中心和困难 Ouroboros；开跑前可设按键。',
           '只用公开关卡及计时设定，不用隐藏关解锁条件、伤害配置或竞速打法。'),
    source('STORY', 'Capcom 原作者专栏 · 傑洛、塞尔与 ZX 主角',
           'https://blog.playstation.com/?p=215282',
           '初代 Zero 是塞尔唤醒傑洛并在反抗军据点接任务。ZX 新档可选 Vent、Aile；ZX Advent 是数年后，可选 Ashe、Grey，Model A 可以用 A-Trans。',
           '由 Capcom 撰文且与 Steam 实测互证。PS4 安装、预订曲和按钮不用于 PC 题。', 'publisher_press'),
    source('PCMENU', '亲玩 · 两侧汇总、版本存档、各子作设置', FAQ,
           'Steam 合集两侧均可打开画廊、音乐、设置、Z Chaser。Game Edition 可选，版别与休闲模式分别保留存档；Save-Assist 有自己的附加记录；各作绑定可调。',
           '只说亲玩观察到的原版入口，不复制第三方攻略的旧平台按钮。', 'firsthand'),
    source('ZERO1', '原卡带手册· 初代任务列表与电子精灵',
           'https://www.nintendo.com/eu/media/downloads/games_8/emanuals/game_boy_advance_8/Manual_GameBoyAdvance_MegaManZero_EN_DE_FR.pdf#page=6',
           '反抗军基地由塞尔给出任务；电子精灵有收集、查看、培养等入口，场景以游戏为准。',
           '只配合 Steam 原生合集确认原作整体保留，不卡带输入方式、地区不同画面与奖励。'),
    source('ZERO2', 'Steam 亲玩 · Zero 2 形态装备及结算', FAQ,
           'Zero 2 可在子画面更换已经解锁的形态，一个时间用一种；任务结算可能开启新形态。',
           '不替其它 Zero 代套用形态栏与开启条件。', 'firsthand'),
    source('ZERO3', 'Steam 亲玩 · Zero 3 秘密磁盘和电子空间', FAQ,
           'Zero 3 有秘密磁盘、基地 Cerveau 解码、部分磁盘在结算即开、场景中的电子空间门。',
           '只问顺序、阅读和探索，Zero 4 没有这个磁盘系统。', 'firsthand'),
    source('ZERO4', 'Steam 亲玩 · Zero 4 天气和零件', FAQ,
           'Normal 中进关前可改天气。关卡结算有天气栏，新零件和配方分别进入子菜单和 Cerveau 交互。',
           '只在普通档、尚未开局时写可操作天气；不保证所有档位或关卡都能调。', 'firsthand'),
    source('ZXDETAIL', 'Steam 亲玩 · 形态、副屏和任务入口', FAQ,
           'ZX 可用主角型号变形和查看副屏显示，不同形态有不同信息；部分 NPC 人形和变形时对话不同；可在 Data Station 接任务。',
           '原作故事优先，ZX Advent 的 A-Trans 另证。', 'firsthand'),
    source('ADM', 'Capcom · ZX Advent 原版手册', 'https://static.capcom.com/megaman/manuals/DS_MMAD_Manual.pdf#page=17',
           'ZX Advent 原作有传送点、存档和任务、形态与副屏信息；合集保留这些核心功能。',
           '避开 DS 物理设置和过去机型特有操作。'),
    source('MINI', 'Capcom · 原有小游戏与新增画廊图',
           'https://news.capcomusa.com/capkel/blog/2019/12/03/original-mini-games-join-brand-new-art-by-keisuke-mizuno-in-mega-man-zerozx-legacy-collection',
           'ZX 通关后 Area C-2 有 Energy Converter；ZX Advent 有 Quiz Advent 的放大图、剪影、缺图。画廊有水野佳祐完成的合集新图。',
           '这里只用已亲玩解锁的小游戏与随合集可见插图，不引预购音乐。'),
    source('CN', '中文玩家记录 · 洛克人 ZERO / ZX 传奇合辑称呼',
           'https://www.youtube.com/watch?v=ocvAzJpK3bw',
           '巴哈姆特实拍采用洛克人 ZERO / ZX 传奇合辑；简中社区亦用洛克人 ZERO/ZX 遗产合集。',
           '中文目录名称是成熟译名，Steam 正式商店英文原名另保留。', 'firsthand'),
]


GROUPS = [
    ('辅助开到哪一层', '任何一作都能用单独设置；确切子作场景作替代。', [
        ('保留原难度但加检查点', '第一次开合集里那一作。你想保留原难度、只开存档辅助，还是开休闲剧情档？',
         [('只开存档辅助，想省掉跑长路的时间', 'pace_flexible'), ('开休闲档，想先把人物和剧情看下去', 's')], 'STORE RELEASE PCMENU'),
        ('Zero 2 过了长段再练', '《Zero 2》一段老是折回起点。你打开存档辅助，还是留原设定再练一次？',
         [('开辅助，先把后头那段没看见的路走到', 'w'), ('留原设定，想看看能不能连起来顺利走一遍', 't')], 'RELEASE PCMENU ZERO2'),
        ('ZX Advent 开普通或休闲', '第一次开《ZX Advent》。你想先走普通档熟悉地图，还是开休闲档接主角的故事？',
         [('普通档，我喜欢第一次自己把路走熟', 'w'), ('开休闲，想知道这个主角接下来遇到谁', 's')], 'STORY RELEASE PCMENU'),
    ]),
    ('在 PC 上怎么摆好画面', '真实滤镜、壁纸和双屏布局，都是合法可直接选择。', [
        ('像素还是平滑', '在合集打开你熟悉的一关。你保留原始像素，还是先切一下平滑滤镜看差别？',
         [('保留原样，想重新看到小时候记住的那些轮廓', 'a'), ('试平滑，想看着新样子打一小段再决定', 'creative_edit_trial')], 'RELEASE PCMENU'),
        ('窗口边框的画面选择', '画面两边有装饰空位。你挂上这一作的壁纸，还是保持素底把视线留在关卡上？',
         [('挂壁纸，这次想连角色插图一起看看', 'a'), ('保持素底，游戏里小位置要能看清', 'navigation_information_review')], 'RELEASE PCMENU'),
        ('ZX 双屏并排或大主画面', '《ZX》的副屏可以换位置。你留在主画面旁边，还是用主画面大的布局？',
         [('副屏放旁边，想随时扫一眼里面的信息', 'navigation_information_review'), ('主画面放大，我想看清走过的区域细节', 'a')], 'RELEASE ZXDETAIL PCMENU'),
    ]),
    ('打开合集先从哪里接着玩', '版本或存档有明确边界，具体游戏请只答玩过的。', [
        ('旧存档和另一地区版', '合集里这作已经有一份存档。你接着玩，还是换另一地区版另开一份看差别？',
         [('继续旧档，想把刚开始的那段玩完', 'f'), ('另开一份，好奇不同版本开头看起来有什么差别', 'i')], 'RELEASE PCMENU'),
        ('Zero 1 塞尔的单子和精灵', '《Zero 1》刚回到反抗军基地。你先找塞尔接下一单，还是停下来整理电子精灵？',
         [('先接任务，想看看反抗军接下来需要什么', 'q'), ('先整理，想认清带回来这些小家伙各有什么用', 'management_status_review')], 'ZERO1 STORY'),
        ('Zero 4 普通档的天气', '《Zero 4》普通档开任务时能选天气。你留在比较轻松的一档，还是试试有额外地形变化的那档？',
         [('轻松档，我想留点时间看地图', 'pace_flexible'), ('换一档，看看天气一变，同一段会哪里不同', 'i')], 'ZERO4'),
    ]),
    ('Z Chaser 要追什么', '在任何一条已体验路线练习，无须完成六作或连网。', [
        ('自己最快和内置影子', 'Z Chaser 刚留下一个成绩。下次想对着自己的最快时间跑，还是选一个内置影子作对照？',
         [('对照自己，想看上次慢下来的地方有没有变顺', 'f'), ('追内置影子，想看同一条路还有哪种跑法', 'i')], 'CHASE STAGES'),
        ('Zero 2 森林和工厂', 'Z Chaser 的《Zero 2》诺图斯之森和航天飞机工厂都能选。你把这一趟留给哪条？',
         [('再跑森林，想知道刚记住的转折能不能接顺', 't'), ('开工厂，想看看困难路线会换成什么样', 'i')], 'STAGES'),
        ('朋友的本地两条轨迹', '和朋友玩同屏 Z Chaser。你们再跑一遍都记得的关段，还是换一段两人都没跑过的？',
         [('再跑熟的，想看看彼此这次哪里会不一样', 'b'), ('换新段，喜欢两个人一起猜前面还有什么', 'o')], 'STORE RELEASE CHASE'),
    ]),
    ('不进关卡也能看什么', '取用合集画廊、曲目及实际已开出的附加项目。', [
        ('插图和原声播放器', '刚从一作退回合集。你先去画廊找刚认熟的角色，还是去音乐播放器听这作的曲子？',
         [('去画廊，想看看角色的设定稿画了哪些细节', 'a'), ('去听曲，刚才过关时有一段没听完', 'f')], 'STORE RELEASE PCMENU'),
        ('画廊原线稿还是完成图', '画廊里看到水野佳祐为合集画的图。你先留在完成图看颜色，还是找原版人物线稿看设计？',
         [('留完成图，喜欢这次把几个不同年代的人放一起的用色', 'a'), ('去找人物线稿，想看成品之前细节是怎么定的', 'navigation_information_review')], 'MINI RELEASE'),
        ('ZX Advent 的竞猜', '《ZX Advent》的 Quiz Advent 已开。你先答角色剪影，还是看放大后的局部猜人？',
         [('先看剪影，好奇单看轮廓还认不认得', 'p'), ('先看局部，想试试自己有没有记住小细节', 't')], 'MINI'),
    ]),
    ('多出的条目要不要马上开', '合集共用收藏入口可答，特定卡与联动分开核实。', [
        ('看刚跳出的 ZZ 卡', '关卡结束跳出一张 ZZ 卡。你回合集看它记了哪一项，还是直接接下一关？',
         [('先翻卡，想知道这次多完成了哪件事', 'c'), ('继续下一关，想先把刚进入的剧情接下去', 's')], 'EXTRA PCMENU'),
        ('Zero 3 新改造卡', '《Zero 3》开了一张改造卡。你先关着按原存档跑，还是先开卡去看看基地变在哪？',
         [('先关着，我想把原来见过的那版多记一会儿', 'a'), ('先开卡，好奇居民或房间会不会多出什么', 'i')], 'EXTRA ZERO3'),
        ('ZX 链接哪一代', '开《ZX》时看到联动选项。你先连《Zero 3》，还是让《Zero 4》的旧对手进到这作？',
         [('连 3，想见先前已经认熟的人换个舞台', 'r'), ('连 4，想看几位没在这张地图遇到过的角色', 'i')], 'EXTRA PCMENU'),
    ]),
    ('不用从头重来，先动哪一处', '实际的子菜单改键、换形态或换路线可行。', [
        ('先改键再跑还是维持手感', '合集里换到你要玩的那个游戏，看到子菜单能单独改键。你先配成习惯的样子，还是照默认跑一段？',
         [('先改键，想让这作和我惯用的布局对上', 'creative_edit_trial'), ('先跑一段，想知道默认为什么这样排', 'i')], 'PCMENU RELEASE'),
        ('Zero 2 开新形态', '《Zero 2》任务结算解锁新形态。下一关你先带它试试，还是保持原来的形态？',
         [('带新的，想看看换过形态后移动会不会有不同', 'i'), ('留旧形态，想先用练顺的手感走完一关', 't')], 'ZERO2 STAGES'),
        ('Advent 的 A-Trans 选路', '《ZX Advent》控制中心，能坐电梯也能变形爬藤蔓。你想走哪条？',
         [('坐电梯，想把地图上的常规路线先记熟', 'w'), ('换形态去爬藤蔓，好奇从那边走是什么感觉', 'i')], 'STORY STAGES ADM'),
    ]),
    ('还剩一个来回的时间', '各种当前已开的短行动之间取舍。', [
        ('存档辅助的检查点', '开着 Save-Assist，只够再玩几分钟。你到下一个检查点就停，还是把这一关先走完？',
         [('到检查点就停，想下回从清楚的位置接着玩', 'pace_flexible'), ('走完这关，想先把已经开了的这一段收好', 'f')], 'STORE RELEASE PCMENU'),
        ('Zero 3 解盘或下一关', '《Zero 3》拿到还没读的秘密磁盘。你先回基地找 Cerveau，还是接着开下一关？',
         [('回基地，想先弄明白带回来的东西写着什么', 'c'), ('接下一关，想顺着刚露出的那条剧情走', 's')], 'ZERO3'),
        ('ZX 用哪种样子和居民说话', '《ZX》在城里发现一位之前没聊过的居民。你换回人形去问，还是就用现在的形态开口？',
         [('换回人形，想先听他会怎么跟平常路人说话', 'r'), ('保持现在样子，想看看他认出这种形态会说什么', 'i')], 'ZXDETAIL STORY'),
    ]),
    ('熟悉作品里最先浮出的画面', '共同题只回忆自己的一作，替换写清本作主角。', [
        ('先记得人物还是走过的一段路', '回想你在合集里玩得最多的那一作，是人物出场先想起来，还是一段走熟的关卡？',
         [('人物出场，连当时谁在跟他说话都记得', 'r'), ('关卡，记得一段段怎么接起来的', 'w')], 'STORE RELEASE'),
        ('ZX 文特或艾儿', '《ZX》最让你记得的是当初选文特或艾儿时的期待，还是第一次看到生化金属让角色变身？',
         [('选人，更想知道自己跟的那个人会怎么看这件事', 'r'), ('看变身，旧画风里多了一种陌生的样子', 'a')], 'STORY ZXDETAIL'),
        ('Advent 从谁看故事', '《ZX Advent》记得更牢的是跟自己选的主角一路走，还是用 A-Trans 换出完全不同的样子？',
         [('跟着主角，想知道他或她到底从哪来', 's'), ('看新形态，喜欢同一个人能试出不同走法', 'i')], 'STORY ADM'),
    ]),
    ('终于过掉一个难点之后', '回想个人学习、辅助与故事节奏，不把评级当作能力标签。', [
        ('检查点重试与走完整段', '打到一个起初总过不了的地方。你最记得刚从辅助检查点重开试顺，还是最后连着走完的那一次？',
         [('重开那次，我记得终于看懂了卡在哪里', 't'), ('完整走完，把卡了几回的那段接顺很开心', 'f')], 'RELEASE PCMENU'),
        ('Zero 1 的基地和结算', '《Zero 1》回想最深的是完成后那张级别结算，还是回到反抗军基地又见到塞尔？',
         [('结算，我想得起那次成绩比自己预想的好', 'game_recording'), ('见塞尔，更记得回到熟地方有人在等的感觉', 'r')], 'ZERO1 STORY'),
        ('Zero 4 天气的回忆', '《Zero 4》能换天气，你更记得一次熟路线忽然变难走，还是结算第一次看清天气那格？',
         [('路线变了，看似是同一关却像换了一种感觉', 'i'), ('天气那格，终于知道自己为什么拿到那次记录', 'game_recording')], 'ZERO4'),
    ]),
    ('回来翻哪项时间记录', '不把在线参与作为条件，选 Z Chaser 或单机记录。', [
        ('单机通关记录和内置追逐', '合集首页让你想起哪种记录？自己在故事里的存档，还是一次 Z Chaser 的计时？',
         [('故事存档，那是我从一开始一路走到的地方', 's'), ('计时，那一次我终于把前后几段接顺了', 'game_recording')], 'STORE RELEASE CHASE'),
        ('海上公路第一次跑顺', '《Zero 3》海上公路遗迹跑顺之后，更留在你心里的是旁边影子的走法，还是最后计时少掉的那一点？',
         [('影子的走法，没想到那一段是这样接过去的', 'i'), ('自己的用时，记得原先每次到那里都会停一停', 'f')], 'STAGES CHASE'),
        ('同屏的前后差距或结束后的话', '和朋友同屏跑完 Z Chaser，你记得屏幕上两人一前一后，还是跑完后一起聊在哪里走岔？',
         [('前后差距，两边的节奏刚好在眼前能比较', 'game_recording'), ('聊走岔，喜欢两个人对同一段会记得不同地方', 'o')], 'STORE RELEASE CHASE'),
    ]),
    ('这套合集还想留什么', '让只玩单作的玩家也能回忆游戏之外最珍惜的一处。', [
        ('初见的那张人物稿和最常用的存档', '给这套合集留一张截图，你会选最常玩的那作的画廊图，还是自己最后一次存档的画面？',
         [('画廊图，角色的老设计再看一遍还是很喜欢', 'a'), ('存档画面，想记得自己最后停在了哪一段', 'game_recording')], 'STORE RELEASE PCMENU'),
        ('Zero 3 资料盘有趣还是改造房间', '《Zero 3》玩到后来，更让你想回去的是一张解开的秘密磁盘，还是改造卡带来的新房间？',
         [('磁盘，想把原来不知道的背景拼到一起', 'p'), ('新房间，想重新看看那里还能碰见什么', 'w')], 'ZERO3 EXTRA'),
        ('ZX 通关后的配色小游戏', '《ZX》通关后玩过 Area C-2 的 Energy Converter，你留下的是宝石配色连上的那一刻，还是发现通关后还有这间小屋？',
         [('配色连上，喜欢几块刚好凑在一起的感觉', 'p'), ('小屋，原来走完故事还有一个地方会变', 'w')], 'MINI'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'MMZZXPC{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (number + index) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'MMZZX_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)],
            design_purpose=purpose,
            interpretation_boundary='从自己在 Steam 合集实际玩过的作品回答。未体验指定子作可以换题。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id='megamanzerozxpc', title='洛克人 ZERO/ZX 遗产合集', game_ids=['steam-999020'],
    scope='Steam Windows 合集六作公共选项、画廊、卡牌、本地 Z Chaser；替代情境标出相应子作。',
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        '常用译名洛克人 ZERO/ZX 遗产合集、洛克人 ZERO / ZX 传奇合辑、洛克人 Zero & ZX 双雄合集，原名 Mega Man Zero/ZX Legacy Collection。Steam 简繁中合集界面；不承诺子作中文剧情。',
        '主问题只需玩家玩过自己的一作或见过合集入口，替换题中的专属地图、卡、形态始终指明子作。',
        '合集六款为同一 Steam PC 入口；可将 Zero 1–4、ZX、ZX Advent 的明确书名作为目录跳转别名。',
    ],
    modes=[dict(id='default', label='洛克人 ZERO/ZX 遗产合集 · Steam PC', initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
