"""《胜利之日：起源》Valve Windows Source 版专属题。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source('DODS2005_PC', 'Valve Steam 300 正式商品与简中评测',
           'https://store.steampowered.com/app/300/Day_of_Defeat_Source/?l=schinese', 'official_store',
           '2005 年的 Source 独立本体、Steam 成就、统计与多人性质。'),
    source('DODS2005_DIFF', 'Valve 网站的起源版与初代说明',
           'https://www.dayofdefeat.com/', 'official_product',
           'Source 图、改版界面、HDR、美术质感、周围环境和战况报告。'),
    source('DODS2005_MAP', 'Valve 起源版官方地图手册',
           'https://www.dayofdefeat.com/Manual/maps.htm', 'official_product',
           'Anzio 海边和桥、Avalanche 广场、Argentan 车站、Donner 镇中心、Flash 街道与 Kalt 雪桥。'),
    source('DODS2005_LOBBY', 'Valve 起源版选服和设定手册',
           'https://www.dayofdefeat.com/Manual/quickstart.htm', 'official_product',
           '服务器列表的地图、隐藏空房及满房、首次取名、选择游戏队伍与职种。'),
    source('DODS2005_HUD', 'Valve 起源版界面图及声讯菜单',
           'https://www.dayofdefeat.com/Manual/hud.htm', 'official_product',
           '旗帜归属指示、游戏中旗点人数、语音指令、消息区和小地图。'),
    source('DODS2005_TEAM', 'Valve 起源版比赛界面和旁观说明',
           'https://www.dayofdefeat.com/Manual/gameplay.htm', 'official_product',
           '语音聊天与内置语音、记分、分批复归间可旁观和游戏内目标旗。'),
    source('DODS2005_06', 'Valve 2006 年正式更新',
           'https://store.steampowered.com/oldnews/668', 'official_release',
           'Jagd 与 Colmar 属不同规则的地图，旁观胶片颗粒、调色和光照。'),
    source('DODS2005_PAL', 'Valve 2008 年 Palermo 公开更新',
           'https://store.steampowered.com/oldnews/1673', 'official_release',
           'Palermo 源自社区图 Salerno，赛后面板、个人头像、成就、统计和冻结画面。'),
    source('DODS2005_ACH', 'Valve App 300 成就清单',
           'https://steamcommunity.com/stats/DOD%3AS/achievements', 'official_product',
           'AWOL 是体验五张非官方游戏地图，Kalt 与 Colmar 是冬季地貌成就的两个地图。'),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ('room', '用起源版联机入口做具体选房取舍。', (
        ('选服列表里，熟悉的 Avalanche 快满了，Anzio 还有空位。你先去哪？', '先等我熟悉的 Avalanche|趁有位置进去看看 Anzio', 'h w', 'DODS2005_LOBBY DODS2005_MAP'),
        ('列表里挤满空房和满房。你会先打开过滤，还是按想玩的地图挨个找？', '用过滤先留下能进的房|按我想玩的地图找', 'y q', 'DODS2005_LOBBY'),
        ('朋友晚一点来。你先和现有玩家开一局，还是等对方来再一起选服？', '先进去玩一局熟悉节奏|等对方到了再一起挑房', 'f o', 'DODS2005_LOBBY DODS2005_TEAM'),
    )),
    ('map', '在线列表中在不同地貌和熟悉感间选择。', (
        ('有一晚没玩 Anzio。你先重逛海边和桥，还是换到 Kalt 看雪？', '回 Anzio 找海和桥的感觉|换到 Kalt 看雪桥', 'h w', 'DODS2005_MAP DODS2005_LOBBY'),
        ('用选服列表找地图，你更想去开阔的 Avalanche 广场，还是走熟悉的 Donner 街道？', '看看广场开阔时的画面|回 Donner 熟悉的街', 'a h', 'DODS2005_MAP DODS2005_LOBBY'),
        ('今晚上线只玩一局。你看中 Argentan 的旧车站，还是选好友已经进去的房？', '去 Argentan 看那座站|先和好友进同一局', 'w o', 'DODS2005_MAP DODS2005_LOBBY'),
    )),
    ('spectate', '在旁观、画面回馈或打下一局之间分配时间。', (
        ('等这一波复活时，你会看队友打，还是趁空看一眼比赛面板？', '看队友现在玩得怎样|打开面板看看这轮进度', 'o q', 'DODS2005_TEAM DODS2005_PAL'),
        ('这一局结束，胜方头像和比分都出来了。你会看面板认人，还是先找下一张图？', '认认这一局反复遇见的人|先确认接下来去哪个图', 'o q', 'DODS2005_PAL DODS2005_LOBBY'),
        ('等朋友进房时，旁观模式有胶片颗粒。你想多看一会儿，还是立刻进局？', '先在旁观里看两眼效果|直接进比赛试试', 'a f', 'DODS2005_06 DODS2005_TEAM'),
    )),
    ('hud', '根据真实的游戏目标图标选择接下来的注意力。', (
        ('旗帜图标还灰着一块。你先看小地图认那一格，还是和队友对一句当前目标？', '看小地图，认明白那格位置|用语音跟队友对一下', 'p o', 'DODS2005_HUD DODS2005_TEAM'),
        ('Donner 中央旗显示 1/2。你愿意先去凑足游戏里的人数，还是继续盯自己选的旗？', '去和队友凑够两个人|继续我刚选的地图目标', 'o q', 'DODS2005_HUD DODS2005_MAP'),
        ('第一次打 Flash，界面上的旗标一下记不全。你先认小地图，还是边玩边记镇上的路？', '看小地图把旗标认一下|走过几次再记街道', 'p w', 'DODS2005_HUD DODS2005_MAP'),
    )),
    ('roles', '用联机队伍与职种菜单做体验取舍。', (
        ('换到 Donner 后又要选兵种。你选常用的，还是趁队伍人齐试个少玩的？', '选我早就玩顺的兵种|趁这局试个没玩惯的', 't i', 'DODS2005_LOBBY DODS2005_MAP'),
        ('跟朋友进 Anzio，要先选队伍。你会尽量和他同队，还是各选自己常玩的那边？', '先看看能不能一起玩|各自进喜欢的那队', 'o h', 'DODS2005_LOBBY DODS2005_MAP'),
        ('玩了几局才注意到左边的兵种图标。下局继续练熟现在的，还是换一个试试？', '把现在的兵种再玩熟一点|挑一个我很少用的', 't i', 'DODS2005_HUD DODS2005_LOBBY'),
    )),
    ('talk', '在真实的联机反馈与沟通入口作选择。', (
        ('同队有人一起进了这局。你会用内置短语打招呼，还是开麦直接说？', '用语音菜单发一句|开麦和对方说话', 'f o', 'DODS2005_HUD DODS2005_TEAM'),
        ('第一次进陌生的 Palermo 服，你先看房里的文字消息，还是跟熟人在语音里聊？', '先看新房里大家在说什么|先和熟人语音接上话', 'w o', 'DODS2005_LOBBY DODS2005_HUD DODS2005_PAL'),
        ('名字栏还是 Player。你现在换成朋友认得出的昵称，还是先开一局？', '先换成他们认得出的名字|先打这一局，之后再换', 'o q', 'DODS2005_LOBBY'),
    )),
    ('rotation', '在官方与社区地图间选择熟悉程度和不同规则。', (
        ('选服时看见 Palermo 和常去的 Avalanche。你想看社区图变成官方图的样子吗？', '去看看 Palermo 的样子|先在熟悉的 Avalanche 玩', 'w h', 'DODS2005_PAL DODS2005_LOBBY'),
        ('同一个房要换到 Colmar。你会留下试另一套规则，还是回熟悉的旗点地图？', '留一局看看 Colmar 怎么玩|换回我玩惯的旗点图', 'i h', 'DODS2005_06 DODS2005_TEAM'),
        ('AWOL 还少一张非官方图。今晚专门补一张，还是去大家常聚的服？', '挑一张陌生的社区图|回常玩的房碰熟人', 'c o', 'DODS2005_ACH DODS2005_LOBBY'),
    )),
    ('inspect', '在刚结束的游戏用不同记录理解自己的体验。', (
        ('从 Kalt 打完出来，你会先去看个人统计，还是接着挑想玩的下一张地图？', '翻这几局留下的统计|挑下一张自己想玩的图', 'k w', 'DODS2005_PAL DODS2005_MAP'),
        ('Palermo 赛后面板上有几个眼熟的头像。看一下那几个人，还是先翻本局的比分？', '想起刚才一起玩的那几个人|先弄明白这局最后的比分', 'o p', 'DODS2005_PAL'),
        ('差一张冬季图就补齐那条成就。下局去 Colmar，还是继续眼下玩得顺的图？', '选缺的雪地地图补成就|留在现在这张玩顺的图', 'c h', 'DODS2005_ACH DODS2005_MAP DODS2005_LOBBY'),
    )),
    ('place', '回想 Source 版的地方感与游戏信息。', (
        ('提到 Kalt，你先想起桥下那一片白，还是玩熟后记住的路线？', '雪桥和白色的整张图|闭着眼都知道往哪边走', 'a f', 'DODS2005_MAP'),
        ('想起 Anzio，先冒出来的是海边的图景，还是加入比赛时这图的快节奏？', '靠海的房子和桥|进局后很快就转起来', 'a f', 'DODS2005_MAP DODS2005_TEAM'),
        ('换到 Argentan 以后，你还记得最清的是旧车站的样子，还是房里熟人聊了什么？', '空地上那座旧车站|熟人一起玩时说的话', 'a o', 'DODS2005_MAP DODS2005_TEAM'),
    )),
    ('friend', '回想组队沟通或完成地图目标留下的东西。', (
        ('回想 Donner 中间那次两人凑齐，你记着旗标终于变色，还是记着等来的队友？', '两个人一到，旗标变了|队友后来赶来一起玩', 'f o', 'DODS2005_HUD DODS2005_MAP DODS2005_TEAM'),
        ('一局刚结束时，你更留意胜方的头像，还是自己这轮攒出的成绩？', '会看看是不是那些熟头像|会去翻自己的成绩', 'o k', 'DODS2005_PAL'),
        ('内置短语和队友的开麦声音都听过，你记得哪一种比较有当时的感觉？', '游戏里那些短句和语气|房里队友自己说的话', 'a o', 'DODS2005_TEAM DODS2005_HUD'),
    )),
    ('lookback', '回顾实际的色彩、回放或地图收藏体验。', (
        ('旁观一轮时，那层胶片质感和赛后弹起的头像，哪个让你记起这是起源版？', '旁观时像旧胶片的画面|赛后面板里的玩家头像', 'a o', 'DODS2005_06 DODS2005_PAL'),
        ('回想为了 AWOL 去过的社区图，你更记得哪张地图有意思，还是最后一格终于亮了？', '记得某张社区图做得特别|记得最后一格成就点亮', 'w c', 'DODS2005_ACH DODS2005_LOBBY'),
        ('打开战况报告，最吸引你的是看一图一图的差别，还是回味自己打最多的图？', '看看哪张图的表现差得大|先找自己最熟的那张图', 'p h', 'DODS2005_DIFF DODS2005_MAP'),
    )),
    ('return', '回想真的重开过这款游戏的缘由。', (
        ('哪种情况更容易让你重新打开 DoD:S？', '看到选服有一张想回去的旧图|想约熟人再进同一个服', 'w o', 'DODS2005_MAP DODS2005_LOBBY'),
        ('说起 Palermo，你更愿意跟别人讲它出自社区地图，还是说这一图怎么玩得有意思？', '聊一张社区地图怎样变成官方的|聊在这张图上玩的那几轮', 's f', 'DODS2005_PAL'),
        ('几个官方图打久了，你最舍不得的是认得出每条街，还是认得出进房的那拨人？', '看到桥或广场就知道在哪张图|看到熟悉昵称就有老房的感觉', 'w o', 'DODS2005_MAP DODS2005_LOBBY DODS2005_PAL'),
    )),
]


PACKS = [pack(
    'dayofdefeatsourcepc', '胜利之日：起源', ['steam-300'],
    'Valve 2005 年 Windows《胜利之日：起源》的多人、官方地图、美术、房间与界面。',
    [three_situations(index, key, purpose, *variants)
     for index, (key, purpose, variants) in enumerate(SCENES, 1)],
    notes=('App 300 对应 Source 版。2003 年原版是不同 App；没有用单人战役作答的前提。',
           '所有题位均可用基本地图、赛前赛后或常规联机情境替换。'))]
PACKS[0]['sources'] = SOURCES
