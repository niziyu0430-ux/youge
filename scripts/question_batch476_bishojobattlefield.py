"""《少女战地》Dog On God 原生 Windows Steam 版沙盒、地图与界面题。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source("BJO_STORE", "Dog On God 的 Steam Windows 正式商店",
           "https://store.steampowered.com/app/3025600/Bishojo_Battlefield/?l=schinese",
           "official_store", "原生 Windows、沙盒自设、角色穿搭年代差异与外星人、僵尸等虚构角色和游戏截图。"),
    source("BJO_EDITOR", "Steam 公开游戏新闻 · 积木和自订关卡",
           "https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=3025600&count=50",
           "official_update", "公告 1807966710820247 初增自定义关卡和用积木布置；1823825466492831 增设置保存和所有关卡建筑功能。"),
    source("BJO_MAPS", "Steam 同 PC 应用官方截图第 1–6 张",
           "https://store.steampowered.com/api/appdetails?appids=3025600&cc=us&l=schinese",
           "official_screenshot", "六张官方图有雪城堡、黄沙岩、蓝天草地、阴天村落、现代街道红踏板车和室内纸门；英文版同 App。"),
    source("BJO_CAST", "Dog On God 本体公布角色与修复",
           "https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=3025600&count=50",
           "official_update", "公告 1818118366169959 实际选择忍者进入关卡；商店含古今造型、卡通与虚构人物的同场。"),
    source("BJO_MODES", "Steam 本体发行和联机更新",
           "https://steamcommunity.com/app/3025600/allnews/",
           "official_update", "最新有 1833334318571220 加入多人在线、1833334318573193 独立模式；商店列原生 Windows 单人、合作、多人。"),
    source("BJO_INVENTORY", "Steam 公开游戏新闻 · 背包和仓库",
           "https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=3025600&count=50",
           "official_update", "1787858252848481 一键背包及仓库排序；1807966710820247 游戏物品买卖和点击声。"),
    source("BJO_SETTINGS", "Steam 公开游戏新闻 · 本体界面和手柄",
           "https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=3025600&count=50",
           "official_update", "1806698490650774 设置静音，6339469370189318039 连接手柄提示，6339469370178332223 设置里的操作说明。"),
    source("BJO_SCORE", "Steam 公开游戏新闻 · 排行榜",
           "https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=3025600&count=50",
           "official_update", "1849192144181564 加入本体排行榜。"),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ("scenario", "自定义关卡的设置保存", (
        ("今晚想接着玩昨天的设置，自定义关卡你会？",
         "先沿用昨天留好的设置|用同一张图另改一套规则", "g i", "BJO_EDITOR"),
        ("自定义关卡调顺了，这次结束前你会？",
         "把当前界面设置存好|再开一局换个条件试完再存", "y f", "BJO_EDITOR"),
        ("朋友还在熟悉游戏，你想给他看哪个自制关卡？",
         "先给他看昨天已经调好的图|从头边聊边做一张他喜欢的图", "o i", "BJO_EDITOR"),
    )),
    ("blocks", "拿积木布置自己的沙盒图", (
        ("自制关卡才铺了一小块积木，你会先弄什么？",
         "先把几个简单形状搭成一片|换换积木搭配，看哪种更好看", "y a", "BJO_EDITOR"),
        ("搭好的积木在自定义图里看起来有点挤，你会？",
         "重摆一部分，给画面留点空|另做一小块和原样并排看", "a i", "BJO_EDITOR"),
        ("进已有场景也能搭积木，你会用哪个入口？",
         "在熟悉的地图上试新造型|打开专门的自定义关卡，从一小块开始", "i y", "BJO_EDITOR"),
    )),
    ("visual", "官方 PC 版中已确认的地图", (
        ("桌面版的地图可换，你今天更想去哪儿？",
         "白雪和石墙的古堡地图|黄天和砂岩的开阔地图|有红色踏板车的现代街道", "a w h", "BJO_MAPS"),
        ("打过砂地以后，你选哪一张找点新鲜？",
         "换到阴天村落看完全不同的色调|去蓝天草地看看成群角色的样子", "a w", "BJO_MAPS"),
        ("回到那张现代街道图，你先留心哪儿？",
         "留意路边的自行车和红色车|看看高楼把远处的天空挤成什么样", "a w", "BJO_MAPS"),
    )),
    ("roles", "古今和异想角色进入同一个沙盒", (
        ("挑角色时列表里出现忍者，你今天会？",
         "用忍者角色试一次新的动画造型|用熟悉的角色，把注意放在这回的场景", "i a", "BJO_CAST"),
        ("沙盒场景里角色能来自不同时代，你会怎么摆？",
         "安排古今角色同场，看会有多出戏|挑相近时代的角色，让场景更像一个地方", "i r", "BJO_CAST"),
        ("能把外星人或僵尸放进自定义设定，你更想？",
         "试一个以前从没见过的奇怪组合|先保留一组熟悉角色，只换场景", "i w", "BJO_STORE"),
    )),
    ("mode", "单人、好友与本地可设置的体验", (
        ("想看昨天搭好的自定义图，朋友还没上线，你会？",
         "先开本地单人看看布置效果|留到朋友上线后再开始一起玩", "y o", "BJO_MODES"),
        ("今天只够开一轮，你会把时间留给哪项？",
         "进单人版，把自己的设置试一遍|和朋友连一场，挑两人玩熟的图", "f o", "BJO_MODES"),
        ("Steam 联机那晚，你更愿意怎么开？",
         "先选大家都玩过的地图|换张没看熟的场景一起进", "o w", "BJO_MODES"),
    )),
    ("inventory", "虚拟背包、仓库和商店列表", (
        ("背包东西堆乱了，你会先做什么？",
         "点一次排序，再找手头想保留的|直接翻到想用的那件，再整理剩下的", "y q", "BJO_INVENTORY"),
        ("打开仓库发现和背包的顺序不一样，你会？",
         "一键整理仓库，看看有哪些重复|先把自己记得的那件找出来", "c f", "BJO_INVENTORY"),
        ("东西买卖过一轮以后，你想怎么停下来？",
         "回背包排序，确认自己留下了哪些|先去自定义图试试看，等会儿再整理", "y i", "BJO_INVENTORY"),
    )),
    ("settings", "端内设置与操作提示", (
        ("自定义图已经熟悉，你要换个操作方式吗？",
         "接 Xbox 手柄，让菜单显示手柄提示|接着用键鼠，保留原来的手感", "t g", "BJO_SETTINGS"),
        ("在设置页能看操作说明，第一次进去你会？",
         "先把常用提示看一遍再开始|进熟悉图碰到卡住的地方再查", "t f", "BJO_SETTINGS"),
        ("这一局想专心搭东西，菜单声音有点抢耳，你会？",
         "在设置里静音，专心摆积木|保留声音，听按下按钮时有没有反馈", "a f", "BJO_SETTINGS"),
    )),
    ("scores", "自己的排行榜与沙盒安排", (
        ("结束一局，Steam 本体里出现排行榜入口，你会？",
         "点进去看看自己榜上的成绩|回自定义关卡调整下一场的设定", "k i", "BJO_SCORE"),
        ("上次和朋友玩完看过排行榜，今天你更想？",
         "用熟悉地图再比一下成绩|换一张图，看看和上一次有什么差别", "k w", "BJO_SCORE"),
        ("第一次不按默认条件开局，你会怎么继续？",
         "看看界面里哪项条件自己刚改过|回头对照留下的旧设置", "p f", "BJO_EDITOR"),
    )),
    ("scene-memory", "回想不同场景的样子", (
        ("哪一种画面最像你记得的《少女战地》？",
         "蓝天草地上成群的铠甲角色|现代街道上突然跑过的动漫角色", "a r", "BJO_MAPS"),
        ("给朋友讲一个你玩过的场景，你会先说哪张？",
         "白雪照着城堡石墙的那张|天色发黄、远处都是砂岩的那张", "s a", "BJO_MAPS"),
        ("这游戏换一张地图时，你通常先被什么吸引？",
         "石阶、岩坡、街道这些不同地面|画面怎么从雪白变成暖黄或暗蓝", "w a", "BJO_MAPS"),
    )),
    ("creation-memory", "回看自己搭图的过程", (
        ("回想自己做过的自定义图，你更舍不得哪一步？",
         "从几个积木拼出完整的布置|改着改着把它做成和原想法不同的样子", "y i", "BJO_EDITOR"),
        ("在原来就有的地图上也能搭积木，你更留恋什么？",
         "保留原来熟悉的样子，再添一点|一点点把场景改到自己也认不出来", "g i", "BJO_EDITOR"),
        ("下次再给人看自己的图，你更愿意展示什么？",
         "存好的关卡设置，能重新开一遍|积木布置在画面上最后是什么样", "y a", "BJO_EDITOR"),
    )),
    ("session-memory", "回顾和朋友玩与自己玩", (
        ("回想开过的几场，你最想再来一次的是？",
         "自己在本地慢慢改规则那场|和朋友一起换一张陌生地图那场", "i o", "BJO_MODES"),
        ("哪种片段更值得你记下来？",
         "和朋友挑图时商量了半天|终于在单人图里把想做的布局摆好", "o y", "BJO_MODES"),
        ("提到结束后的排行榜，你更记得哪件事？",
         "看到和上一局的数字有变化|自己搭的图玩起来和预想不一样", "k f", "BJO_SCORE"),
    )),
    ("contrast-memory", "回忆人物、场景与氛围的反差", (
        ("哪一种角色和场景放一起，会让你想多看一会儿？",
         "铠甲角色出现在山野草地|动漫角色穿过有店面的现代街道", "r a", "BJO_MAPS"),
        ("回想那条街的画面，你最容易记起什么？",
         "车和招牌让它看起来像平常街道|突然闯进来的不同画风角色", "a i", "BJO_MAPS"),
        ("回看最早一场自定义，你最想保留哪点？",
         "最初挑中的那张地图色调|古今角色同场后的意外感", "a w", "BJO_STORE"),
    )),
]


PACKS = [pack(
    "bishojobattlefield", "少女战地", ["steam-3025600"],
    "Steam Windows 正式本体，已核 2025–2026 本作更新与官方截图",
    [three_situations(n, key, purpose, *rows)
     for n, (key, purpose, rows) in enumerate(SCENES, 1)],
    notes=("题目只涉及已实装的积木、地图、普通菜单、角色造型、虚拟仓库、社交及结算。PC 构建与 Steam 公告为准。",),
)]
PACKS[0]['sources'] = SOURCES
