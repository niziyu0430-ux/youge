"""Original single-player questions for the 2022 Windows GRID Legends base game."""

from question_authoring import SIGNALS

STORE = 'https://store.steampowered.com/app/1307710/GRID_Legends/?l=schinese'
OPTIONS = 'https://www.ea.com/able/resources/grid/grid-legends/pc/gameplay'
LAUNCH = ('https://news.ea.com/press-releases/press-releases-details/2022/'
          'GRID-Legends-Featuring-All-action-Gameplay-Hop-in-Cross-platform-Multiplayer-New-Global-Locations-and-Epic-Story-Mode-Now-Available-Worldwide/default.aspx')
CREATOR = ('https://news.ea.com/press-releases/press-releases-details/2021/'
           'Experience-Edge-of-Your-Seat-Gameplay-Create-Spectacular-Multi-class-Cross-Platform-Races-and-Live-Your-Motorsport-Story-in-GRID-Legends--Launching-Feb-25-2022/default.aspx')
CHAPTERS = 'https://www.gamepur.com/guides/how-to-unlock-and-complete-all-story-chapters-in-grid-legends'


def source(key, title, url, supports, limits, kind='developer'):
    return dict(id=f'GRIDL_{key}', title=title, url=url, supports=supports, limits=limits,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('STORE', 'Steam 简中商店 · GRID Legends 正篇身份', STORE,
           ['App 1307710、Codemasters 本体、Windows 单人，支持简繁中文界面和字幕', '附加故事与车包另列'],
           '只取 2022 原版与免费游戏更新，排除高级扩展。', 'official_store'),
    source('ZH', '中文兼容测试资料 · 《超级房车赛 传奇》',
           'https://www.horigames.com/uploadfile/file/20250219/1739942066273251.pdf',
           ['中文设备测试表以《超级房车赛 传奇》对应 GRID Legends'],
           '只用名称交叉确认；发行商 Steam 产品仍以 GRID Legends 命名。', 'official_product'),
    source('BASE', 'EA 上市公告 · 竞赛、车库、地点及本体模式', LAUNCH,
           ['独立故事、生涯、自创赛事；逾百辆本体车可选并可升级', '本体有伦敦、迪拜、布兰兹哈奇、印第安纳波利斯',
            '可随机生成或设置多类混赛，大卡车和紧凑车可同场'],
           '只用游戏内当前已开放的标准版单人选项。', 'official_product'),
    source('CREATOR', 'EA 玩法公告 · 随机场、模式、天气、加速门和跳台', CREATOR,
           ['Race Creator 可设时段天气、可用的跳台与加速门；漂移和淘汰规则均已提供'],
           '具体场地和车型以编辑器显示为准；只涉及游戏内配置。', 'official_product'),
    source('STORY', '官方合作发布 · 纪录片与 Seneca 的 22 号车手',
           'https://news.xbox.com/en-us/2022/01/26/driven-to-glory-story-mode-grid-legends/',
           ['纪录片式故事中 22 号加入 Seneca，挑战 Ravenwest；本体也有横滨港'],
           '仅正篇人物和录制好的章节，不把剧情说成有分支。', 'official_product'),
    source('CHAPTER', '本体实玩 · 标题及通关目标', CHAPTERS,
           ['Beginnings 要领先 Mateo Vega，Prove Yourself 要达第八或更高，New Beginnings 要完成三圈',
            'Rivalry 要超过 Yume，Hi-Voltage 要达前五，Back in the Fight 与 Yume 同场'],
           '只用本体实际章节、目标和结束后的选择。', 'firsthand_gameplay'),
    source('SCENES', '本体全故事实录 · 36 章及纪录片式演出', 'https://www.youtube.com/watch?v=gTZzo1de3o8',
           ['录屏含第 3 章 New Beginnings、Rivalry、Hi-Voltage 和后期本体章节'],
           '只采用玩家实际可见的过场和比赛内容。', 'firsthand_gameplay'),
    source('CAST', '正篇实玩 · Yume、Marcus 和 Nathan', 'https://production.traxion.gg/watch-john-munro-plays-grid-legends-driven-to-glory-part-1/',
           ['Yume 是 Seneca 的队友，Nathan 属 Ravenwest，Valentin 属 Voltz'],
           '只讨论已看剧情和游戏角色。', 'firsthand_gameplay'),
    source('TRACKS', '创建器实录 · 伦敦、横滨、莫斯科和 Strada Alpina', 'https://www.youtube.com/watch?v=u_RFh0TnUkU',
           ['本体创建器可列出伦敦、横滨、莫斯科和 Strada Alpina；横滨有单列漂移版本'],
           '按同一游戏已经实装的本体地图列表。', 'firsthand_gameplay'),
    source('CARS', 'Windows 车库实录 · MINI 与 911 GT3 RS', 'https://www.youtube.com/watch?v=QVuuJd7uoHk',
           ['正篇有 Porsche 911 GT3 RS、MINI Miglia Challenge 及 MINI Hatch JCW'],
           '比较游戏内已解锁的车款和分类。', 'firsthand_gameplay'),
    source('CAREER', '本体实玩 · 新秀、半职业、职业和 Gauntlet',
           'https://traxion.gg/everything-you-need-to-know-about-grid-legends-2/',
           ['生涯和故事分开，包含 Rookie、Semi-Pro、Pro 以及 The Gauntlet', '本体有赞助目标、队友和车队研发'],
           '使用正篇单人已解锁的职业页面。', 'firsthand_gameplay'),
    source('TEAM', '实玩操作页 · 机械师和队友开发',
           'https://www.gamepur.com/guides/how-mechanic-upgrades-work-in-grid-legends',
           ['机械师开发可改游戏进度侧的能力，车队可查看赞助相关项目以及队友能力'],
           '只取游戏虚拟决策，不给现实车辆研发或维修操作。', 'firsthand_gameplay'),
    source('BRAND', '本体实玩 · 车队标志和旗帜',
           'https://www.gamepur.com/guides/how-to-change-the-team-logo-and-banner-in-grid-legends',
           ['Team 菜单可编辑车队标志和横幅，车库有内置涂装'],
           '只用已允许选择的本体外观。', 'firsthand_gameplay'),
    source('PCOPT', 'EA PC 辅助菜单 · Flashback、时长和离线模式', OPTIONS,
           ['Career 可调赛事长度倍率，Flashback 可开或关', 'Race Creator 和 Career 的房间状态可选 Offline'],
           '只使用原版 PC 已合法启动后的本地游戏设置。', 'official_support'),
    source('HUD', 'EA PC 辅助菜单 · 屏幕信号和座舱画面', OPTIONS + '#osd',
           ['可选 Timing、Race Positions、Flashback Counter 与车手手臂 / 方向盘显示'],
           '只比较单人界面的信息密度。', 'official_support'),
    source('PHOTO', 'EA 本体免费更新 · 内置拍照景深、缩放和亮度',
           'https://www.ea.com/security/news/photo-mode-deep-dive',
           ['拍照可调曝光、景深以及缩放和取景，无需付费扩展'],
           '只描述画面效果，不要求上传。', 'official_support'),
    source('PHOTOPC', '免费更新实玩 · 本地创建器可开拍照',
           'https://production.traxion.gg/a-photo-mode-has-been-added-to-grid-legends/',
           ['3.2 起可在多种已上线模式使用镜头、景深和滤镜'],
           '以当前游戏内已出现的单人摄影菜单为准。', 'firsthand_gameplay'),
]


def scene(name, prompt, options, keys, limit):
    return name, prompt, options, keys.split(), limit


GROUPS = [
    ('驶向荣耀先继续哪一章', '利用真实章节目标和故事入口作选择。', [
        scene('Prove Yourself 刚刚第九', '故事里 Prove Yourself 要前八。你刚拿第九，会立刻重试，还是先回章节页看看目标？',
              [('重试，和过关只差一个名次', 't'), ('先看目标，想确认这一章具体要什么', 'objective_requirement_review')],
              'CHAPTER SCENES STORY', '题设为本体第 2 章，达标前可重新进入。'),
        scene('New Beginnings 结束后', '22 号加入 Seneca，New Beginnings 的三圈刚完成。你想接着看下一章，还是停下记一记这一场？',
              [('直接下一章，想看这支队接下来会遇到什么', 's'), ('先停下，想把入队的第一场留一个印象', 'pace_flexible')],
              'STORY CHAPTER SCENES', '本体第 3 章已达成三圈；不假定能选择剧情分支。'),
        scene('Hi-Voltage 和职业首页', '今晚还够打一场。你会去 Hi-Voltage 争前五，还是先回自己开的职业档？',
              [('进 Hi-Voltage，想先把 Seneca 的剧情接上', 's'), ('回职业档，想把自己那支队接着做下去', 'g')],
              'CHAPTER CAREER STORY', '故事和生涯为独立入口，两个都已可进入。'),
    ]),
    ('创建器里想排什么比赛', '只选择游戏内混赛和自定义规则。', [
        scene('紧凑车能和卡车一起跑', '赛事创建器能把卡车和紧凑车放在一场。你会搭个混合组，还是让熟悉车型同组比？',
              [('开混合组，想看看两类车同时出现是什么样', 'i'), ('同组开赛，想比较同一类车的名次', 'k')],
              'BASE CREATOR PCOPT', '只用本体创建器已可配的车组。'),
        scene('随机生成还是自己排伦敦', '只想开一场单人赛。你会点随机生成，还是自己用伦敦和熟悉的车组搭一局？',
              [('随机，想试试游戏会给我什么组合', 'i'), ('自己搭，想把熟悉的画面和车组留住', 'systems_builder')],
              'BASE TRACKS PCOPT', '选择离线的赛事创建器页面。'),
        scene('这一场选淘汰还是普通赛', '自建比赛菜单里，你想点会逐个减员的淘汰赛，还是保留全阵容跑的普通赛？',
              [('淘汰赛，想看每次倒计时后还有谁在', 'f'), ('普通赛，想让这些车一起跑到结束', 'route_choice')],
              'CREATOR BASE PCOPT', '本体可选赛制，淘汰仅指游戏排名。'),
    ]),
    ('城市场地想带哪种条件', '本体地点、时段和能选的赛段布局。', [
        scene('伦敦同路线换个时段', '在伦敦的虚拟路线跑过白天。下一局会留白天比成绩，还是改夜间看看？',
              [('留白天，想把两局放到同一条件下比较', 'compare_available_setup'),
               ('改夜间，想看这一圈的街景亮起来', 'a')],
              'BASE CREATOR TRACKS', '只用本地赛道时段控制。'),
        scene('横滨港有两个项目', '横滨港能开普通比赛，也能选漂移项目。今晚你要看名次，还是看游戏的漂移得分？',
              [('看名次，今天想和其他车一起跑', 'k'), ('看得分，想知道这次一组动作能记多少分', 'score_goal_attempt')],
              'STORY TRACKS CREATOR', '只选择本体模式和得分指标，不写动作。'),
        scene('同一组合换地图', '常用车组先别变。接下来会选布兰兹哈奇，还是去游戏里的迪拜城市赛道？',
              [('布兰兹哈奇，想接着试熟悉线路', 't'), ('迪拜，想把同一辆车带去不同的城市景观', 'w')],
              'BASE TRACKS CREATOR', '两处均为本体已可选线路。'),
    ]),
    ('职业要先推进哪一条', '围绕真正的车队发展与项目分配选一步。', [
        scene('新秀页里还有两个项目', '职业的新秀页已经开了房车和赛事挑战。你会接着打一项房车，还是去看挑战页？',
              [('接着打房车，想先把这一类走完', 'g'), ('去挑战页，想挑一个和刚才不一样的目标', 'objective_requirement_review')],
              'CAREER TEAM BASE', '按当前已解锁的 Rookie 项目。'),
        scene('赞助进度和机械师页', '一场职业赛结束。你想先看赞助目标有没有推进，还是打开机械师开发页？',
              [('看赞助进度，想确认今天这场计在哪一项', 'quest_progress_review'),
               ('开机械师页，想知道现在有哪些车队项目能做', 'management_status_review')],
              'CAREER TEAM', '只查看虚拟车队界面和当前目标。'),
        scene('第一次看见 Gauntlet', '生涯的 Gauntlet 刚能进。你会现在开一场，还是先补完职业页还想跑的项目？',
              [('现在开，想尽快看看最后一档是什么样', 'i'), ('先补旧项目，想按自己选的顺序收尾', 'g')],
              'CAREER BASE', '终局挑战和旧赛事均为当前存档可选。'),
    ]),
    ('自己的车队会怎么安排', '从本体研发、车辆使用和队伍外观取舍。', [
        scene('要不要把常用车换掉', '车库已经能选 911 GT3 RS。下一场是你熟悉的自建赛，你会带新车还是用上场那台？',
              [('带 911 GT3 RS，想用熟图试不同的车', 'compare_available_setup'), ('留原车，想看上局的成绩有没有进步', 't')],
              'CARS BASE PCOPT', '本体 Garage 已允许选择，两车同场设置均可用。'),
        scene('开发页先看车组还是队友', '车队有可用的游戏资源。你会先翻机械师的选项，还是看比赛搭档的开发页？',
              [('看机械师的选项，想把队里能做的事排清楚', 'management_status_review'),
               ('看搭档，想让这个跟我跑了几场的人继续成长', 'g')],
              'CAREER TEAM', '两类开发均已可访问，资源仅指游戏内。'),
        scene('队标和进场横幅', '新车队还用默认外观。你会先换队标，还是挑一张比赛进场时用的横幅？',
              [('先换队标，想从一个能认出来的标志做起', 'a'),
               ('先挑横幅，想看看整支队怎么在画面里出现', 'creative_option_review')],
              'BRAND BASE', '只用本体已可选装饰。'),
    ]),
    ('在 PC 上想看哪条信息', '本地显示、赛事长度与回溯设置。', [
        scene('职业赛想拉长一档', '常跑的职业赛太快结束。你会调高赛事长度倍率，还是保留短局今天多开一项？',
              [('调长，想看看几圈连着跑是什么体验', 'available_operation_trial'),
               ('保留短局，想把两种比赛都玩到', 'pace_flexible')],
              'PCOPT CAREER', '本体仅提供游戏内职业长度倍率。'),
        scene('保留回溯计数吗', '单机的 Flashback 已开启。你希望屏幕上留回溯计数，还是把那一栏收起来？',
              [('留计数，想知道现在还有几个可用', 'device_status_review'), ('收掉一栏，想让赛道画面清爽点', 'a')],
              'PCOPT HUD', '依当前模式出现的游戏回溯界面，仅切显示。'),
        scene('计时和名次哪个留屏', '这场自建赛想少看一项。你会优先留计时栏，还是保留名次？',
              [('留计时，想跟自己上一个赛段比较', 'score_goal_attempt'), ('留名次，想知道车群里谁在前面', 'navigation_information_review')],
              'PCOPT HUD', '本体 OSD 支持分项显示开关。'),
    ]),
    ('拍照时怎么构图', '采用真正免费更新，不混同其他 GRID 作品的相机。', [
        scene('伦敦夜景的镜头', '自建赛的伦敦夜景已经停在拍照模式。你想靠近赛车拍，还是留出更多街景？',
              [('靠近，想把刚做的车色拍清楚', 'creative_option_review'), ('退一点，让人还能认出这是伦敦场', 'a')],
              'PHOTO PHOTOPC BASE', '已进入本地免费拍照模式。'),
        scene('在横滨先动亮度还是景深', '横滨港那张画面有点暗，背景也很抢眼。你会先看曝光选项，还是先浏览景深效果？',
              [('先看曝光，想让暗处的车身也能看清', 'creative_option_review'), ('先看景深，想让车或港口更显眼一点', 'creative_workflow_plan')],
              'PHOTO PHOTOPC TRACKS', '只使用游戏内镜头，不与现实拍摄参数混用。'),
        scene('预览够满意可回比赛', '赛车照片已经能看清想要的画面。你会先回比赛，还是再换一个机位试一张？',
              [('回比赛，想顺着刚才那一局接着玩', 'stated_objective_progress'), ('再换一个，想对比两种取景各留下些什么', 'creative_edit_trial')],
              'PHOTO PHOTOPC', '本体暂停后的本地拍照，退出可继续当前比赛。'),
    ]),
    ('本地这一场怎么玩得不同', '用具体本体虚拟赛制、天气和回溯取舍。', [
        scene('自定义电动车赛的加速门', '本体创建的电动车赛能放加速门。你想加进去试一场，还是先玩没有门的版本？',
              [('打开，想看看多了这条规则比赛会怎样', 'i'), ('先不加，想看同类车按原规则跑一场', 'compare_available_setup')],
              'CREATOR BASE', '只用提供加速门的游戏项目。'),
        scene('赛事允许摆跳台', '创建器里这场比赛可以加跳台。你想保留现在的路线，还是把跳台打开？',
              [('保留，想先在原设定下跑一遍', 'compare_available_setup'), ('打开，想给这场加一点游戏里才有的画面', 'available_operation_trial')],
              'CREATOR PCOPT', '仅限实际支持跳台的本地项目，不教操作。'),
        scene('刚发生一次游戏回溯机会', '刚错过自己想要的名次，Flashback 还可用。你会回溯一次，还是留下现在的局面继续？',
              [('用回溯，想再试一次刚才的游戏片段', 'try_action_variant'), ('留下结果，想看看这场按现在的样子怎么结束', 'f')],
              'PCOPT HUD', '仅指已启用的游戏回溯，无真实事故。'),
    ]),
    ('回想 Seneca 人和比赛', '只回顾本体真实剧情、人物和赛事目标。', [
        scene('Rivalry 那场赶在队友前面', 'Rivalry 的目标是超过 Yume。回想这场，你先想到她是队友，还是终于在名次上超过她？',
              [('记得她是队友，这条目标一出来就觉得有意思', 's'), ('记得超过她的结果，那一局终于达到了目标', 'k')],
              'CHAPTER STORY CAST', '玩家确实玩过本体 Rivalry。'),
        scene('Back in the Fight 再见 Yume', 'Back in the Fight 又和 Yume 同场。最先想起的是两人在赛道上一起出现，还是赛前那段故事？',
              [('同场画面，看到队友才觉得又回到了那支队', 'o'), ('赛前故事，想起这一章之前发生了什么', 's')],
              'CHAPTER SCENES CAST', '只讨论实际演出的剧情章节。'),
        scene('纪录片里的 Seneca 与 Ravenwest', '想到《驶向荣耀》，你更容易记住 Seneca 的采访片段，还是赛道上遇到 Ravenwest？',
              [('采访，喜欢先知道人心里在想什么', 's'), ('赛道，想到当时两支队又排在同一场', 'k')],
              'STORY SCENES CAST', '两队同为原版故事人物背景。'),
    ]),
    ('还想回到哪个场景', '本体虚拟景观、赛事照片和地图。', [
        scene('Strada Alpina 的一镜', '玩过 Strada Alpina。回想起来更想留住赛车和山景的合照，还是记得这局的结果？',
              [('合照，第一次想停下来看看这个画面', 'a'), ('结果，想用后来那场和这一局比', 't')],
              'TRACKS PHOTO BASE', '回顾当前已经玩过的本地场景。'),
        scene('横滨港先想到什么', '玩过横滨港的漂移赛，你先想到港口的夜景，还是第一次看到游戏结算的得分？',
              [('夜景，一下子就能认出是横滨那一张', 'a'), ('得分，第一次跑完才知道游戏怎么算的', 'score_goal_attempt')],
              'TRACKS CREATOR STORY', '只比较曾玩过的本体具体项目。'),
        scene('混合组的大车和小车', '你开过一局卡车混紧凑车。最记得车混在同一屏幕，还是谁跑到了最前面？',
              [('混在一起，现实里少见这种画面，游戏里很好认', 'i'), ('最后名次，想看看换车组再打会不会不同', 'k')],
              'BASE CREATOR', '回顾已经配置并尝试过的本体混合局。'),
    ]),
    ('职业里记住哪个进度', '回顾本体职业阶段、车辆和队伍目标。', [
        scene('从新秀打到半职业', '打进半职业后，还会想起你一路用的那台车，还是新阶段菜单里亮起来的赛事？',
              [('一路用的车，看见它就记得这个档怎么开的', 'r'), ('新亮的赛事，总算看到后面还有什么可玩', 'g')],
              'CAREER BASE', '回顾已经实际推进过的本体生涯。'),
        scene('职业赞助目标刚完成', '回想把一组赞助目标做完。你更记得界面打勾，还是参与的最后一场比赛？',
              [('界面打勾，想起那几项终于全齐', 'quest_progress_review'), ('最后一场，记得怎么和这支队一起跑到了结束', 'f')],
              'CAREER TEAM', '限本地已完成的虚拟赞助目标。'),
        scene('队标第一次正式出现在画面里', '见过自己改的队标与车队横幅。更有印象的是编辑时的样子，还是比赛开始前它出现的那一刻？',
              [('编辑时，记得试过好几款才选到这个', 'creative_option_review'), ('开始前，看到它出现才像真的有支队了', 'f')],
              'BRAND BASE', '仅回顾本地已实际设置和显示的外观。'),
    ]),
    ('还会怎样打开下一局', '从真实玩法中回顾偏好的出场节奏和显示。', [
        scene('赛季里调长过一次', '你试过把职业比赛调长。更愿意留下这套设置，还是回到开一场就很快结束的长度？',
              [('留长局，想看每一局位置一路怎么变', 'navigation_information_review'), ('回短局，想把一晚留给不同项目', 'pace_flexible')],
              'PCOPT CAREER', '比较实际用过的本体倍率。'),
        scene('为了另一局去打开哪个菜单', '你试过故事，也试过赛事创建器。最愿意重开的是 Seneca 的一章，还是自己搭过的比赛？',
              [('Seneca 那章，想回到人和故事都熟的地方', 's'), ('自己搭的那场，想知道换一个项目会怎样', 'systems_builder')],
              'STORY CHAPTER BASE', '玩家实际玩过两种本地内容。'),
        scene('停过一次单机拍照', '想起自己真的停下来拍过一张图。是因为当时的车刚好合你意，还是因为地图和时间搭得正好？',
              [('那台车，随时都想换个角度看它', 'r'), ('时间和场地，遇到的光线和平时不一样', 'a')],
              'PHOTO PHOTOPC TRACKS', '回顾实际在本体用过的免费照片模式。'),
    ]),
]


def make_slot(number, group):
    name, purpose, scenes = group
    slot_id = f'GRIDLPC{number:02d}'
    variants = []
    for index, (key, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), scenes)):
        title, prompt, options, sources, limit = row
        offset = (number + index - 1) % len(options)
        ordered = options[offset:] + options[:offset]
        variants.append(dict(id=f'{slot_id}.{key}', scene=title, text=prompt,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'GRIDL_{code}' for code in sources], modes=[],
                             options=[dict(id=chr(65 + i), label=label, signal=SIGNALS.get(signal, signal))
                                      for i, (label, signal) in enumerate(ordered)],
                             design_purpose=purpose, interpretation_boundary=limit))
    return dict(id=slot_id, number=number, scene=name, variants=variants)


PACKS = [dict(id='gridlegendspc', title='超级房车赛 传奇', game_ids=['steam-1307710'],
              scope='2022 Windows 原版单人《驶向荣耀》、职业生涯、离线 Race Creator 及免费更新拍照方式。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
              player_trial='not_performed', status='released_exploratory',
              editorial_notes=['标准版与免费更新可用，题目限已能启动的本体，排除所有额外剧情、付费车辆和线上功能。',
                               '题库沿用现有中文展示名，Steam 正式商品名称为 GRID Legends。',
                               '12 道专属加 4 道跨游戏题，最多补问 2 道，每道专属题可换两次。'],
              modes=[dict(id='default', label='超级房车赛 传奇 · PC 本体单人', initial_variants={})],
              slots=[make_slot(number, group) for number, group in enumerate(GROUPS, 1)])]
